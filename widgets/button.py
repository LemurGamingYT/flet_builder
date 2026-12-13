from dataclasses import dataclass, field
from logging import info

import flet as ft

from widget_type_factory.button_style import ButtonStyle
from widgets import BuildContext, Widget, register_widget


@dataclass
@register_widget(ft.Icons.SMART_BUTTON)
class Button(Widget):
    """Basic clickable text widget."""
    
    text: str = field(default='Button', metadata={'category': 'content'})
    
    icon: ft.IconData | None = field(default=None, metadata={'category': 'content'})
    icon_size: int | None = field(default=None, metadata={'category': 'appearance'})

    on_click: str | None = field(default=None, metadata={'category': 'events'})

    disabled: bool = field(default=False, metadata={'category': 'behaviour'})

    default_style: ButtonStyle = field(default_factory=ButtonStyle, metadata={'category': 'styles'})
    hover_style: ButtonStyle = field(default_factory=ButtonStyle, metadata={'category': 'styles'})
    disabled_style: ButtonStyle = field(default_factory=ButtonStyle, metadata={'category': 'styles'})

    @property
    def btn_style(self):
        color_dict = {}
        if not self.default_style.text_color.is_default:
            color_dict[ft.ControlState.DEFAULT] = self.default_style.text_color.get_value()

        if not self.hover_style.text_color.is_default:
            color_dict[ft.ControlState.HOVERED] = self.hover_style.text_color.get_value()

        if not self.disabled_style.text_color.is_default:
            color_dict[ft.ControlState.DISABLED] = self.disabled_style.text_color.get_value()

        if len(color_dict) == 0:
            color_dict = None

        bgcolor_dict = {}
        if not self.default_style.bgcolor.is_default:
            bgcolor_dict[ft.ControlState.DEFAULT] = self.default_style.bgcolor.get_value()

        if not self.hover_style.bgcolor.is_default:
            bgcolor_dict[ft.ControlState.HOVERED] = self.hover_style.bgcolor.get_value()

        if not self.disabled_style.bgcolor.is_default:
            bgcolor_dict[ft.ControlState.DISABLED] = self.disabled_style.bgcolor.get_value()

        if len(bgcolor_dict) == 0:
            bgcolor_dict = None
        
        return ft.ButtonStyle(color=color_dict, bgcolor=bgcolor_dict)

    def build(self, ctx: BuildContext):
        info(f'creating button control {self.name}')

        return ft.Button(
            content=self.text,
            icon=self.icon, style=self.btn_style, disabled=self.disabled,
            on_click=ctx.get_event_handler(self.on_click) if self.on_click is not None else None,
            **self.base_widget_kwargs()
        )
