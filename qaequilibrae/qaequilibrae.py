import glob
import subprocess
import sys
import tempfile
import webbrowser
from functools import partial
from os import unlink
from os.path import dirname, exists, join, isfile
from pathlib import Path
from uuid import uuid4

import qgis
from qgis.PyQt.QtCore import Qt, QTranslator, QSettings, QLocale, QCoreApplication, QSize
from qgis.PyQt.QtWidgets import QVBoxLayout, QApplication, QToolBar, QToolButton
from qgis.PyQt.QtWidgets import QWidget, QDockWidget, QAction, QMenu, QTabWidget
from qgis.PyQt.QtWidgets import QComboBox, QLabel, QTableWidgetItem, QTableWidget
from qgis.core import QgsDataSourceUri, QgsVectorLayer, QgsVectorFileWriter
from qgis.core import QgsProject, QgsExpressionContextUtils, QgsApplication, QgsMessageLog, Qgis

from qaequilibrae import set_aequilibrae_menu_instance
from qaequilibrae.message import messages
from qaequilibrae.modules.menu_actions import run_load_project, run_module, run_show_project_data
from qaequilibrae.modules.menu_actions import run_desire_lines, run_scenario_comparison, run_import_gtfs
from qaequilibrae.modules.menu_actions import run_distribution_models, run_stacked_bandwidths, run_pt_explore
from qaequilibrae.modules.menu_actions import run_shortest_path, run_dist_matrix, run_traffic_assig, create_scenarios
from qaequilibrae.modules.menu_actions import run_route_choice, run_pt_skim, last_folder, load_skim_viewer
from qaequilibrae.modules.processing_provider.provider import Provider

sys.path.insert(0, join(dirname(__file__), "packages"))

if Path(join(dirname(__file__), "packages", "requirements.txt")).exists():
    pass
else:
    version = sys.version_info

    msg = messages()
    from qgis.PyQt.QtWidgets import QMessageBox

    if version < (3, 12) and sys.platform == "win32":
        QMessageBox.information(None, "Warning", msg.messsage_five)
    else:
        if (
            QMessageBox.question(None, msg.first_box_name, msg.first_message, QMessageBox.Ok | QMessageBox.Cancel)
            == QMessageBox.Ok
        ):
            from qaequilibrae.download_extra_packages_class import DownloadAll

            result = DownloadAll().install()
            if result > 0:
                QMessageBox.information(None, "Information", msg.second_message)
            else:
                QMessageBox.information(None, "Information", msg.third_message)
        else:
            QMessageBox.information(None, "Information", msg.fourth_message)

if hasattr(Qt, "AA_EnableHighDpiScaling"):
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)

if hasattr(Qt, "AA_UseHighDpiPixmaps"):
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)


class AequilibraEMenu:
    def __init__(self, iface):
        set_aequilibrae_menu_instance(self)
        # Closes AequilibraE projects eventually opened in memory
        self.logger = self.get_logger()
        self.geo_layers_list = ["links", "nodes", "zones"]
        self.available_scenarios = []
        self.iface = iface
        self.path = last_folder()
        self.project = None  # type: Project
        self.matrices = {}
        self.layers = {}  # type: Dict[QgsVectorLayer]
        self.dock = QDockWidget("AequilibraE")
        self.manager = QWidget()
        self.provider = None
        self.dialog_depth: int = 0

        # The self.toolbar will hold everything
        self.toolbar = QToolBar()
        self.set_font(self.toolbar)
        self.toolbar.setOrientation(2)

        if QSettings().value("locale/overrideFlag", type=bool):
            loc = QSettings().value("locale/userLocale")
        else:
            loc = QLocale.system().name()
        loc = loc if len(loc) == 5 else loc[:2]

        locale_path = "{}/i18n/qaequilibrae_{}.qm".format(dirname(__file__), loc)

        if exists(locale_path):
            self.translator = QTranslator()
            self.translator.load(locale_path)
            QCoreApplication.installTranslator(self.translator)

        self.menuActions = {
            self.tr("Project"): [],
            self.tr("Trip distribution"): [],
            self.tr("Path computation"): [],
            self.tr("Traffic assignment"): [],
            self.tr("Route choice"): [],
            self.tr("Transit"): [],
            self.tr("Mapping"): [],
            "AequilibraE": [],
        }

        # # # ########################################################################
        # # # #######################  PROJECT SUB-MENU  #############################
        mmenu = self.tr("Project")
        self.add_menu_action(mmenu, self.tr("Open project"), partial(run_load_project, self))
        self.add_menu_action(mmenu, self.tr("Run procedures"), partial(run_module, self))
        self.add_menu_action(mmenu, self.tr("Scenarios"), partial(create_scenarios, self))
        self.add_menu_action(mmenu, self.tr("Close project"), self.run_close_project)

        # # # ########################################################################
        # # # ##################  TRIP DISTRIBUTION SUB-MENU  ########################
        mmenu = self.tr("Trip distribution")
        self.add_menu_action(mmenu, self.tr("Trip distribution"), partial(run_distribution_models, self))

        # # # ########################################################################
        # # # ###################  PATH COMPUTATION SUB-MENU  ########################
        mmenu = self.tr("Path computation")
        self.add_menu_action(mmenu, self.tr("Shortest path"), partial(run_shortest_path, self))
        self.add_menu_action(mmenu, self.tr("Impedance matrix"), partial(run_dist_matrix, self))
        self.add_menu_action(mmenu, self.tr("Skim viewer"), partial(load_skim_viewer, self))

        # # # ########################################################################
        # # # ###################  TRAFFIC ASSIGNMENT SUB-MENU  ######################
        mmenu = self.tr("Traffic assignment")
        self.add_menu_action(mmenu, self.tr("Traffic assignment"), partial(run_traffic_assig, self))

        # # # ########################################################################
        # # # ###################  ROUTE CHOICE SUB-MENU  ############################
        mmenu = self.tr("Route choice")
        self.add_menu_action(mmenu, self.tr("Route choice"), partial(run_route_choice, self))

        # # # ########################################################################
        # # # ###################  TRANSIT SUB-MENU  #################################
        mmenu = self.tr("Transit")
        self.add_menu_action(mmenu, self.tr("Import GTFS"), partial(run_import_gtfs, self))
        self.add_menu_action(mmenu, self.tr("Skimming and assignment"), partial(run_pt_skim, self))
        self.add_menu_action(mmenu, self.tr("Explore transit"), partial(run_pt_explore, self))

        # # # ########################################################################
        # # # ###################  GIS TOOLS SUB-MENU  ###############################
        mmenu = self.tr("Mapping")
        self.add_menu_action(mmenu, self.tr("Visualize data"), partial(run_show_project_data, self))
        self.add_menu_action(mmenu, self.tr("Desire lines"), partial(run_desire_lines, self))
        self.add_menu_action(mmenu, self.tr("Stacked bandwidth"), partial(run_stacked_bandwidths, self))
        self.add_menu_action(mmenu, self.tr("Scenario comparison"), partial(run_scenario_comparison, self))

        # # # ########################################################################
        # # # ###################  LOOSE STUFF  ######################################
        self.add_menu_action("AequilibraE", self.tr("Help"), self.run_help)

        self.build_menu()
        # # # ########################################################################
        # # # ###################  PROJECT MANAGER  ##################################

        lbl = QLabel("Model scenario")
        lbl.setAlignment(Qt.AlignCenter)
        self.toolbar.addWidget(lbl)
        self.cob_scenarios = QComboBox()
        self.toolbar.addWidget(self.cob_scenarios)

        self.cob_scenarios.currentIndexChanged.connect(self.configure_scenario)

        self.projectManager = QTabWidget()
        self.toolbar.addWidget(self.projectManager)

        # # # ########################################################################
        self.tabContents = []
        self.toolbar.setIconSize(QSize(16, 16))

        p1_vertical = QVBoxLayout()
        p1_vertical.setContentsMargins(0, 0, 0, 0)
        p1_vertical.addWidget(self.toolbar)
        self.manager.setLayout(p1_vertical)

        self.dock.setWidget(self.manager)
        self.dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        self.iface.addDockWidget(Qt.LeftDockWidgetArea, self.dock)
        QgsProject.instance().layerRemoved.connect(self.layerRemoved)

        # # # ########################################################################
        # ##################        SAVING PROJECT CONFIGS       #####################
        QgsProject.instance().readProject.connect(self.reload_project)

        for action in ["mActionSaveProject", "mActionSaveProjectAs"]:
            temp_saving = self.iface.mainWindow().findChild(QAction, action)
            if temp_saving:
                temp_saving.triggered.connect(self.save_in_project)

    def get_logger(self):
        from aequilibrae.context import get_logger

        return get_logger()













    def create_layer_by_name(self, layer_name: str):
        layer = self.create_loose_layer(layer_name)
        self.layers[layer_name.lower()] = [layer, layer.id()]

    def create_loose_layer(self, layer_name: str) -> QgsVectorLayer:
        if not self.project:
            return
        uri = QgsDataSourceUri()
        if "transit_" not in layer_name:
            uri.setDatabase(str(self.project._project_database_path))
            lname = layer_name
        else:
            uri.setDatabase(str(self.project._transit_database_path))
            lname = layer_name[8:]
        uri.setDataSource("", lname, "geometry")
        suffix = self.available_scenarios[self.cob_scenarios.currentIndex()]
        name = layer_name if suffix == "root" else f"{layer_name}_{suffix}"
        layer = QgsVectorLayer(uri.uri(), name, "spatialite")
        return layer

    def show_message_no_project(self):
        self.iface_error_message(text=self.tr("You need to load a project"))

    def message_project_already_open(self):
        self.iface_error_message(text=self.tr("You need to close the currently open project"))

    def message_no_gtfs_feed(self):
        self.iface_error_message(text=self.tr("You need to import a GTFS feed"))


    def tr(self, text):
        return QCoreApplication.translate("AequilibraEMenu", text)

    def reload_project(self):
        """Opens AequilibraE project when opening a QGIS project containing an AequilibraE model."""
        pass

    def remove_aequilibrae_layers(self):
        """Removes layers connected to current aequilibrae project from active layers if the
        active project is closed.
        """
        pass



    def save_in_project(self):
        """Saves temporary layers to the project using QGIS saving buttons."""
        pass

    def update_project_layers(self):
        with self.project.db_connection_spatial as conn:
            layers = [x[0] for x in conn.execute("select f_table_name from geometry_columns;").fetchall()]

            # Add transit_tables to layers
            if exists(self.project._transit_database_path):
                layers += ["transit_links", "transit_routes", "transit_stops", "transit_pattern_mapping"]

            descrlayout = QVBoxLayout()
            self.geo_layers_table = QTableWidget()
            self.geo_layers_table.doubleClicked.connect(self.load_geo_layer)

            self.geo_layers_table.setRowCount(len(layers))
            self.geo_layers_table.setColumnCount(1)
            self.geo_layers_table.horizontalHeader().hide()
            for i, f in enumerate(layers):
                item1 = QTableWidgetItem(f)
                item1.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
                self.geo_layers_table.setItem(i, 0, item1)

            descrlayout.addWidget(self.geo_layers_table)

            descr = QWidget()
            descr.setLayout(descrlayout)
            self.tabContents = [(descr, "Geo layers")]
            for i in range(self.projectManager.count()):
                self.projectManager.removeTab(i)
            self.projectManager.addTab(descr, "Geo layers")
            conn.execute("PRAGMA temp_store = 0;")

            # Creates all layers and puts them in memory
            self.layers.clear()
            for lyr in layers:
                self.create_layer_by_name(lyr)

    def message_log(self, message, level: Qgis.MessageLevel = Qgis.MessageLevel.Info, notify_user: bool = False):
        """
        Standardizes QAequilibraE message log display in the tab 'Messages'.

        Uses 'Info' level and does not notify user, by default, although these are editable.
        """
        QgsMessageLog.logMessage(message, self.tr("Messages"), level, notify_user)

    def iface_error_message(self, text: str = None, title: str = "Error"):
        """Standardizes QAequilibraE error messages display"""
        self.iface.messageBar().pushMessage(title, text, Qgis.MessageLevel.Critical, -1)

    def iface_info_message(self, text: str = None, title: str = "Info"):
        """Standardizes QAequilibraE info messages display"""
        pass

    def iface_warning_message(self, text: str = None, title: str = "Warning"):
        """Standardizes QAequilibraE warning messages display"""
        self.iface.messageBar().pushMessage(title, text, Qgis.MessageLevel.Warning, -1)

    def iface_success_message(self, text: str = None, title: str = "Success"):
        """Standardizes QAequilibraE warning messages display"""
        pass

    def allow_change_scenario(self):
        """
        Enables scenario changes after deactivation.

        This function is used with the QDialog finished signal, which is emitted when the dialog's
        result code has been set, either by the user or by calling done(), accept(), or reject().

        See: https://doc.qt.io/qt-6/qdialog.html#finished
        """
        pass

    def block_change_scenario(self):
        """
        Disables scenario changes when QDialogs are open.

        This function is used when initializating classes with dialogs.
        """
        pass
