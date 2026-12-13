from dataclasses import dataclass, field

import flet as ft

from widgets import LAYOUT_CATEGORY_METADATA, BuildContext, LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.VIEW_COLUMN)
class Row(LayoutWidget):
    """Aligns children widgets horizontally."""

    horizontal_alignment: ft.MainAxisAlignment = field( # type: ignore
        default=ft.MainAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA}
    )
    vertical_alignment: ft.CrossAxisAlignment = field( # type: ignore
        default=ft.CrossAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA}
    )

    def alignment_keys(self) -> tuple[str, str]:
        return 'vertical_alignment', 'alignment'
    
    def build(self, ctx: BuildContext):
        return ft.Row(controls=self.build_children(ctx), **self.base_widget_kwargs())
