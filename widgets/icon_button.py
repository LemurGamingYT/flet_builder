from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.STAR)
class IconButton(Widget):
    """Displays an icon that can be clicked."""

    icon: ft.IconData = field(default=ft.Icons.ABC, metadata={'category': 'content'})
    icon_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    icon_size: int | None = field(default=None, metadata={'category': 'appearance'})

    def build(self, ctx: BuildContext):
        info(f'creating icon button control {self.name}')

        if len(self.children) == 0:
            content = self.icon
        else:
            content = ft.Row(
                controls=[
                    ft.Icon(self.icon),
                    *self.build_children(ctx)
                ],
                expand=True
            )

        return ft.IconButton(content, icon_color=self.icon_color.get_value(), icon_size=self.icon_size, **self.base_widget_kwargs())
