from os.path import dirname, join

import numpy as np
from aequilibrae.paths.route_choice import RouteChoice

from qaequilibrae.modules.common_tools import Debouncer, BaseDialog
from qaequilibrae.modules.paths_procedures.plot_route_choice import plot_results


class ExecuteSingleDialog(BaseDialog):
    def __init__(self, qgis_project, graph, link_layer, parameters):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/ui_execute_single.ui"),
            qgis_project=qgis_project,
            graph=graph,
            link_layer=link_layer,
            parameters=parameters,
        )






