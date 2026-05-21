import importlib.util as iutil
import sys

from qgis.core import QgsProcessingAlgorithm, QgsProcessingParameterString
from qgis.core import QgsProcessingParameterFile, QgsProcessingException

from qaequilibrae.i18n.translate import trlt


class CollapseLinks(QgsProcessingAlgorithm):

    PROJECT_FOLDER = "PROJECT_FOLDER"
    LINK_IDS = "LINK_IDS"



    def name(self):
        return self.tr("Collapse links")






    def tr(self, message):
        return trlt("CollapseLinks", message)
