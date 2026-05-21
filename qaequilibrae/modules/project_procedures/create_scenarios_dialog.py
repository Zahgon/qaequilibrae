from os.path import dirname, join

from qaequilibrae.modules.common_tools import BaseDialog


class CreateScenariosDialog(BaseDialog):
    def __init__(self, qgis_project) -> None:
        super().__init__(ui_file=join(dirname(__file__), "forms/ui_scenarios.ui"), qgis_project=qgis_project)


    def configure_inputs(self):
        """Update UI elements based on selected mode"""
        pass

    def populate_scenarios(self):
        """Populate the combo box with available scenarios. The current text displayed refers to the active scenario."""
        pass

