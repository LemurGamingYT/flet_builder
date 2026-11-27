from dataclasses import fields
from enum import Enum
from typing import Any

import flet as ft

from widget_type_factory.size import Size
from widgets import WIDGET_MAP, Widget


def enum_dict(d):
    enum_name = d['enum-type']
    member_name = d['member-name']
    enum = getattr(ft, enum_name)
    return getattr(enum, member_name)

def serialise_widget(widget: Widget):
    data: dict[str, Any] = {
        'widget-type': widget.__class__.__name__
    }
    
    for f in fields(widget):
        if f.name == 'parent':
            continue

        # TODO: if default value, don't worry about it
        value: Any = getattr(widget, f.name)
        if isinstance(value, Enum):
            value = {
                'enum-type': value.__class__.__name__,
                'member-name': value.name
            }
        elif isinstance(value, Size):
            value = {
                'member-type': 'Size',
                'width': value.width,
                'height': value.height
            }

        if f.name == 'children':
            value = [
                serialise_widget(child)
                for child in value
            ]

        data[f.name] = value

    return data

def deserialise_widget(data):
    widget_type = data.pop('widget-type')
    widget_data = WIDGET_MAP[widget_type]
    cls = widget_data.widget_type
    kwargs = {}
    for attr, value in data.items():
        if attr == 'parent':
            continue

        if isinstance(value, dict):
            if 'enum-type' in value:
                value = enum_dict(value)
            elif value.get('member-type') == 'Size':
                value = Size(value['width'], value['height'])

        if attr == 'children' and isinstance(value, list):
            value = [
                deserialise_widget(child)
                for child in value
            ]
        
        kwargs[attr] = value

    instance = cls(**kwargs)
    for child in instance.children:
        child.parent = instance

    return instance
