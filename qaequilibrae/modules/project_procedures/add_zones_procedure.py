import shapely.wkb
from PyQt5.QtCore import pyqtSignal
from aequilibrae.utils.interface.worker_thread import WorkerThread


class AddZonesProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parentThread, project, area_layer, select_only, add_centroids, field_correspondence):
        WorkerThread.__init__(self, parentThread)
        self.project = project
        self.lyr = area_layer
        self.select_only = select_only
        self.field_corresp = field_correspondence
        self.add_centroids = add_centroids

