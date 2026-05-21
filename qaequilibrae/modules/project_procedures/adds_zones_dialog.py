import sys
from os.path import dirname, join

import pandas as pd
import qgis
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QWidget, QHBoxLayout, QComboBox, QCheckBox, QTableWidgetItem
from qgis.core import QgsMapLayerProxyModel

from qaequilibrae.modules.common_tools import standard_path, BaseDialog
from qaequilibrae.modules.project_procedures.add_zones_procedure import AddZonesProcedure

sys.modules["qgsmaplayercombobox"] = qgis.gui


class AddZonesDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_add_zoning.ui"), qgis_project=qgis_project)






