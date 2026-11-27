from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import Widget, register_widget


@dataclass
@register_widget(ft.Icons.SQUARE)
class Container(Widget):
    """A customisable container for other widgets."""
    
    bgcolor: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    ink: bool = field(default=False, metadata={'category': 'appearance'})
    ink_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    
    # padding: Padding = field(default_factory=Padding, metadata={**LAYOUT_CATEGORY_METADATA})
    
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
            content=content, bgcolor=self.bgcolor.get_value(), ink=self.ink,
            on_click=(lambda: None) if self.ink else None,
            # padding=self.padding.get_value(),
            **self.base_widget_kwargs()
        )
