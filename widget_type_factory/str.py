import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type, text_field


@register_type(str)
def str_field(obj: FieldConstructionObject[str]):
    # TODO: check if name already taken when renaming a widget
    def on_change(e: ft.Event[ft.TextField]):
        obj.value = e.control.value
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            text_field(obj.value, on_change=on_change)
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
