import importlib.util as iutil
import sys
from os.path import join

from qgis.core import QgsProcessingAlgorithm, QgsProcessingParameterFile, QgsProcessingParameterEnum
from qgis.core import QgsMessageLog, Qgis

from qaequilibrae.i18n.translate import trlt


class ExportMatrix(QgsProcessingAlgorithm):



    def name(self):
        return "exportmatrices"






    def tr(self, message):
        return trlt("ExportMatrix", message)
