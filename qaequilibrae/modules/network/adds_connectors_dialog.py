import sys
from os.path import dirname, join

import qgis
from qgis.core import QgsMapLayerProxyModel

from qaequilibrae.modules.common_tools import BaseDialog
from qaequilibrae.modules.network.adds_connectors_procedure import AddsConnectorsProcedure

sys.modules["qgsmaplayercombobox"] = qgis.gui
sys.modules["qgsfieldcombobox"] = qgis.gui


class AddConnectorsDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_add_connectors.ui"), qgis_project=qgis_project)







