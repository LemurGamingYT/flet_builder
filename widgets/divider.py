from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widget_type_factory.size import Size
from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.HORIZONTAL_RULE)
class Divider(Widget):
    """Divides the page with a horizontal line."""
    
    height: int | None = field(default=None, metadata={'category': 'appearance'})
    thickness: int | None = field(default=None, metadata={'category': 'appearance'})
    color: Color = field(default_factory=Color, metadata={'category': 'appearance'})

    size: Size = field(default_factory=Size, metadata={'skip': True})

    def build(self, ctx: BuildContext):
        info(f'creating horizontal divider control {self.name}')

        return ft.Divider(height=self.height, thickness=self.thickness, color=self.color.get_value())
