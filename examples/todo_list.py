from pathlib import Path
from typing import cast

import flet as ft

from runtime import App
from widgets.checkbox import Checkbox


class Todo_ListApp(App):
    def __init__(self, page: ft.Page) -> None:
        super().__init__(page)

        self.todos_column: ft.Column = self.find('todos_column')
    
    def add_todo(self, e: ft.Event[ft.TextField]):
        todo = e.control.value
        container_widget = self.widget_from_file(Path(__file__).parent / 'todo_container_template.ft')
        checkbox = cast(Checkbox, container_widget.find('checkbox'))
        checkbox.label = todo
        
        container = container_widget.build(self._ctx)
        self.todos_column.controls.append(container)
        self.todos_column.update()

        e.control.value = ''
        e.control.update()

def main(page: ft.Page):
    Todo_ListApp(page)

if __name__ == '__main__':
    ft.run(main)
