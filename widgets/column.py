from dataclasses import dataclass
from logging import info

import flet as ft

from widgets import LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_AGENDA)
class Column(LayoutWidget):
    """Aligns children widgets vertically."""
    
    def build(self):
        info(f'creating column node {self.name}')
        
        controls = []
        for child in self.children:
            info(f'creating column child control {child.name}')
            controls.append(child.build())

        return ft.Column(controls=controls, **self.base_widget_kwargs())
