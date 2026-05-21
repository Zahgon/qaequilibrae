from qgis.core import QgsProcessingAlgorithm
from typing import Optional, Callable


class QAequilibraEProcessingAlgorithm(QgsProcessingAlgorithm):
    def __init__(
        self,
        menu_action_func: Optional[Callable] = None,
        name: str = "",
        display_name: str = "",
        group: str = "",
        group_id: str = "",
        help_string: str = "",
        tags: list[str] = None,
    ):
        super().__init__()
        self.menu_action_func = menu_action_func
        self._name = name
        self._display_name = display_name
        self._group = group
        self._group_id = group_id
        self._help_string = help_string
        self._tags = tags if tags is not None else []

    def initAlgorithm(self, config=None):
        pass


    def name(self):
        return self._name






