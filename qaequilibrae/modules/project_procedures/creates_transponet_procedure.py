from string import ascii_letters

import numpy as np
from PyQt5.QtCore import pyqtSignal
from aequilibrae import Project
from aequilibrae.context import get_logger
from aequilibrae.utils.interface.worker_thread import WorkerThread

from qaequilibrae.modules.common_tools.geodataframe_from_data_layer import geodataframe_from_layer

logger = get_logger()


class CreatesTranspoNetProcedure(WorkerThread):
    signal = pyqtSignal(object)

    def __init__(self, parentThread, proj_folder, node_layer, node_fields, link_layer, link_fields):
        WorkerThread.__init__(self, parentThread)

        self.proj_folder = proj_folder
        self.node_fields = node_fields
        self.link_fields = link_fields
        self.node_layer = node_layer
        self.link_layer = link_layer
        self.report = []
        self.project: Project


    # Adds the non-standard fields to a layer



