from os.path import dirname, join

import pandas as pd
from qgis.PyQt.QtWidgets import QAbstractItemView, QTabWidget
from qgis.core import QgsProject, QgsVectorLayerJoinInfo

from qaequilibrae.modules.common_tools import BaseDialog, PandasModel, layer_from_dataframe
from qaequilibrae.modules.matrix_procedures.display_aequilibrae_formats_dialog import DisplayAequilibraEFormatsDialog
from qaequilibrae.modules.matrix_procedures.load_result_table import load_result_table
from qaequilibrae.modules.matrix_procedures.matrix_lister import list_matrices
from qaequilibrae.modules.matrix_procedures.results_lister import list_results


class LoadProjectDataDialog(BaseDialog):
    def __init__(self, qgis_project, from_project: bool = True):
        super().__init__(
            ui_file=join(dirname(__file__), "forms/ui_project_data.ui"),
            qgis_project=qgis_project,
            from_project=from_project,
        )



    def load_matrices(self):
        self.matrices = list_matrices(self.project)

        self.matrices_model = PandasModel(self.matrices)
        self.list_matrices.setModel(self.matrices_model)



    def load_result_table(self):
        idx = [x.row() for x in list(self.list_results.selectionModel().selectedRows())]
        if not idx:
            return
        table_name = self.results["table_name"][idx[0]]
        if self.results["WARNINGS"][idx[0]] != "":
            return

        res_table = load_result_table(self.project, table_name)
        lyr = layer_from_dataframe(res_table, table_name)

        if self.chb_join.isChecked():
            procedure = self.results.loc[self.results["table_name"] == table_name]["procedure"].values[0]
            if procedure == "transit assignment":
                self.link_layer = self.qgis_project.layers["transit_links"][0]
            else:
                self.link_layer = self.qgis_project.layers["links"][0]
            rem = [lien.joinLayerId() for lien in self.link_layer.vectorJoins()]
            for lien_id in rem:
                self.link_layer.removeJoin(lien_id)
            QgsProject.instance().addMapLayer(self.link_layer)

            lien = QgsVectorLayerJoinInfo()
            lien.setJoinFieldName("link_id")
            lien.setTargetFieldName("link_id")
            lien.setJoinLayerId(lyr.id())
            lien.setUsingMemoryCache(True)
            lien.setJoinLayer(lyr)
            lien.setPrefix(f"{table_name}_")
            self.link_layer.addJoin(lien)



