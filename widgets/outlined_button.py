from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import Widget, register_widget


@dataclass
@register_widget(ft.Icons.SMART_BUTTON)
class OutlinedButton(Widget):
    """Clickable text widget with no background."""
    
    text: str = field(default='Button', metadata={'category': 'content'})
    icon: ft.IconData | None = field(default=None, metadata={'category': 'content'})
    icon_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})

    def build(self):
        info(f'creating button control {self.name}')

        if len(self.children) == 0:
            content = self.text
        elif len(self.children) == 1:
            content = self.children[0].build()
        else:
            content = ft.Column(
                controls=self.build_children(),
                expand=True
            )

        return ft.OutlinedButton(
            content=content, icon=self.icon, icon_color=self.icon_color.get_value(),
            **self.base_widget_kwargs()
        )
