from os.path import dirname, join

import pandas as pd
import qgis
from aequilibrae.context import get_logger
from qgis.PyQt.QtCore import Qt, QSize
from qgis.PyQt.QtWidgets import QTableWidgetItem, QWidget, QHBoxLayout, QCheckBox
from qgis.core import QgsProject

from qaequilibrae.modules.common_tools import ReportDialog, BaseDialog
from qaequilibrae.modules.common_tools import standard_path, get_vector_layer_by_name
from qaequilibrae.modules.common_tools.global_parameters import poly_types, numeric_types, point_types
from qaequilibrae.modules.matrix_procedures import list_matrices
from .desire_lines_procedure import DesireLinesProcedure


class DesireLinesDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_DesireLines.ui"), qgis_project=qgis_project)


    def list_matrices(self):
        for idx, rec in self.proj_matrices.iterrows():
            if len(rec.WARNINGS) == 0:
                self.cob_matrices.addItem(rec["name"])
        for key in self.qgis_project.matrices.keys():
            self.cob_matrices.addItem(key)











