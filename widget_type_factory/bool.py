import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type


@register_type(bool)
def bool_switch(obj: FieldConstructionObject[bool]):
    def on_change(e: ft.Event[ft.Switch]):
        obj.value = e.control.value or None if obj.can_be_none else e.control.value
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name, expand=True),
            ft.Switch(
                value=obj.value or False,
                width=50,
                height=30,
                on_change=on_change
            )
        ]
    )
