from typing import Callable, Optional

import flet as ft

import widgets


@ft.control
class HierarchyButton(ft.Container):
    depth: int = 0
    is_selected: bool = False
    is_collapsed: bool = False
    on_add: Optional[Callable[[], None]] = None
    on_select: Optional[Callable[[], None]] = None
    on_delete: Optional[Callable[[], None]] = None
    on_rename: Optional[Callable[[str], None]] = None
    on_move_up: Optional[Callable[[], None]] = None
    on_move_down: Optional[Callable[[], None]] = None
    on_collapse: Optional[Callable[[], None]] = None
    on_export: Optional[Callable[[], None]] = None

    @property
    def widget(self) -> widgets.Widget:
        return self.data
    
    def init(self):
        self._is_editting = False
        
        self.display_view = ft.Row(
            controls=[
                ft.Container(width=self.depth * 14),
                # ft.IconButton(ft.Icons.KEYBOARD_ARROW_DOWN, icon_size=20),
                ft.Text(self.widget.name, size=13, weight=ft.FontWeight.BOLD if self.is_selected else None, expand=True),
                ft.IconButton(ft.Icons.ADD, icon_size=20, on_click=self.on_add)
            ],
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            spacing=4,
            expand=True
        )

        self.edit_field = ft.TextField(self.widget.name, dense=True, expand=True, on_submit=self.submit_name)
        self.edit_view = ft.Row(
            controls=[
                ft.Container(width=self.depth * 14),
                self.edit_field,
                ft.IconButton(ft.Icons.CHECK, on_click=self.submit_name),
                ft.IconButton(ft.Icons.CANCEL, on_click=self.toggle_rename_view)
            ],
            spacing=4
        )

        self.display_container = ft.Container(
            content=self.display_view,
            padding=4,
            ink=True,
            bgcolor=ft.Colors.PRIMARY_CONTAINER if self.is_selected else None,
            on_click=self.on_select
        )

        self.content = ft.ContextMenu(
            content=self.display_container,
            secondary_items=[
                ft.PopupMenuItem(content='Move Up', on_click=self.on_move_up),
                ft.PopupMenuItem(content='Move Down', on_click=self.on_move_down),
                ft.PopupMenuItem(content='Rename', on_click=self.toggle_rename_view),
                ft.PopupMenuItem(content='Delete', on_click=self.on_delete),
                ft.PopupMenuItem(content='Export from here', on_click=self.on_export)
            ],
            secondary_trigger=ft.ContextMenuTrigger.DOWN
        )

    async def toggle_rename_view(self):
        self._is_editting = not self._is_editting
        self.display_container.content = self.edit_view if self._is_editting else self.display_view
        self.update()

        if self._is_editting:
            await self.edit_field.focus()

    async def submit_name(self):
        if not self._is_editting:
            return

        new_name = self.edit_field.value
        if new_name != '' and new_name != self.widget.name and self.on_rename is not None:
            self.on_rename(new_name)
        
        await self.toggle_rename_view()
