from json import loads
from pathlib import Path

import flet as ft

from loader import autoload_dir
from serialise import deserialise_widget
from widgets import BuildContext


class App:
    def __init__(self, page: ft.Page) -> None:
        self.page = page

        autoload_dir(Path.cwd() / 'widgets')
        
        self._current_path = Path.cwd()
        self._ui_path_name = self.__class__.__name__.removesuffix('App').lower()
        self._ui_path = self._current_path / f'{self._ui_path_name}.ft'
        if not self._ui_path.exists():
            raise FileNotFoundError(f'expected ui path {self._ui_path} to exist')

        ui_src = self._ui_path.read_bytes()
        ui_json = loads(ui_src)
        ui_json.pop('n')

        self._ctx = BuildContext(self)
        self._root = deserialise_widget(ui_json)
        self._root_build = self._root.build(self._ctx)
        self.page.add(self._root_build)

    def find(self, name: str):
        return self._ctx._name_map[name]

    def widget_from_file(self, path: Path):
        src = path.read_bytes()
        data = loads(src)
        return deserialise_widget(data)

    def control_from_file(self, path: Path):
        widget = self.widget_from_file(path)
        return widget.build(self._ctx)
