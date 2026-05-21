import sys
from os import mkdir
from os.path import dirname, isdir, join

import geopandas as gpd
import numpy as np
import qgis
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QTableWidgetItem, QWidget, QHBoxLayout, QCheckBox
from qgis.core import QgsMapLayerProxyModel, QgsFeatureRequest

from qaequilibrae.modules.common_tools import BaseDialog
from qaequilibrae.modules.common_tools import geodataframe_from_layer, get_vector_layer_by_name, model_area_polygon
from qaequilibrae.modules.matrix_procedures import list_matrices
from qaequilibrae.modules.paths_procedures.execute_single_dialog import ExecuteSingleDialog
from qaequilibrae.modules.paths_procedures.plot_route_choice import plot_results
from qaequilibrae.modules.paths_procedures.route_choice_procedure import RouteChoiceProcedure

sys.modules["qgsmaplayercombobox"] = qgis.gui


class RouteChoiceDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_route_choice.ui"), qgis_project=qgis_project)



    def list_matrices(self):
        for _, rec in self.proj_matrices.iterrows():
            if len(rec.WARNINGS) == 0:
                self.cob_matrices.addItem(rec["name"])






    ###### For sub-area analysis


    ###### For select link analysis





    # Validate model inputs







