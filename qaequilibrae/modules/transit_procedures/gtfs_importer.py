from os.path import dirname, join, isfile

from aequilibrae.transit import Transit
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtWidgets import QTableWidgetItem

from qaequilibrae.modules.common_tools import BaseDialog
from qaequilibrae.modules.transit_procedures import GTFSFeed


class GTFSImporter(BaseDialog):
    def __init__(self, qgis_project):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/gtfs_importer.ui"),
            qgis_project=qgis_project,
        )





