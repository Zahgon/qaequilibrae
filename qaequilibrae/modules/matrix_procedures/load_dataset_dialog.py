from functools import partial
from os.path import dirname, join

import pandas as pd
import qgis
from qgis.PyQt import QtWidgets
from qgis.PyQt.QtCore import Qt, QSize

from qaequilibrae.modules.common_tools import BaseDialog
from qaequilibrae.modules.common_tools.all_layers_from_toc import all_layers_from_toc
from qaequilibrae.modules.common_tools.auxiliary_functions import standard_path, get_vector_layer_by_name
from qaequilibrae.modules.common_tools.get_output_file_name import GetOutputFileName
from qaequilibrae.modules.common_tools.global_parameters import integer_types, float_types, point_types, poly_types
from qaequilibrae.modules.matrix_procedures.load_dataset_class import LoadDataset


class LoadDatasetDialog(BaseDialog):
    def __init__(self, qgis_project, single_use: bool = True):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/ui_vector_loader.ui"),
            qgis_project=qgis_project,
            single_use=single_use,
        )














