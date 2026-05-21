import itertools
import struct
from collections import OrderedDict

import numpy as np
import pandas as pd
from aequilibrae.context import get_logger
from aequilibrae.matrix import AequilibraeMatrix
from aequilibrae.paths import Graph
from aequilibrae.paths import allOrNothing
from aequilibrae.paths.results import AssignmentResults
from aequilibrae.utils.interface.worker_thread import WorkerThread
from numpy.lib import recfunctions as rfn
from qgis.PyQt.QtCore import pyqtSignal, QMetaType
from qgis.core import QgsVectorLayer, QgsField, QgsPointXY, QgsGeometry, QgsFeature
from scipy.spatial import Delaunay

from qaequilibrae.modules.common_tools import get_vector_layer_by_name


class DesireLinesProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(
        self, parentThread, layer: str, id_field: int, matrix: AequilibraeMatrix, matrix_hash: dict, dl_type: str
    ) -> None:
        WorkerThread.__init__(self, parentThread)
        self.layer = layer
        self.id_field = id_field
        self.matrix = matrix
        self.dl_type = dl_type
        self.error = None
        self.matrix_hash = matrix_hash
        self.report = []
        self.logger = get_logger()
        self.nodes_to_indices = {matrix.index[x]: x for x in range(matrix.zones)}
        self.python_version = 8 * struct.calcsize("P")

        self.procedure = "ASSIGNMENT"




