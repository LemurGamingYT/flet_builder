from dataclasses import Field, field, fields

import flet as ft

from widget_type_factory import FieldConstructionObject, create_typed_widget_property, register_type
from widget_type_factory.colors import Color


@ft.value
class ButtonStyle:
    text_color: Color = field(default_factory=Color)
    bgcolor: Color = field(default_factory=Color)


@register_type(ButtonStyle)
def button_style(obj: FieldConstructionObject[ButtonStyle]):
    style_fields = {f.name: f for f in fields(ButtonStyle)}
    return ft.Column(
        controls=[
            create_typed_widget_property(obj.value, style_fields['text_color'], obj.builder),
            create_typed_widget_property(obj.value, style_fields['bgcolor'], obj.builder)
        ]
    )
