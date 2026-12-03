from dataclasses import dataclass
from logging import info

import flet as ft

from widgets import BuildContext, LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_AGENDA)
class Column(LayoutWidget):
    """Aligns children widgets vertically."""
    
    def build(self, ctx: BuildContext):
        info(f'creating column node {self.name}')
        
        return ft.Column(controls=self.build_children(ctx), **self.base_widget_kwargs())
