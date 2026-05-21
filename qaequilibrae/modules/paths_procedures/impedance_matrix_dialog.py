from os.path import dirname, join

import qgis
from aequilibrae.paths import SkimResults, NetworkSkimming
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QTableWidgetItem, QAbstractItemView

from qaequilibrae.modules.common_tools import ReportDialog, BaseDialog
from qaequilibrae.modules.common_tools import standard_path
from qaequilibrae.modules.common_tools.global_parameters import integer_types, float_types


class ImpedanceMatrixDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_impedance_matrix.ui"), qgis_project=qgis_project)












