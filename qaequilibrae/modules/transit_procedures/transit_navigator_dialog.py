from functools import partial
from math import ceil
from os.path import dirname, join

import pandas as pd
from qgis.PyQt import QtGui
from qgis.PyQt.QtWidgets import QAbstractItemView
from qgis.core import QgsProject, QgsStyle, QgsVectorLayerJoinInfo, QgsGraduatedSymbolRenderer, QgsApplication
from qgis.core import QgsSymbol, QgsPalLayerSettings, QgsTextFormat, QgsRendererRange
from qgis.core import QgsTextBufferSettings, QgsVectorLayerSimpleLabeling

from qaequilibrae.modules.common_tools import layer_from_dataframe, PandasModel, BaseDialog
from qaequilibrae.modules.gis.color_ramp_shades import color_ramp_shades
from qaequilibrae.modules.transit_procedures.transit_supply_metrics import SupplyMetrics


class TransitNavigatorDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/transit_navigator.ui"), qgis_project=qgis_project)



































