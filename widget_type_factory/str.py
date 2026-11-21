import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type, text_field


@register_type(str)
def str_field(obj: FieldConstructionObject[str]):
    # TODO: check if name already taken when renaming a widget
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            text_field(obj.value, on_change=lambda e: obj.builder.set_value(obj.widget, obj.field, e.control.value))
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
