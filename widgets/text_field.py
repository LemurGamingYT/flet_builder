from dataclasses import dataclass, field
from logging import info

import flet as ft

from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.INPUT)
class TextField(Widget):
    """Basic user input for text and more."""
    
    value: str = field(default='', metadata={'category': 'content'})
    multiline: bool = field(default=False, metadata={'category': 'appearance'})
    read_only: bool = field(default=False, metadata={'category': 'content'})
    keyboard_type: ft.KeyboardType = field(default=ft.KeyboardType.TEXT, metadata={'category': 'appearance'})
    label: str | None = field(default=None, metadata={'category': 'appearance'})
    hint_text: str | None = field(default=None, metadata={'category': 'appearance'})

    on_submit: str | None = field(default=None, metadata={'category': 'event'})

    def build(self, ctx: BuildContext):
        info(f'building text field control {self.name}')

        return ft.TextField(
            value=self.value, keyboard_type=self.keyboard_type, multiline=self.multiline, read_only=self.read_only,
            label=self.label, hint_text=self.hint_text,
            on_submit=ctx.get_event_handler(self.on_submit) if self.on_submit is not None else None,
            **self.base_widget_kwargs()
        )
