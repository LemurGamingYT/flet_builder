import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type, text_field


@ft.value
class Padding:
    left: int | None = None
    right: int | None = None
    top: int | None = None
    bottom: int | None = None

    @property
    def none_measurements(self):
        return self.left is None and self.right is None and self.top is None and self.bottom is None

    @property
    def is_symmetric(self):
        if self.none_measurements:
            return False

        return self.left == self.right

    @property
    def is_all(self):
        if self.none_measurements:
            return False

        return self.left == self.right and self.left == self.top and self.left == self.bottom

    def get_value(self):
        if self.none_measurements:
            return None

        assert self.top is not None
        assert self.left is not None
        assert self.right is not None
        assert self.bottom is not None
        if self.is_symmetric:
            return ft.Padding.symmetric(vertical=self.top, horizontal=self.left)
        elif self.is_all:
            return ft.Padding.all(self.left)
        else:
            return ft.Padding.only(left=self.left, top=self.top, right=self.right, bottom=self.bottom)

@register_type(Padding)
def padding_value(obj: FieldConstructionObject[Padding]):
    def show_all_content():
        container.content = all_padding_content
        link_all.visible = False
        symmetric_link.visible = True
        only_link.visible = True

        if row.parent is not None:
            row.update()

    def show_symmetric_content():
        container.content = symmetric_padding_content
        link_all.visible = True
        symmetric_link.visible = False
        only_link.visible = True

        if row.parent is not None:
            row.update()

    def show_only_content():
        container.content = only_padding_content
        link_all.visible = True
        symmetric_link.visible = True
        only_link.visible = False

        if row.parent is not None:
            row.update()

    def change_value(**changes: int):
        current_value: Padding = getattr(obj.widget, obj.field.name)
        for k, v in changes.items():
            setattr(current_value, k, (getattr(current_value, k) or 0) + v)

        setattr(obj.widget, obj.field.name, current_value)
    
    all_padding_content = ft.Row(
        controls=[
            property_field_text('all'),
            text_field(
                obj.value.left, width=100, keyboard_type=ft.KeyboardType.NUMBER,
                on_change=lambda e: change_value(left=int(e.control.value or '0'))
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    symmetric_padding_content = ft.Column(
        controls=[
            ft.Row(
                controls=[
                    property_field_text('horizontal'),
                    text_field(obj.value.left, width=100)
                ],
                alignment=ft.MainAxisAlignment.CENTER
            ),
            ft.Row(
                controls=[
                    property_field_text('vertical'),
                    text_field(obj.value.top, width=100)
                ]
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )

    only_padding_content = ft.Column(
        controls=[
            ft.Row(
                controls=[
                    property_field_text('left'),
                    text_field(obj.value.left, width=100)
                ],
                alignment=ft.MainAxisAlignment.CENTER
            ),
            ft.Row(
                controls=[
                    property_field_text('top'),
                    text_field(obj.value.top, width=100)
                ]
            ),
            ft.Row(
                controls=[
                    property_field_text('right'),
                    text_field(obj.value.right, width=100)
                ]
            ),
            ft.Row(
                controls=[
                    property_field_text('bottom'),
                    text_field(obj.value.top, width=100)
                ]
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )

    link_all = ft.IconButton(ft.Icons.ADD_LINK, tooltip='Link All', on_click=show_all_content)
    symmetric_link = ft.IconButton(ft.Icons.ADD_LINK, tooltip='Link Symmetrically', on_click=show_symmetric_content)
    only_link = ft.IconButton(ft.Icons.ADD_LINK, tooltip='Link Only', on_click=show_only_content)
    container = ft.Container(content=all_padding_content)
    row = ft.Row(
        controls=[
            property_field_text(obj.field.name),
            container,
            ft.Column(
                controls=[
                    link_all,
                    symmetric_link,
                    only_link
                ],
                alignment=ft.MainAxisAlignment.CENTER
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )

    if obj.value.is_all:
        show_all_content()
    elif obj.value.is_symmetric:
        show_symmetric_content()
    else:
        show_only_content()
    
    return row
