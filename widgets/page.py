from dataclasses import dataclass, field

import flet as ft

from widgets import LAYOUT_CATEGORY_METADATA, BuildContext, LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.ARTICLE)
class Page(LayoutWidget):
    """The page itself, the root of the rest of the widgets."""

    expand: bool | None = field(default=True, metadata={**LAYOUT_CATEGORY_METADATA})

    def build(self, ctx: BuildContext):
        return ft.Column(controls=self.build_children(ctx), **self.base_widget_kwargs())
