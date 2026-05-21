from aequilibrae.utils.interface.worker_thread import WorkerThread
from PyQt5.QtCore import pyqtSignal
import shapely.wkb

from qaequilibrae.modules.common_tools import polygon_from_radius


class AddsConnectorsProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(
        self,
        parentThread,
        qgis_project,
        link_types,
        modes,
        num_connectors,
        source,
        limit_to_zone=True,
        radius=None,
        layer=None,
        field=None,
    ):
        WorkerThread.__init__(self, parentThread)
        self.qgis_project = qgis_project
        self.project = qgis_project.project
        self.link_types = link_types
        self.radius = radius
        self.modes = modes
        self.num_connectors = num_connectors
        self.source = source
        self.layer = layer
        self.field = field
        self.limit_to_zone = limit_to_zone




