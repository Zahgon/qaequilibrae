from qgis.PyQt.QtCore import QCoreApplication


class messages:






    def tr(self, text):
        return QCoreApplication.translate("messages", text)
