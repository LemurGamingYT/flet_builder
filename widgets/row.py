from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import LAYOUT_CATEGORY_METADATA, Widget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_COLUMN)
class Row(Widget):
    """Aligns children widgets horizontally."""
    
    vertical_alignment: ft.CrossAxisAlignment = field(default=ft.CrossAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    horizontal_alignment: ft.MainAxisAlignment = field(default=ft.MainAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    tight: bool = field(default=False, metadata={**LAYOUT_CATEGORY_METADATA})
    wrap: bool = field(default=False, metadata={**LAYOUT_CATEGORY_METADATA})
    
    def build(self):
        info(f'creating row node {self.name}')

        controls = []
        for child in self.children:
            info(f'creating row child control {child.name}')
            controls.append(child.build())

        return ft.Row(
            controls=controls, tight=self.tight, wrap=self.wrap,
            alignment=self.horizontal_alignment, vertical_alignment=self.vertical_alignment,
            **self.base_widget_kwargs()
        )
