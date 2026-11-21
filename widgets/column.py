from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import LAYOUT_CATEGORY_METADATA, Widget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_AGENDA)
class Column(Widget):
    """Aligns children widgets vertically."""
    
    vertical_alignment: ft.MainAxisAlignment = field(default=ft.MainAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    horizontal_alignment: ft.CrossAxisAlignment = field(default=ft.CrossAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    tight: bool = field(default=False, metadata={**LAYOUT_CATEGORY_METADATA})
    wrap: bool = field(default=False, metadata={**LAYOUT_CATEGORY_METADATA})
    
    def build(self):
        info(f'creating column node {self.name}')
        
        controls = []
        for child in self.children:
            info(f'creating column child control {child.name}')
            controls.append(child.build())

        return ft.Column(
            controls=controls, tight=self.tight, wrap=self.wrap,
            alignment=self.vertical_alignment, horizontal_alignment=self.horizontal_alignment,
            **self.base_widget_kwargs()
        )
