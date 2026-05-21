import sys
from functools import partial
from os.path import dirname, join

import qgis
from qgis.PyQt import uic
from qgis.PyQt.QtWidgets import QDialog
from qgis.core import QgsStyle

sys.modules["qgsfieldcombobox"] = qgis.gui
FORM_CLASS, _ = uic.loadUiType(join(dirname(__file__), "forms/ui_bandwidth_color_ramps.ui"))


class LoadColorRampSelector(QDialog, FORM_CLASS):
    def __init__(self, qgis_project, layer):
        QDialog.__init__(self)
        qgis_project.block_change_scenario()
        self.qgis_project = qgis_project
        self.iface = qgis_project.iface
        self.setupUi(self)

        self.layer = layer
        myStyle = QgsStyle().defaultStyle()

        self.defaultColorRampNames = myStyle.colorRampNames()

        for i in self.defaultColorRampNames:
            self.cbb_ab_color.addItem(i)
            self.cbb_ba_color.addItem(i)
        index = 0
        self.cbb_ab_color.setCurrentIndex(index)
        self.cbb_ba_color.setCurrentIndex(index)
        self.resize(341, 238)
        self.cbb_ba_field.setLayer(layer)

        self.but_done.clicked.connect(self.load_ramps)
        self.but_cancel.clicked.connect(self.exit_procedure)

        self.cbb_ab_field.currentIndexChanged.connect(partial(self.change_field, "AB"))
        self.cbb_ba_field.currentIndexChanged.connect(partial(self.change_field, "BA"))

        self.chk_dual_fields.stateChanged.connect(self.set_dual_fields)

        self.set_dual_fields()
        self.change_field("AB")
        self.results = None

        self.finished.connect(qgis_project.allow_change_scenario)





        # self.cbb_ba_color.setVisible(False)

