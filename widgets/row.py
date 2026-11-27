from dataclasses import dataclass
from logging import info

import flet as ft

from widgets import LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_COLUMN)
class Row(LayoutWidget):
    """Aligns children widgets horizontally."""

    def alignment_keys(self) -> tuple[str, str]:
        return 'vertical_alignment', 'alignment'
    
    def build(self):
        info(f'creating row node {self.name}')

        controls = []
        for child in self.children:
            info(f'creating row child control {child.name}')
            controls.append(child.build())

        return ft.Row(controls=controls, **self.base_widget_kwargs())
