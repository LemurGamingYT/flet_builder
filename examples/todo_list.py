from pathlib import Path
from typing import cast

import flet as ft

from runtime import App
from widgets.checkbox import Checkbox


@ft.value
class TodoItem:
    label: str
    completed: bool = False

class Component:
    def __init__(self, app: App, ui_file: Path) -> None:
        self._app = app
        self._ui_file = ui_file

        self.widget = app.widget_from_file(ui_file)
        self.widget.visible = True

    def build(self):
        return self.widget.build(self._app._ctx)

class TodoContainer(Component):
    def __init__(self, app: App, label: str, on_change: ft.Event[ft.Checkbox], completed = False) -> None:
        super().__init__(app, Path(__file__).parent / 'todo_container.ft')
        
        self.completed = completed
        self.on_change = on_change
        self.label = label
        
        self.checkbox = cast(Checkbox, self.widget.find('checkbox'))
        self.checkbox.label = label
        self.checkbox.on_change = self.check

    def check(self, e: ft.Event[ft.Checkbox]):
        self.completed = not self.completed

        assert callable(self.on_change)
        self.on_change(e)

class Todo_ListApp(App):
    def __init__(self, page: ft.Page) -> None:
        super().__init__(page)

        self.todos_column = self.find('todos_column', ft.Column)
        
        self.todos: list[TodoItem] = []
    
    def add_todo(self, e: ft.Event[ft.TextField]):
        todo = e.control.value
        container = TodoContainer(self, todo, self.on_check)
        self.todos.append(TodoItem(todo))
        self.todos_column.controls.append(container.build())
        self.todos_column.update()

        e.control.value = ''
        e.control.update()

    def on_check(self, e: ft.Event[ft.Checkbox]):
        print(e)

def main(page: ft.Page):
    Todo_ListApp(page)

if __name__ == '__main__':
    ft.run(main)
