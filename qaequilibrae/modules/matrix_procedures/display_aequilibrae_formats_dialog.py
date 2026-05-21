from math import ceil
from os.path import dirname, join
from pathlib import Path
from typing import Optional

import numpy as np
import openmatrix as omx
import pandas as pd
from aequilibrae.context import get_logger
from aequilibrae.matrix import AequilibraeMatrix
from qgis.PyQt import QtWidgets, uic, QtCore
from qgis.PyQt.QtGui import QColor
from qgis.PyQt.QtWidgets import QComboBox, QCheckBox, QSpinBox, QLabel, QSpacerItem, QRadioButton
from qgis.PyQt.QtWidgets import QHBoxLayout, QTableView, QPushButton, QVBoxLayout, QAbstractItemView
from qgis.core import QgsProject, QgsStyle, QgsRuleBasedRenderer, Qgis
from qgis.core import QgsVectorLayer, QgsVectorLayerJoinInfo, QgsSymbol, QgsLinePatternFillSymbolLayer

from qaequilibrae.modules.common_tools import NumpyModel, GetOutputFileName
from qaequilibrae.modules.common_tools import layer_from_dataframe
from qaequilibrae.modules.common_tools.auxiliary_functions import standard_path

FORM_CLASS, _ = uic.loadUiType(join(dirname(__file__), "forms/ui_data_viewer.ui"))


class DisplayAequilibraEFormatsDialog(QtWidgets.QDialog, FORM_CLASS):
    def __init__(self, qgis_project, file_path: Optional[Path] = None):
        QtWidgets.QDialog.__init__(self)
        self.setWindowFlag(QtCore.Qt.WindowCloseButtonHint, False)
        qgis_project.block_change_scenario()
        self.finished.connect(qgis_project.allow_change_scenario)

        try:
            self.iface = qgis_project.iface
            self.setupUi(self)
            self.data_to_show = None
            self.error = None
            self.logger = get_logger()
            self.qgis_project = qgis_project
            self.from_proj = True if qgis_project.project else False
            self.indices = np.array(1)
            self.mapping_layer = None
            self.selected_col = None
            self.selected_row = None
            self.zones_layer = None

            if isinstance(file_path, Path):
                self.data_path = file_path
                self.data_type = file_path.suffix.upper().split(".")[1]
                self.continue_with_data()
                return

            self.data_path, self.data_type = self.get_file_name()

            if not self.data_path or not self.data_type:
                self.error = self.tr("Path provided is not a valid dataset")
                self.exit_with_error()
            else:
                self.continue_with_data()

            if self.error:
                self.setWindowFlag(QtCore.Qt.WindowCloseButtonHint, True)
                self.but_load.clicked.connect(self.get_file_name)

            self.remove_data_layer()

        except Exception as e:
            qgis_project.allow_change_scenario()
            raise e




















