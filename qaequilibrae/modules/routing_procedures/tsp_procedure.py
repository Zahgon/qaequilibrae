from PyQt5.QtCore import pyqtSignal
from aequilibrae.paths import NetworkSkimming
from aequilibrae.utils.interface.worker_thread import WorkerThread


class TSPProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parentThread, graph, depot, vehicles):
        WorkerThread.__init__(self, parentThread)
        self.graph = graph
        self.depot = depot
        self.vehicles = vehicles
        self.error = None
        self.mult = 100
        self.report = []
        self.node_sequence = []

