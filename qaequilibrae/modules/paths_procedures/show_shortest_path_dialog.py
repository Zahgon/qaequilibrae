from os.path import dirname, join

from aequilibrae.context import get_logger
from aequilibrae.paths.results import PathResults
from qgis.PyQt import QtCore
from qgis.core import QgsProject, QgsVectorLayer, QgsSpatialIndex
from qgis.utils import iface

from qaequilibrae.modules.common_tools import LoadGraphLayerSettingDialog, BaseDialog
from qaequilibrae.modules.common_tools import standard_path
from qaequilibrae.modules.paths_procedures.point_tool import PointTool

logger = get_logger()


class ShortestPathDialog(BaseDialog):
    clickTool = PointTool(iface.mapCanvas())

    def __init__(self, qgis_project):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/ui_compute_path.ui"),
            qgis_project=qgis_project,
        )













