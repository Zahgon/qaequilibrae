from PyQt5.QtCore import pyqtSignal
from aequilibrae.distribution import GravityCalibration
from aequilibrae.utils.interface.worker_thread import WorkerThread


class CalibrateGravityProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parentThread, **kwargs):
        WorkerThread.__init__(self, parentThread)
        self.gravity = GravityCalibration(**kwargs)
        self.error = None
        self.report = []
        self.model = None

