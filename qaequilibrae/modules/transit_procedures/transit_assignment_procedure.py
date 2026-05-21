import numpy as np
from qgis.PyQt.QtCore import pyqtSignal
from aequilibrae.matrix import AequilibraeMatrix
from aequilibrae.paths import TransitAssignment, TransitClass
from aequilibrae.transit.transit_graph_builder import TransitGraphBuilder
from aequilibrae.utils.interface.worker_thread import WorkerThread


class TransitAssignProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parentThread, project, transit_data, configs, action):
        WorkerThread.__init__(self, parentThread)
        self.project = project
        self.transit_data = transit_data
        self.configs = configs
        self.action = action




