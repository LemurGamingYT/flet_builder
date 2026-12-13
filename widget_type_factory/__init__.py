from dataclasses import Field, dataclass
from types import NoneType
from typing import Any, Callable, Optional, get_args

import flet as ft


type_map = {}
conditions = {}

@dataclass(slots=True)
class FieldConstructionObject[T]:
    value_type: Any
    object: Any
    field: Field
    builder: Any

    @property
    def value(self) -> Optional[T]:
        return getattr(self.object, self.field.name)

    @value.setter
    def value(self, value: Optional[T]):
        self.builder.set_value(self.object, self.field, value)

    @property
    def can_be_none(self):
        type_args = get_args(self.field.type)
        return NoneType in type_args

    @property
    def page(self) -> ft.Page:
        return self.builder.page

def register_type(type: Any):
    def decorator(func: Callable[[FieldConstructionObject], ft.Control]):
        type_map[type] = func
        return func

    return decorator

def register_condition(condition: Callable[[Any], bool]):
    def decorator(func: Callable[[FieldConstructionObject], ft.Control]):
        conditions[condition] = func
        return func

    return decorator

def create_typed_widget_property(object: Any, f: Field, builder):
    value_type = f.type
    type_args = get_args(value_type)
    if NoneType in type_args:
        value_types = tuple(filter(lambda x: x is not NoneType, type_args))
        assert len(value_types) >= 1, 'no types in value type'
        if len(value_types) > 1:
            value_type = value_types[-1]
        else:
            value_type = value_types[0]

    if value_type in type_map:
        func = type_map[value_type]
    else:
        for cond in conditions:
            if cond(value_type):
                func = conditions[cond]
                break
        else:
            raise NotImplementedError(f'unknown type {value_type} on field {f.name}')
    
    obj = FieldConstructionObject(value_type, object, f, builder)
    return func(obj)

def property_field_text(field_name: str, **kwargs):
    return ft.Text(field_name, size=kwargs.pop('size', 13), color=ft.Colors.GREY_400, **kwargs)

def text_field(
    value: Any = None, hint_text = 'None', on_change: ft.ControlEventHandler[ft.TextField] | None = None,
    keyboard_type: ft.KeyboardType = ft.KeyboardType.TEXT, **kwargs
):
    return ft.TextField(
        value=str(value) if value is not None else '',
        hint_text=hint_text if value is None else None,
        keyboard_type=keyboard_type,
        border={
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE_VARIANT)),
            ft.ControlState.HOVERED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE)),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.PRIMARY))
        },
        filled=True,
        bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
        text_size=kwargs.pop('text_size', 13),
        content_padding=4,
        width=kwargs.pop('width', 200),
        height=kwargs.pop('height', 30),
        on_change=on_change,
        **kwargs
    )
