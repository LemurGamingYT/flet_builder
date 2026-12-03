import flet as ft

from custom_widgets.collapsable_container import CollapsableContainer


def main(page: ft.Page):
    page.title = 'Test'
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def on_click():
        column.controls.append(ft.Text('I am text!'))
        container.update()

    column = ft.Column(controls=[ft.Button('Click Me!', on_click=on_click)])
    container = CollapsableContainer(
        content=column,
        title='Collapse'
    )
    page.add(container)

if __name__ == '__main__':
    ft.run(main)
