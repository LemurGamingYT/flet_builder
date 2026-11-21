from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import Widget, register_widget


@dataclass
@register_widget(ft.Icons.SQUARE)
class Container(Widget):
    """A customisable container for other widgets."""
    
    bgcolor: ft.Colors | None = field(default=None, metadata={'category': 'appearance'})
    ink: bool = field(default=False, metadata={'category': 'appearance'})
    ink_color: ft.Colors | None = field(default=None, metadata={'category': 'appearance'})
    
    def build(self):
        info(f'creating container control {self.name}')

        content = None
        if len(self.children) == 1:
            content = self.children[0].build()
        elif len(self.children) > 1:
            content = ft.Column(
                controls=self.build_children(),
                expand=True
            )

        return ft.Container(
            content=content, bgcolor=self.bgcolor, ink=self.ink,
            on_click=(lambda: None) if self.ink else None,
            **self.base_widget_kwargs()
        )
