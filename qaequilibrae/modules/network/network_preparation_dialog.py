import sys
from os.path import dirname, join

import qgis
from qgis.PyQt import QtWidgets, uic
from qgis.core import QgsProject

from qaequilibrae.modules.common_tools import ReportDialog
from qaequilibrae.modules.common_tools import standard_path, get_vector_layer_by_name
from qaequilibrae.modules.common_tools.global_parameters import line_types, point_types
from qaequilibrae.modules.network.Network_preparation_procedure import NetworkPreparationProcedure

sys.modules["qgsmaplayercombobox"] = qgis.gui
sys.modules["qgsfieldcombobox"] = qgis.gui
FORM_CLASS, _ = uic.loadUiType(join(dirname(__file__), "forms/ui_network_preparation.ui"))


class NetworkPreparationDialog(QtWidgets.QDialog, FORM_CLASS):
    def __init__(self, qgis_project):
        QtWidgets.QDialog.__init__(self)
        self.qgis_project = qgis_project
        self.setupUi(self)

        self.filename = False
        self.new_layer = False
        self.radioUseNodes.clicked.connect(self.uses_nodes)
        self.radioNewNodes.clicked.connect(self.uses_nodes)

        self.cbb_node_layer.currentIndexChanged.connect(self.set_columns_nodes)

        self.pushOK.clicked.connect(self.run)
        self.pushClose.clicked.connect(self.exit_procedure)

        self.cbb_line_layer.clear()
        self.cbb_node_layer.clear()

        for layer in qgis.utils.iface.mapCanvas().layers():  # We iterate through all layers
            if "wkbType" in dir(layer):
                if layer.wkbType() in line_types:
                    self.cbb_line_layer.addItem(layer.name())
                if layer.wkbType() in point_types:
                    self.cbb_node_layer.addItem(layer.name())

        # loads default path from parameters
        self.path = standard_path()
        self.uses_nodes()
        self.set_columns_nodes()







