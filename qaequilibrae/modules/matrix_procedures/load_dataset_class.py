import struct

import numpy as np
import pandas as pd
from aequilibrae.utils.interface.worker_thread import WorkerThread
from qgis.PyQt.QtCore import pyqtSignal, QVariant

from qaequilibrae.modules.common_tools.global_parameters import float_types, string_types, integer_types


class LoadDataset(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parent_thread, layer, index_field, fields, file_name):
        WorkerThread.__init__(self, parent_thread)
        self.layer = layer
        self.index_field = index_field
        self.fields = fields
        self.error = None
        self.python_version = 8 * struct.calcsize("P")
        self.output = pd.DataFrame([])
        self.output_name = file_name

