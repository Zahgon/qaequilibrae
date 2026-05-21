__author__ = "Arthur Evrard"

import sys
from os.path import join
from pathlib import Path

from qgis.PyQt.QtGui import QIcon
from qgis.core import QgsProcessingProvider

provider_path = Path(__file__).parent.parent.parent
if str(provider_path) not in sys.path:
    sys.path.append(str(provider_path))


class Provider(QgsProcessingProvider):












    def id(self):
        """The ID used for identifying the provider."""
        pass

    def name(self):
        """The human friendly name of the plugin in Processing."""
        return "AequilibraE"

    def icon(self):
        """Icon used for the provider inside the Processing toolbox."""
        pass
