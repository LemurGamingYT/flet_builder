from abc import ABC, abstractmethod
from dataclasses import MISSING, dataclass, field, fields
from logging import info
from typing import Any, Optional

import flet as ft

from widget_type_factory.size import Size


WIDGET_MAP = {}
WIDGET_CATEGORY_METADATA = {'category': 'widget'}
LAYOUT_CATEGORY_METADATA = {'category': 'layout'}

EventHandlerType = ft.EventHandler | str | None

def register_widget(icon: ft.IconData, description: str | None = None, widget_name: str | None = None):
    def decorator(cls):
        data = WidgetData(cls, icon, description or cls.__doc__, widget_name)
        setattr(cls, 'data', data)

        info(f'added widget {cls.__name__} to WIDGET_MAP')
        WIDGET_MAP[cls.__name__] = data
        return cls

    return decorator

@dataclass
class BuildContext:
    base_cls: Any = None

    def __post_init__(self):
        self._name_map = {}

    def add_name(self, name: str, control: ft.Control):
        self._name_map[name] = control

    def get_event_handler(self, handler: EventHandlerType):
        if isinstance(handler, str):
            return getattr(self.base_cls, handler, None)

        return handler

@dataclass
class WidgetData:
    widget_type: type['Widget']
    icon: ft.IconData
    description: str = ''
    widget_name: str | None = None
    can_add: bool = True

    @property
    def display_name(self):
        return self.widget_name or self.widget_type.__name__

@dataclass
class Widget(ABC):
    """The base class for all widgets"""
    
    name: str = field(metadata={**WIDGET_CATEGORY_METADATA})
    parent: Optional['Widget'] = field(default=None, metadata={'skip': True})
    children: list['Widget'] = field(default_factory=list, metadata={'skip': True})

    size: Size = field(default_factory=Size, metadata={**LAYOUT_CATEGORY_METADATA})
    expand: bool | None = field(default=None, metadata={**LAYOUT_CATEGORY_METADATA})
    visible: bool = field(default=True, metadata={'category': 'behaviour'})

    @property
    def key(self):
        """This widget's key into the WIDGET_MAP"""
        
        return self.__class__.__name__

    @abstractmethod
    def build(self, ctx: BuildContext) -> ft.Control:
        raise NotImplementedError

    def base_widget_kwargs(self) -> dict[str, Any]:
        return {
            'width': self.size.width,
            'height': self.size.height,
            'expand': self.expand,
            'visible': self.visible
        }

    def build_children(self, ctx: BuildContext):
        children = []
        for child in self.children:
            control = child.build(ctx)
            ctx.add_name(child.name, control)

            children.append(control)
        
        return children

    def walk(self):
        yield self
        for child in self.children:
            yield from child.walk()

    def find(self, name: str):
        for widget in self.walk():
            if widget.name == name:
                return widget

    def index_child(self, name: str):
        for i, child in enumerate(self.children):
            if child.name == name:
                return i

        raise ValueError(f'{name} not in list')

    def has_changed(self):
        for f in fields(self):
            if f.default is not MISSING and f.default != getattr(self, f.name):
                return True

            if f.default_factory is not MISSING:
                default = f.default_factory()
                if default != getattr(self, f.name):
                    return True

        return False

@dataclass
class LayoutWidget(Widget, ABC):
    """The base class for all layout widgets (e.g. column and row)"""
    
    vertical_alignment: ft.MainAxisAlignment = field(default=ft.MainAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    horizontal_alignment: ft.CrossAxisAlignment = field(default=ft.CrossAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})
    
    tight: bool = field(default=False, metadata={**LAYOUT_CATEGORY_METADATA})
    wrap: bool = field(default=False, metadata={**LAYOUT_CATEGORY_METADATA})
    
    spacing: int = field(default=10, metadata={**LAYOUT_CATEGORY_METADATA})
    
    run_spacing: int = field(default=10, metadata={**LAYOUT_CATEGORY_METADATA})
    run_alignment: ft.MainAxisAlignment = field(default=ft.MainAxisAlignment.START, metadata={**LAYOUT_CATEGORY_METADATA})

    def alignment_keys(self) -> tuple[str, str]:
        return 'alignment', 'horizontal_alignment'

    def base_widget_kwargs(self) -> dict[str, Any]:
        vertical_alignment_key, horizontal_alignment_key = self.alignment_keys()
        return {
            vertical_alignment_key: self.vertical_alignment,
            horizontal_alignment_key: self.horizontal_alignment,
            'tight': self.tight,
            'wrap': self.wrap,
            'spacing': self.spacing,
            'run_spacing': self.run_spacing,
            'run_alignment': self.run_alignment,
            **super().base_widget_kwargs()
        }
