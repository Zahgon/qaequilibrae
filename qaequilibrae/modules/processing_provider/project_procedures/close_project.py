from pathlib import Path

import qgis

from qaequilibrae import get_aequilibrae_menu_instance
from qaequilibrae.i18n.translate import trlt
from qaequilibrae.modules.processing_provider.base_algorithm import QAequilibraEProcessingAlgorithm


def close_project_action():
    """
    We move the functions ``run_close_project`` and ``remove_aequilibrae_layers``
    from AequilibraEMenu to the processing provider.
    """
    pass


def remove_aequilibrae_layers():
    """
    Removes layers connected to current aequilibrae project from active layers if the
    active project is closed.
    """
    pass


class CloseProject(QAequilibraEProcessingAlgorithm):

    def __init__(self):
        super().__init__(
            close_project_action,
            "close_project",
            self.tr("Close project"),
            self.tr("Project"),
            "project_procedures",
            self.tr("Close AequilibraE project into QGIS."),
            ["close", "project", "close project"],
        )


    def tr(self, message):
        return trlt("CloseProject", message)
