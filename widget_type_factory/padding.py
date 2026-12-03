import flet as ft

from serialise import serialisable_type
from widget_type_factory import FieldConstructionObject, property_field_text, register_type, text_field


@serialisable_type('Padding')
@ft.value
class Padding:
    left: int = 0
    top: int = 0
    right: int = 0
    bottom: int = 0

    def get_value(self):
        return ft.Padding.only(left=self.left, top=self.top, right=self.right, bottom=self.bottom)

@register_type(Padding)
def padding_value(obj: FieldConstructionObject[Padding]):
    assert obj.value is not None
    def change_value(field_name: str, e: ft.Event[ft.TextField]):
        value = int(e.control.value or '0')
        new_value = obj.value
        setattr(new_value, field_name, value)
        
        obj.value = new_value
    
    container = ft.Container(content=ft.Column(
        controls=[
            ft.Row(
                controls=[
                    property_field_text('left'),
                    text_field(obj.value.left, width=100, on_change=lambda e: change_value('left', e))
                ],
                alignment=ft.MainAxisAlignment.CENTER
            ),
            ft.Row(
                controls=[
                    property_field_text('top'),
                    text_field(obj.value.top, width=100, on_change=lambda e: change_value('top', e))
                ]
            ),
            ft.Row(
                controls=[
                    property_field_text('right'),
                    text_field(obj.value.right, width=100, on_change=lambda e: change_value('right', e))
                ]
            ),
            ft.Row(
                controls=[
                    property_field_text('bottom'),
                    text_field(obj.value.bottom, width=100, on_change=lambda e: change_value('bottom', e))
                ]
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    ))
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            container
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
