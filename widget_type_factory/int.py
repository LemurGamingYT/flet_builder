import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type, text_field


@register_type(int)
def int_field(obj: FieldConstructionObject[int]):
    # TODO: input validation for decimals and other characters
    def on_change(e: ft.Event[ft.TextField]):
        if e.control.value == '':
            if obj.can_be_none:
                obj.value = None
            else:
                obj.value = 0
        else:
            obj.value = int(e.control.value)
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            text_field(obj.value, on_change=on_change, keyboard_type=ft.KeyboardType.NUMBER)
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
