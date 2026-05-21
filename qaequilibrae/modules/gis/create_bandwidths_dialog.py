import sys
from dataclasses import dataclass
from functools import partial
from os.path import dirname, join
from random import randint
from typing import Tuple, Literal, Dict, Union

import qgis
from qgis.PyQt.QtGui import QColor
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QPushButton, QTableWidgetItem, QTableWidget
from qgis.PyQt.QtWidgets import QToolButton, QHBoxLayout, QWidget
from qgis.core import QgsLineSymbol, QgsVectorLayer, QgsSymbol, QgsProject
from qgis.core import QgsMapLayerProxyModel, QgsSimpleLineSymbolLayer, QgsExpressionContextUtils
from qgis.core import QgsSingleSymbolRenderer, QgsRuleBasedRenderer, QgsStyle

from qaequilibrae.modules.common_tools import BaseDialog, get_parameter_chain
from .set_color_ramps_dialog import LoadColorRampSelector

sys.modules["qgsfieldcombobox"] = qgis.gui
sys.modules["qgscolorbutton"] = qgis.gui
sys.modules["qgsmaplayercombobox"] = qgis.gui


@dataclass
class BandAttributes:
    """Record type to hold stack bandwidth styling data."""

    label: str
    color: Union[QColor, Dict]
    color_ramp_style: bool
    # direction specific fields
    fieldnames: Tuple[str, str]
    direction: Tuple[Literal["ab", "ba"], Literal["ab", "ba"]]


class CreateBandwidthsDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/ui_bandwidths.ui"),
            qgis_project=qgis_project,
        )













    @classmethod
    def build_width_legend(cls, layer_name: str, max_layer_value: float, max_band_value: float) -> None:
        """Generate legend entry for stacked bandwidth line thickness."""
        pass

    @classmethod
    def build_color_legend(cls, layer_name: str, bands: list[BandAttributes]) -> None:
        """Generate legend layer for stacked bandwidths colored categories."""
        pass


    @classmethod
    def populate_graduated_rule_rendered(
        cls,
        parent_rule: QgsRuleBasedRenderer.Rule,
        rule_to_clone: QgsRuleBasedRenderer.Rule,
        band_label: str,
        color_ramp,
        max_val: float,
        num_legend_steps: int = 5,
    ):
        """Populate a new rule tier inside parent_rule displaying color ramp value ranges."""
        pass
