import importlib.util as iutil
import sys

import yaml
from qgis.core import QgsProcessingAlgorithm, QgsProcessingMultiStepFeedback, QgsProcessingParameterFile
from qgis.core import QgsProcessingParameterFileDestination, QgsProcessingParameterString, QgsProcessingException
from qgis.core import QgsMessageLog, Qgis

from qaequilibrae.i18n.translate import trlt


class MatrixCalculator(QgsProcessingAlgorithm):



    def name(self):
        return "matrixcalc"






    def tr(self, message):
        return trlt("MatrixCalculator", message)
