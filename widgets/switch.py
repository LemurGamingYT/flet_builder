from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.TOGGLE_ON)
class Switch(Widget):
    """A switch with two options: on/off."""
    
    value: bool = field(default=False, metadata={'category': 'content'})
    label: str | None = field(default=None, metadata={'category': 'appearance'})

    def build(self, ctx: BuildContext):
        info(f'creating switch control {self.name}')

        if len(self.children) <= 0:
            label = self.label
        elif len(self.children) == 1:
            label = self.children[0].build(ctx)
        else:
            label = ft.Row(controls=self.build_children(ctx))

        return ft.Switch(value=self.value, label=label, **self.base_widget_kwargs())
