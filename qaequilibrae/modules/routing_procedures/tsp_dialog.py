from os.path import dirname, join

import numpy as np
import qgis
from aequilibrae.paths import path_computation
from aequilibrae.paths.results import PathResults
from qgis.PyQt.QtCore import QMetaType
from qgis.core import QgsVectorLayer, QgsField, QgsProject, QgsMarkerSymbol

from qaequilibrae.modules.common_tools import ReportDialog, BaseDialog
from qaequilibrae.modules.routing_procedures.tsp_procedure import TSPProcedure


class TSPDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/tsp.ui"), qgis_project=qgis_project)









