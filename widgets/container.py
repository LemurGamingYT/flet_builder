from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.colors import Color
from widget_type_factory.padding import Padding
from widgets import LAYOUT_CATEGORY_METADATA, BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.SQUARE)
class Container(Widget):
    """A customisable container for other widgets."""
    
    bgcolor: Color = field(default_factory=Color, metadata={'category': 'appearance'})
    ink: bool = field(default=False, metadata={'category': 'appearance'})
    ink_color: Color = field(default_factory=Color, metadata={'category': 'appearance'})

    shadow_spread_radius: int = field(default=0, metadata={'category': 'shadow'})
    shadow_blur_radius: int = field(default=0, metadata={'category': 'shadow'})
    shadow_color: Color = field(default_factory=Color, metadata={'category': 'shadow'})
    shadow_offset_x: int = field(default=0, metadata={'category': 'shadow'})
    shadow_offset_y: int = field(default=0, metadata={'category': 'shadow'})
    shadow_blur_style: ft.BlurStyle = field(default=ft.BlurStyle.NORMAL, metadata={'category': 'shadow'})
    
    padding: Padding = field(default_factory=Padding, metadata={**LAYOUT_CATEGORY_METADATA})
    
    def build(self, ctx: BuildContext):
        info(f'creating container control {self.name}')

        content = None
        if len(self.children) == 1:
            content = self.children[0].build(ctx)
            ctx.add_name(self.children[0].name, content)
        elif len(self.children) > 1:
            content = ft.Column(
                controls=self.build_children(ctx),
                expand=True
            )

        shadow = None
        if self.shadow_spread_radius != 0 or self.shadow_blur_radius != 0:
            shadow = ft.BoxShadow(
                self.shadow_spread_radius, self.shadow_blur_radius, self.shadow_color.get_value(ft.Colors.BLACK) or ft.Colors.BLACK,
                (self.shadow_offset_x, self.shadow_offset_y), self.shadow_blur_style
            )

        decoration = ft.BoxDecoration(
            bgcolor=self.bgcolor.get_value(),
            shadows=shadow
        )
        
        return ft.Container(
            content=content, ink=self.ink,
            on_click=(lambda: None) if self.ink else None,
            padding=self.padding.get_value(),
            foreground_decoration=decoration,
            **self.base_widget_kwargs()
        )
