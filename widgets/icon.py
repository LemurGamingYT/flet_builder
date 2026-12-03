from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.STAR)
class Icon(Widget):
    """Displays a single icon with the given color and size."""
    
    icon: ft.IconData = field(default=ft.Icons.ABC, metadata={'category': 'content'})
    icon_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    icon_size: int | None = field(default=None, metadata={'category': 'appearance'})

    def build(self, ctx: BuildContext):
        info(f'creating icon control {self.name}')

        return ft.Icon(self.icon, color=self.icon_color.get_value(), size=self.icon_size, **self.base_widget_kwargs())
