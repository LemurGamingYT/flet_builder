from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.TEXT_FIELDS)
class Text(Widget):
    """A basic text widget."""
    
    text: str = field(default='Text', metadata={'category': 'content'})
    text_size: int | None = field(default=None, metadata={'category': 'appearance'})
    font_family: str | None = field(default=None, metadata={'category': 'appearance'})
    weight: ft.FontWeight | None = field(default=None, metadata={'category': 'appearance'})
    italic: bool = field(default=False, metadata={'category': 'appearance'})
    color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    
    def build(self, ctx: BuildContext):
        info(f'creating text control {self.name}')

        return ft.Text(
            value=self.text, size=self.text_size, font_family=self.font_family, weight=self.weight, italic=self.italic,
            color=self.color.get_value(),
            **self.base_widget_kwargs()
        )
