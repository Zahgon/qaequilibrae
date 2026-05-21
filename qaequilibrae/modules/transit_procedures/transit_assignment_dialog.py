from functools import partial
from os.path import join, dirname

from aequilibrae.matrix import AequilibraeMatrix
from aequilibrae.transit import Transit
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QTableWidgetItem, QAbstractItemView

from qaequilibrae.modules.common_tools import PandasModel, BaseDialog
from qaequilibrae.modules.matrix_procedures import list_matrices
from qaequilibrae.modules.transit_procedures.new_period_dialog import NewPeriodDialog
from qaequilibrae.modules.transit_procedures.transit_assignment_procedure import TransitAssignProcedure


class TransitAssignDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/ui_skimming_assignment.ui"),
            qgis_project=qgis_project,
        )








    def add_period(self):
        """Adds new periods to periods table"""
        pass

    def load_periods_table(self):
        """Updates periods table view"""
        pass


    def removes_fields(self):
        """Removes selected fields from skimming"""
        pass

    def append_to_list(self):
        """Adds selected fields to skimming"""
        pass



