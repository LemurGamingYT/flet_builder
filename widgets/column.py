from dataclasses import dataclass

import flet as ft

from widgets import BuildContext, LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_AGENDA)
class Column(LayoutWidget):
    """Aligns children widgets vertically."""
    
    def build(self, ctx: BuildContext):
        return ft.Column(controls=self.build_children(ctx), **self.base_widget_kwargs())
