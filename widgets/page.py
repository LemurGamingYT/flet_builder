from dataclasses import dataclass
from logging import info

import flet as ft

from widgets import LayoutWidget, register_widget


@dataclass
@register_widget(ft.Icons.ARTICLE)
class Page(LayoutWidget):
    """The page itself, the root of the rest of the widgets."""

    def build(self):
        info(f'creating page control {self.name}')
        
        controls = []
        for child in self.children:
            info(f'creating page child control {child.name}')
            controls.append(child.build())

        return ft.Column(controls=controls, **self.base_widget_kwargs())
