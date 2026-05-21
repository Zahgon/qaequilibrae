# From http://gis.stackexchange.com/questions/45094/how-to-programatically-check-for-a-mouse-click-in-qgis
# By Nathan Woodrow
from PyQt5.QtCore import pyqtSignal
from qgis.gui import QgsMapTool


class PointTool(QgsMapTool):
    signal = pyqtSignal(object)

    def __init__(self, canvas):
        QgsMapTool.__init__(self, canvas)
        self.canvas = canvas




    def activate(self):
        pass

    def deactivate(self):
        pass



