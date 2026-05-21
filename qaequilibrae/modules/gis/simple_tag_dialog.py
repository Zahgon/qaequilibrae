from os.path import dirname, join

import qgis

from qaequilibrae.modules.common_tools import BaseDialog, get_vector_layer_by_name
from qaequilibrae.modules.common_tools.global_parameters import (
    multi_line,
    multi_poly,
    line_types,
    point_types,
    poly_types,
    multi_point,
)
from .simple_tag_procedure import SimpleTAG


class SimpleTagDialog(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_simple_tag.ui"), qgis_project=qgis_project)














def unload(self):
    pass
