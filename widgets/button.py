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
    overlay_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    shadow_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    
    icon: ft.IconData | None = field(default=None, metadata={'category': 'content'})
    icon_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    icon_size: int | None = field(default=None, metadata={'category': 'appearance'})
    
    mouse_cursor: ft.MouseCursor = field(default=ft.MouseCursor.BASIC, metadata={'category': 'appearance'})
    
    has_animation: bool = field(default=True, metadata={'category': 'animation'})
    animation_time: int = field(default=100, metadata={'category': 'animation'})

    @property
    def btn_style(self):
        return ft.ButtonStyle(
            color=self.color.get_value(), bgcolor=self.bgcolor.get_value(), icon_color=self.icon_color.get_value(),
            icon_size=self.icon_size, mouse_cursor=self.mouse_cursor, overlay_color=self.overlay_color.get_value(),
            shadow_color=self.shadow_color.get_value(), animation_duration=self.animation_time if self.has_animation else None
        )

    def build(self):
        info(f'creating button control {self.name}')

        return ft.Button(
            content=self.text,
            icon=self.icon, style=self.btn_style,
            **self.base_widget_kwargs()
        )
