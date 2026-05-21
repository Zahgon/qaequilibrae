import sys
from functools import partial
from os.path import dirname, join

import qgis
from qgis.PyQt import QtGui, QtWidgets
from qgis.core import QgsExpression, QgsProject
from qgis.core import QgsExpressionContextUtils, QgsLineSymbol, QgsSimpleLineSymbolLayer

from qaequilibrae.modules.common_tools import BaseDialog
from qaequilibrae.modules.common_tools import find_table_fields, get_parameter_chain, layer_from_geodataframe
from qaequilibrae.modules.matrix_procedures import list_results, load_result_table

sys.modules["qgsfieldcombobox"] = qgis.gui
sys.modules["qgsmaplayercombobox"] = qgis.gui


class CompareScenariosDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_compare_scenarios.ui"), qgis_project=qgis_project)










    def load_result_tables(self):
        """ """
        pass

    def create_style(self, width, offset, color, line_pattern):
        symbol_layer = QgsSimpleLineSymbolLayer.create({})
        props = symbol_layer.properties()
        props["width_dd_expression"] = width
        props["offset_dd_expression"] = offset
        props["line_style_expression"] = line_pattern
        props["color_dd_expression"] = color
        symbol_layer = QgsSimpleLineSymbolLayer.create(props)
        return symbol_layer


