from dataclasses import dataclass
from logging import info

import flet as ft

from widgets import BuildContext, LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_COLUMN)
class Row(LayoutWidget):
    """Aligns children widgets horizontally."""

    def alignment_keys(self) -> tuple[str, str]:
        return 'vertical_alignment', 'alignment'
    
    def build(self, ctx: BuildContext):
        info(f'creating row node {self.name}')

        return ft.Row(controls=self.build_children(ctx), **self.base_widget_kwargs())
