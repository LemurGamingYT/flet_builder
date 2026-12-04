from asyncio import create_task
from dataclasses import Field, fields
from datetime import datetime
from json import dumps, loads
from logging import info
from pathlib import Path
from typing import cast

import flet as ft

from hierarchy import HierarchyButton
from serialise import deserialise_widget, serialise_widget
from widget_type_factory import create_typed_widget_property
from widgets import WIDGET_MAP, BuildContext, Widget
from widgets.page import Page


class Builder:
    def __init__(self, page: ft.Page):
        self.page = page

        self.theme = ft.Theme()
        self.page.theme = self.theme

        self.page.on_error = self.on_error

        self.page.title = 'Flet Builder'
        self.page.spacing = 0
        self.page.padding = 0

        self.root = Page('root')
        self.selected = None
        self.n = 0

        self.hierarchy_col = ft.Column(expand=True, spacing=0, scroll=ft.ScrollMode.AUTO)
        
        self.sidebar = ft.Container(
            content=self.hierarchy_col,
            bgcolor=ft.Colors.SURFACE_CONTAINER_LOWEST,
            width=300,
            padding=4
        )

        self.canvas = ft.Container(expand=True)

        self.properties_col = ft.Column(expand=True, spacing=8, scroll=ft.ScrollMode.AUTO)
        self.properties_tab = ft.Container(
            padding=4,
            content=self.properties_col,
            bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
            width=300
        )

        self.header = ft.Container(
            content=ft.Row(
                controls=[
                    ft.IconButton(ft.Icons.SAVE, on_click=self.save_root),
                    ft.IconButton(ft.Icons.FOLDER_OPEN, on_click=self.pick_json_root)
                ]
            ),
            bgcolor=ft.Colors.SURFACE_CONTAINER
        )

        self.update_hierarchy(update=False)
        self.update_properties(update=False)

        row = ft.Row(
            controls=[
                self.sidebar,
                ft.VerticalDivider(width=1),
                self.canvas,
                ft.VerticalDivider(width=1),
                self.properties_tab
            ],
            spacing=0,
            expand=True
        )
        
        self.page.add(self.header, ft.Divider(height=1), row)

    def insert_widget(self, widget_type: type[Widget], parent: Widget):
        widget = widget_type(f'{widget_type.__name__.lower()}_{self.n}', parent)
        self.n += 1

        info(f'adding new widget {widget.name} to {parent.name}')
        
        parent.children.append(widget)

        self.selected = widget

        self.update()

    def update(self):
        self.update_hierarchy()
        self.update_canvas()
        self.update_properties()

    def update_canvas(self):
        info(f'{"-" * 10} rebuilding canvas {"-" * 10}')

        ctx = BuildContext()
        self.canvas.content = self.root.build(ctx)
        self.canvas.update()

    def update_hierarchy(self, update = True):
        info('rebuilding hierarchy')

        self.hierarchy_col.controls.clear()

        def recurse(widget: Widget, depth: int):
            def insert_widget(widget_type):
                self.insert_widget(widget_type, widget)
                self.page.pop_dialog()

            def show_dialog():
                dialog = ft.AlertDialog(
                    title='Add Widget',
                    content=ft.Column(
                        controls=[
                            ft.Container(
                                bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH,
                                content=ft.Column(
                                    controls=[
                                        ft.Row(
                                            controls=[
                                                ft.Text(name, size=13, weight=ft.FontWeight.BOLD),
                                                ft.Icon(data.icon)
                                            ],
                                            alignment=ft.MainAxisAlignment.SPACE_AROUND
                                        ),
                                        ft.Text(data.description, color=ft.Colors.OUTLINE)
                                    ],
                                    expand=True,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                                ),
                                ink=True,
                                on_click=lambda _, t=data.widget_type: insert_widget(t)
                            )
                            for name, data in WIDGET_MAP.items()
                        ],
                        scroll=ft.ScrollMode.AUTO
                    ),
                    scrollable=True
                )
                self.page.show_dialog(dialog)

            def submit_name(new_name: str):
                widget.name = new_name
                self.update_hierarchy()
                self.update_properties()

            btn = HierarchyButton(
                data=widget, depth=depth, is_selected=self.selected is not None and self.selected.name == widget.name,
                on_add=show_dialog, on_select=lambda: self.select(widget.name), on_delete=lambda: self.delete(widget.name),
                on_rename=submit_name, on_export=lambda: cast(None, create_task(self.save(widget))),
                on_move_up=lambda: self.move_up(widget.name), on_move_down=lambda: self.move_down(widget.name)
            )
            
            self.hierarchy_col.controls.append(btn)

            for child in widget.children:
                assert child.parent == widget,\
                    f'Something went wrong with the hierarchy: {child.name}\'s parent should be {widget.name}, but it is not'
                recurse(child, depth + 1)

        recurse(self.root, 0)

        if update:
            self.hierarchy_col.update()

    def delete(self, name: str):
        widget = self.root.find(name)
        assert widget is not None
        assert widget.parent is not None # TODO: this will happen when the root is attempted to be deleted
        
        widget.parent.children.remove(widget)

        if self.selected and self.selected.name == name:
            self.selected = None
        
        self.update()

    def select(self, name: str):
        widget = self.root.find(name)
        assert widget is not None

        self.selected = widget
        self.update()
        
        info(f'selected widget with name {name}')

    def _move(self, name: str, direction: int):
        widget = self.root.find(name)
        assert widget is not None

        parent = widget.parent
        if parent is None:
            return

        index = parent.index_child(name)
        target = index + direction

        if 0 <= target < len(parent.children):
            # swap with siblings
            parent.children[index], parent.children[target] = parent.children[target], parent.children[index]
        else:
            # edge of parent, go to grandparent
            grandparent = parent.parent
            if grandparent is None:
                return # parent is root

            parent.children.pop(index)

            parent_index = grandparent.index_child(parent.name)
            insert_at = parent_index if direction < 0 else parent_index + 1
            grandparent.children.insert(insert_at, widget)

            widget.parent = grandparent

        self.update()

    def move_up(self, name: str):
        self._move(name, -1)

    def move_down(self, name: str):
        self._move(name, 1)

    def update_properties(self, update = True):
        self.properties_col.controls.clear()
        if self.selected is None:
            if update:
                self.properties_col.update()
            
            return

        widget = self.root.find(self.selected.name)
        if widget is None:
            return

        data = WIDGET_MAP[widget.key]
        self.properties_col.controls.append(ft.Row(
            controls=[
                ft.Text(widget.name, size=15, weight=ft.FontWeight.BOLD),
                ft.Icon(data.icon)
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        ))

        categories = {}
        for f in fields(widget):
            if f.metadata.get('skip', False):
                continue

            category = f.metadata.get('category', 'uncategorised')
            categories.setdefault(category, [])

            info(f'updating {widget.name}\'s {f.name} property')
            control = create_typed_widget_property(widget, f, self)
            categories[category].append(control)

        for category, controls in categories.items():
            self.properties_col.controls.extend((
                ft.Divider(height=1),
                ft.Text(category.upper(), size=13, weight=ft.FontWeight.W_500),
                *controls
            ))

        if update:
            self.properties_col.update()

    def set_value(self, widget: Widget, f: Field, new_value):
        info(f'changing {f.name} on {widget.name} to {new_value}')
        
        setattr(widget, f.name, new_value)
        self.update_canvas()
        self.update_hierarchy()

    def get_root_save_data(self):
        data = serialise_widget(self.root)
        data['n'] = self.n

        return data

    def on_error(self):
        data = self.get_root_save_data()
        src = dumps(data, indent=2)
        
        time = datetime.now().strftime('%d-%m-%y %H-%M-%S')
        autosave_dir = Path(__file__).parent / 'autosave'
        autosave_file = autosave_dir / f'{time}.ft'
        autosave_file.write_text(src)

    async def save_data(self, data):
        src = dumps(data, indent=2)
        save_path = await ft.FilePicker().save_file(
            'Save widget', file_name='ui.ft',
            file_type=ft.FilePickerFileType.CUSTOM, allowed_extensions=['ft'],
            src_bytes=src.encode()
        )
        if not save_path:
            return

        target = Path(save_path)
        if target.suffix.lower() != '.ft':
            target = target.with_name(f'{target.name}.ft')

        target.write_text(src, encoding='utf-8')

    async def save(self, widget: Widget):
        data = serialise_widget(widget)
        await self.save_data(data)

    async def save_root(self):
        data = self.get_root_save_data()
        await self.save_data(data)

    async def pick_json_root(self):
        json_save_file = await ft.FilePicker().pick_files(
            'Open project', with_data=True,
            file_type=ft.FilePickerFileType.CUSTOM, allowed_extensions=['ft']
        )

        if not json_save_file:
            return

        save_file = json_save_file[0]
        assert save_file.bytes is not None

        data = loads(save_file.bytes)
        if 'n' in data:
            self.n = data.pop('n')
        else:
            self.n = 0
        
        self.root = deserialise_widget(data)
        self.update()
