from dataclasses import Field, field, fields

import flet as ft

from serialise import serialisable_type
from widget_type_factory import FieldConstructionObject, create_typed_widget_property, property_field_text, register_type
from widget_type_factory.colors import Color


@serialisable_type('ButtonStyle')
@ft.value
class ButtonStyle:
    text_color: Color = field(default_factory=Color)
    bgcolor: Color = field(default_factory=Color)


@register_type(ButtonStyle)
def button_style(obj: FieldConstructionObject[ButtonStyle]):
    style_fields = {f.name: f for f in fields(ButtonStyle)}
    return ft.Row(
        controls=[
            property_field_text(obj.field.name.removesuffix('_style')),
            ft.Column(
                controls=[
                    create_typed_widget_property(obj.value, style_fields['text_color'], obj.builder),
                    create_typed_widget_property(obj.value, style_fields['bgcolor'], obj.builder)
                ]
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
