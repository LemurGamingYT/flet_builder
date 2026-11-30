import flet as ft

from serialise import serialisable_type
from widget_type_factory import FieldConstructionObject, property_field_text, register_type


@serialisable_type('Size')
@ft.value
class Size:
    width: int | None = None
    height: int | None = None

@register_type(Size)
def width_height_size(obj: FieldConstructionObject[Size]):
    def change_width(e: ft.Event[ft.TextField]):
        old_size: Size = getattr(obj.widget, obj.field.name)
        new_size = Size(None if e.control.value == '' else int(e.control.value), old_size.height)
        obj.builder.set_value(obj.widget, obj.field, new_size)

    def change_height(e: ft.Event[ft.TextField]):
        old_size: Size = getattr(obj.widget, obj.field.name)
        new_size = Size(old_size.width, None if e.control.value == '' else int(e.control.value))
        obj.builder.set_value(obj.widget, obj.field, new_size)
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            ft.Row(
                controls=[
                    ft.TextField(
                        keyboard_type=ft.KeyboardType.NUMBER,
                        width=100,
                        height=30,
                        border={
                            ft.ControlState.DEFAULT: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE_VARIANT)),
                            ft.ControlState.HOVERED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE)),
                            ft.ControlState.FOCUSED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.PRIMARY))
                        },
                        filled=True,
                        bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
                        text_size=13,
                        content_padding=4,
                        icon=property_field_text('W'),
                        value=str(obj.value.width) if obj.value.width is not None else '',
                        hint_text='Default' if obj.value.width is None else None,
                        on_change=change_width
                    ),
                    ft.TextField(
                        keyboard_type=ft.KeyboardType.NUMBER,
                        width=100,
                        height=30,
                        border={
                            ft.ControlState.DEFAULT: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE_VARIANT)),
                            ft.ControlState.HOVERED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE)),
                            ft.ControlState.FOCUSED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.PRIMARY))
                        },
                        filled=True,
                        bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
                        text_size=13,
                        content_padding=4,
                        icon=property_field_text('H'),
                        value=str(obj.value.height) if obj.value.height is not None else '',
                        hint_text='Default' if obj.value.height is None else None,
                        on_change=change_height
                    )
                ]
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
