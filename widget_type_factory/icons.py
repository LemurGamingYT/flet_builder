from typing import cast

import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type


def get_icons_dictionary():
    icons = {}
    for icon_name in [ico for ico in dir(ft.Icons) if not ico.startswith('__') and ico.isupper()]:
        suffix = None
        if icon_name.endswith('_OUTLINED'):
            suffix = '_OUTLINED'
        elif icon_name.endswith('_SHARP'):
            suffix = '_SHARP'
        elif icon_name.endswith('_ROUND'):
            suffix = '_ROUND'
        elif icon_name.endswith('_ROUNDED'):
            suffix = '_ROUNDED'

        if suffix is None:
            icons.setdefault(icon_name, {})
            icons[icon_name][''] = icon_name
        else:
            base_icon_name = icon_name.removesuffix(suffix)
            if base_icon_name not in icons:
                icons.setdefault(icon_name, {})
                icons[icon_name][suffix[1:]] = icon_name
            else:
                icons[base_icon_name][suffix[1:]] = icon_name

    return icons

@register_type(ft.IconData)
def icons_picker(obj: FieldConstructionObject[ft.IconData]):
    # TODO: move this to global or something
    icons = get_icons_dictionary()
    
    def pick_icon(icon: ft.IconData):
        nonlocal icon_control
        obj.value = icon

        if icon_control is None:
            icon_control = ft.Icon(icon, size=30, aspect_ratio=1.0)
            row_controls.insert(0, icon_control)
        
        icon_control.icon = icon
        icon_text.value = icon.name
        container.update()
        
        obj.page.pop_dialog()
    
    def create_popup():
        def show_icon_variants(icon_name: str):
            def get_icon_name(suffix: str):
                if suffix == '':
                    return icon_name

                return f'{icon_name}_{suffix}'
            
            variants = icons[icon_name]
            grid.controls = [
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Icon(getattr(ft.Icons, get_icon_name(icon)), size=grid.max_extent),
                            ft.Text(icon, size=11, color=ft.Colors.GREY_600)
                        ],
                        expand=True,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    ink=True, on_click=lambda _, name=icon: pick_icon(getattr(ft.Icons, get_icon_name(name)))
                )
                for icon in variants
            ]

        def search(e: ft.Event[ft.TextField]):
            search_term = e.control.value.lower()
            if search_term == '':
                for container in containers:
                    container.visible = True
            else:
                for container in containers:
                    assert isinstance(container.data, str)
                    container.visible = container.data.lower().startswith(search_term)

            grid.update()
        
        # TODO: move icon dialog to global level
        containers: list[ft.Control] = [
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Icon(getattr(ft.Icons, icon)),
                        ft.Text(icon, size=11, color=ft.Colors.GREY_600)
                    ],
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),
                data=icon,
                ink=True, on_click=lambda _, name=icon: show_icon_variants(name)
            )
            for icon in icons
        ]

        grid = ft.GridView(
            expand=True,
            runs_count=5,
            max_extent=75,
            child_aspect_ratio=1,
            spacing=5,
            run_spacing=5,
            controls=containers,
            width=400
        )
        
        dialog = ft.AlertDialog(
            title='Pick Icon',
            content=ft.Column(
                controls=[
                    ft.TextField(hint_text='Search...', label='Search', on_change=search),
                    grid
                ]
            ),
            scrollable=True
        )

        obj.page.show_dialog(dialog)

    # TODO: show no icon if obj.value is None
    if obj.value is None:
        icon_control = None
    else:
        icon_control = ft.Icon(obj.value, size=30, aspect_ratio=1.0)
    
    icon_text = ft.Text(
        obj.value.name if obj.value is not None else 'None', size=13,
        color=ft.Colors.GREY_500 if obj.value is None else None
    )

    row_controls: list[ft.Control] = [icon_text]
    if icon_control is not None:
        row_controls.insert(0, icon_control)

    container = ft.Container(
        width=200,
        height=30,
        padding=4,
        ink=True,
        content=ft.Row(controls=row_controls),
        border=ft.Border.all(width=1, color=ft.Colors.OUTLINE_VARIANT),
        on_click=create_popup
    )
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            container
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
