from copy import deepcopy
from os.path import dirname, join

from qgis.PyQt import uic
from qgis.PyQt.QtCore import Qt, QDate
from qgis.PyQt.QtWidgets import QDialog, QTableWidgetItem

from qaequilibrae.modules.common_tools.auxiliary_functions import standard_path
from qaequilibrae.modules.common_tools.get_output_file_name import GetOutputFileName

FORM_CLASS, _ = uic.loadUiType(join(dirname(__file__), "forms/gtfs_feed.ui"))


class GTFSFeed(QDialog, FORM_CLASS):
    def __init__(self, qgis_project, pt_object):
        QDialog.__init__(self)
        qgis_project.block_change_scenario()
        self.qgis_project = qgis_project
        self.setupUi(self)
        self.qgis_project = qgis_project
        self._p = pt_object
        self.path = standard_path()
        self.feed = None
        self.but_add.clicked.connect(self.return_feed)
        self.but_new_row.clicked.connect(self.new_route_capacities)
        self.default_capacities = {}
        self.service_day = None
        self.items = [self.but_add, self.service_calendar]
        self.but_add.setVisible(False)
        self.service_calendar.setVisible(False)
        self.setFixedHeight(1)
        self.open_feed()

        self.finished.connect(qgis_project.allow_change_scenario)




