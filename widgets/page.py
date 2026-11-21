from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import LAYOUT_CATEGORY_METADATA, Widget, register_widget


@dataclass
@register_widget(ft.Icons.ARTICLE)
class Page(Widget):
    """The page itself, the root of the rest of the widgets."""

    expand: bool | None = field(default=True, metadata={**LAYOUT_CATEGORY_METADATA})
    vertical_alignment: ft.MainAxisAlignment = field(default=ft.MainAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    horizontal_alignment: ft.CrossAxisAlignment = field(default=ft.CrossAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    
    def build(self):
        info(f'creating page control {self.name}')
        
        controls = []
        for child in self.children:
            info(f'creating page child control {child.name}')
            controls.append(child.build())

        return ft.Column(
            controls=controls,
            alignment=self.vertical_alignment, horizontal_alignment=self.horizontal_alignment,
            **self.base_widget_kwargs()
        )
