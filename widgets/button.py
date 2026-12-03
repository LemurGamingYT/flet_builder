from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.SMART_BUTTON)
class Button(Widget):
    """Basic clickable text widget."""
    
    text: str = field(default='Button', metadata={'category': 'content'})
    
    color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    bgcolor: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    
    icon: ft.IconData | None = field(default=None, metadata={'category': 'content'})
    icon_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    icon_size: int | None = field(default=None, metadata={'category': 'appearance'})

    on_click: str | None = field(default=None, metadata={'category': 'events'})

    @property
    def btn_style(self):
        return ft.ButtonStyle(
            color=self.color.get_value(), bgcolor=self.bgcolor.get_value(), icon_color=self.icon_color.get_value(),
            icon_size=self.icon_size
        )

    def build(self, ctx: BuildContext):
        info(f'creating button control {self.name}')

        return ft.Button(
            content=self.text,
            icon=self.icon, style=self.btn_style,
            on_click=ctx.get_event_handler(self.on_click) if self.on_click is not None else None,
            **self.base_widget_kwargs()
        )
