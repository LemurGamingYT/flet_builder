import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type, text_field


@register_type(int)
def int_field(obj: FieldConstructionObject[int]):
    # TODO: input validation for decimals
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            text_field(obj.value, on_change=lambda e: obj.builder.set_value(
                obj.widget, obj.field, int(e.control.value or '0') if e.control.value or not obj.can_be_none else None
            ), keyboard_type=ft.KeyboardType.NUMBER)
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
