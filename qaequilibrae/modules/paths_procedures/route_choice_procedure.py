import numpy as np
from PyQt5.QtCore import pyqtSignal
from aequilibrae.paths import RouteChoice, SubAreaAnalysis
from aequilibrae.utils.interface.worker_thread import WorkerThread


class RouteChoiceProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parentThread, aeq_project, job, parameters):
        WorkerThread.__init__(self, parentThread)
        self.project = aeq_project
        self.job = job
        self.parameters = parameters
        self.matrix = parameters["matrix"]

        self.graph = parameters["graph"]




