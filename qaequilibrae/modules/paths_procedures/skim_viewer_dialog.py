from math import ceil
from os.path import dirname, join
from random import choice

import numpy as np
import pandas as pd
from aequilibrae.paths import Graph
from qgis.PyQt.QtGui import QColor
from qgis.core import QgsLinePatternFillSymbolLayer, QgsProject, Qgis
from qgis.core import QgsStyle, QgsVectorLayerJoinInfo, QgsRuleBasedRenderer, QgsSymbol

from qaequilibrae.modules.common_tools import BaseDialog
from qaequilibrae.modules.common_tools import layer_from_dataframe, geodataframe_from_layer


class SkimViewerDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_skim_viewer.ui"), qgis_project=qgis_project)





















