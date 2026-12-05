from typing import cast

import flet as ft

from runtime import App
from widgets import Widget
from widgets.checkbox import Checkbox


@ft.value
class TodoItem:
    label: str
    completed: bool = False

class Todo_ListApp(App):
    def __init__(self, page: ft.Page) -> None:
        super().__init__(page)

        self.todos_column = self.find('todos_column', ft.Column)
        
        self.todos: list[TodoItem] = []
    
    def add_todo(self, e: ft.Event[ft.TextField]):
        def change_checkbox_label(child: Widget):
            checkbox = cast(Checkbox, child.find('checkbox'))
            checkbox.label = todo
            checkbox.on_change = self._ctx.get_event_handler('check_todo')
        
        todo = e.control.value
        container = self.clone('todo_container', ft.Container, change_checkbox_label, visible=True)
        self.todos.append(TodoItem(todo))
        self.todos_column.controls.append(container)
        self.todos_column.update()

        e.control.value = ''
        e.control.update()

    def check_todo(self, e: ft.Event[ft.Checkbox]):
        for item in self.todos:
            if item.label != e.control.label:
                continue

            item.completed = bool(e.control.value)

def main(page: ft.Page):
    Todo_ListApp(page)

if __name__ == '__main__':
    ft.run(main)
