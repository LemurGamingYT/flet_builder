from dataclasses import MISSING, Field, fields, is_dataclass
from enum import Enum
from typing import TYPE_CHECKING, Any

import flet as ft
from dacite import Config, from_dict

if TYPE_CHECKING:
    from widgets import Widget


serialise_type_registry = {}

def serialisable_type(member_name_key: str):
    def decorator(cls):
        serialise_type_registry[member_name_key] = cls
        return cls

    return decorator

def get_class_name(cls):
    return cls.__class__.__name__

def handle_special_serialisation_cases(value, f: Field):
    if isinstance(value, Enum):
        return {
            'enum-type': get_class_name(value),
            'member-name': value.name
        }
    elif is_dataclass(value):
        cls_fields = {
            cls_field.name: field_value
            for cls_field in fields(value)
            if cls_field.init
            if cls_field.default is not MISSING and (field_value := getattr(value, cls_field.name))
            if cls_field.default_factory is not MISSING and cls_field.default_factory() == field_value
        }
        
        return {
            'member-type': get_class_name(value),
            **cls_fields
        }
    elif f.name == 'children':
        return [
            serialise_widget(child)
            for child in value
        ]

    return value

def serialise_widget(widget: 'Widget'):
    data: dict[str, Any] = {
        'widget-type': get_class_name(widget)
    }
    
    for f in fields(widget):
        if f.name == 'parent':
            continue

        # TODO: if default value, don't worry about it
        value: Any = getattr(widget, f.name)
        value = handle_special_serialisation_cases(value, f)
        data[f.name] = value

    return data

def deserialise_dict(value):
    if 'enum-type' in value:
        enum_name = value['enum-type']
        member_name = value['member-name']
        enum = getattr(ft, enum_name)
        return getattr(enum, member_name)
    elif 'member-type' in value:
        cls_type: Any = serialise_type_registry[value['member-type']]
        config = Config()
        return from_dict(cls_type, value, config)

    return value

def deserialise_widget(data) -> 'Widget':
    from widgets import WIDGET_MAP
    widget_type = data.pop('widget-type')
    widget_data = WIDGET_MAP[widget_type]
    cls = widget_data.widget_type
    kwargs = {}
    for attr, value in data.items():
        if attr == 'parent':
            continue

        if isinstance(value, dict):
            value = deserialise_dict(value)
        elif attr == 'children' and isinstance(value, list):
            value = [
                deserialise_widget(child)
                for child in value
            ]
        
        kwargs[attr] = value

    instance = cls(**kwargs)
    for child in instance.children:
        child.parent = instance

    return instance
