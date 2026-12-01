from enum import Enum

import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_condition


@register_condition(lambda value_type: issubclass(value_type, Enum))
def enum_dropdown(obj: FieldConstructionObject[Enum]):
    def on_select(e: ft.Event[ft.Dropdown]):
        obj.value = obj.value_type(e.control.value)
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            ft.Dropdown(
                value=obj.value.name.lower() if obj.value is not None else None,
                width=150,
                height=50,
                content_padding=4,
                filled=True,
                fill_color=ft.Colors.SURFACE_CONTAINER_LOW,
                border={
                    ft.ControlState.DEFAULT: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE_VARIANT)),
                    ft.ControlState.HOVERED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE)),
                    ft.ControlState.FOCUSED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.PRIMARY))
                },
                options=[
                    ft.DropdownOption(opt.value, opt.name.lower())
                    for opt in list(obj.value_type)
                ],
                on_select=on_select
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
