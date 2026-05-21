import importlib.util as iutil

from qgis.core import QgsProcessingAlgorithm, QgsProcessingParameterFile, QgsProcessingException

from qaequilibrae.i18n.translate import trlt


class NetworkSimplifier(QgsProcessingAlgorithm):

    PROJECT_FOLDER = "PROJECT_FOLDER"



    def name(self):
        return self.tr("Network simplifier")






    def tr(self, message):
        return trlt("NetworkSimplifier", message)
