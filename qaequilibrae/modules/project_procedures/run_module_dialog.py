import pprint
import subprocess
import sys
from os.path import dirname, isfile, join
from pathlib import Path

from qgis.PyQt.QtWidgets import QMessageBox

from qaequilibrae.download_extra_packages_class import DownloadAll
from qaequilibrae.modules.common_tools import BaseDialog


class RunModuleDialog(BaseDialog):
    def __init__(self, qgis_project):
        dependencies_dir = qgis_project.project.project_base_path / "run" / "_dependencies"
        if dependencies_dir.exists() and str(dependencies_dir) not in sys.path:
            sys.path.insert(0, str(dependencies_dir))

        super().__init__(ui_file=join(dirname(__file__), "forms/ui_run_module.ui"), qgis_project=qgis_project)






    @property
    def rp_message(self):
        """Message for run procedures"""
        pass
