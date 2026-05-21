import importlib.util as iutil
import sys
from string import ascii_letters

from qgis.core import QgsProcessing, QgsProcessingMultiStepFeedback, QgsProcessingParameterVectorLayer
from qgis.core import QgsProcessingAlgorithm
from qgis.core import QgsProcessingParameterField, QgsProcessingParameterFile

from qaequilibrae.i18n.translate import trlt
from qaequilibrae.modules.common_tools import geodataframe_from_layer


class AddLinksFromLayer(QgsProcessingAlgorithm):



    def name(self):
        return "addlinksfromlayer"






    def tr(self, message):
        return trlt("AddLinksFromLayer", message)
