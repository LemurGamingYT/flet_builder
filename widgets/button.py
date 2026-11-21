from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import Widget, register_widget


@dataclass
@register_widget(ft.Icons.SMART_BUTTON)
class Button(Widget):
    """Basic clickable text widget."""
    
    text: str = field(default='Button', metadata={'category': 'content'})
    color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    bgcolor: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    icon: ft.IconData | None = field(default=None, metadata={'category': 'content'})
    icon_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})

    def build(self):
        info(f'creating button control {self.name}')

        return ft.Button(
            content=self.text, color=self.color.get_value(), bgcolor=self.bgcolor.get_value(),
            icon=self.icon, icon_color=self.icon_color.get_value(),
            **self.base_widget_kwargs()
        )
