from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import Widget, register_widget


@dataclass
@register_widget(ft.Icons.SMART_BUTTON)
class Button(Widget):
    """Basic clickable text widget."""
    
    text: str = field(default='Button', metadata={'category': 'content'})
    color: ft.Colors | None = field(default=None, metadata={'category': 'appearance'})
    bgcolor: ft.Colors | None = field(default=None, metadata={'category': 'appearance'})
    icon: ft.IconData | None = field(default=None, metadata={'category': 'content'})
    icon_color: ft.Colors | None = field(default=None, metadata={'category': 'appearance'})

    def build(self):
        info(f'creating button control {self.name}')

        return ft.Button(
            content=self.text, color=self.color, bgcolor=self.bgcolor, icon=self.icon, icon_color=self.icon_color,
            **self.base_widget_kwargs()
        )
