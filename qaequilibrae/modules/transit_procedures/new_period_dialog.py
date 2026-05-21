from os.path import join, dirname

from qgis.PyQt import QtWidgets, uic, QtCore

FORM_CLASS, _ = uic.loadUiType(join(dirname(__file__), "forms/ui_add_period.ui"))


class NewPeriodDialog(QtWidgets.QDialog, FORM_CLASS):
    def __init__(self, qgis_project):
        QtWidgets.QDialog.__init__(self, None, QtCore.Qt.WindowStaysOnTopHint)
        qgis_project.block_change_scenario()

        try:
            self.qgis_project = qgis_project
            self.setupUi(self)
            self.error = []

            self.but_add.clicked.connect(self.exit_procedure)

            self.finished.connect(self.qgis_project.allow_change_scenario)
        except Exception as e:
            qgis_project.allow_change_scenario()
            raise e


