from dataclasses import replace
from json import loads
from pathlib import Path
from typing import Any, Callable, Optional

import flet as ft

from loader import autoload_dir
from serialise import deserialise_widget
from widgets import BuildContext, Widget


class App:
    def __init__(self, page: ft.Page) -> None:
        self.page = page

        autoload_dir(Path.cwd() / 'widgets')
        
        self._current_path = Path(__file__).parent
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

    def find[T](self, name: str, name_type: type[T]) -> T:
        widget = self._ctx._name_map[name]
        assert isinstance(widget, name_type)
        
        return widget

    def clone[T](
        self, name: str, name_type: type[T],
        edit_children: Optional[Callable[[Widget], None]] = None,
        **property_changes: Any
    ) -> T:
        widget = self._root.find(name)
        assert widget is not None
        
        cloned_widget = replace(widget, **property_changes)
        if edit_children is not None:
            for child in cloned_widget.children:
                edit_children(child)
        
        control = cloned_widget.build(self._ctx)
        assert isinstance(control, name_type)

        return control

    def widget_from_file(self, path: Path):
        src = path.read_bytes()
        data = loads(src)
        return deserialise_widget(data)

    def control_from_file(self, path: Path):
        widget = self.widget_from_file(path)
        return widget.build(self._ctx)
