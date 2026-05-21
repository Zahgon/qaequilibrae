import importlib.util as iutil
from math import ceil, floor, log10

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from qgis.core import QgsProcessingAlgorithm, QgsMessageLog, QgsProcessingParameterString
from qgis.core import QgsProcessingParameterEnum, QgsProcessingParameterFileDestination, Qgis
from qgis.utils import plugins

from qaequilibrae.i18n.translate import trlt


class TripLengthDistribution(QgsProcessingAlgorithm):

    def initAlgorithm(self, config=None):
        """
        Define parameters and outputs of the algorithm and attempt to load information
        from an open AequilibraE project (if available).
        """
        pass


    def name(self):
        return self.tr("Trip length distribution")






    def tr(self, message):
        return trlt("TripLengthDistribution", message)
