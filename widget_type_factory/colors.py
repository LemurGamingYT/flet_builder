import flet as ft

from serialise import serialisable_type
from widget_type_factory import FieldConstructionObject, property_field_text, register_type


@serialisable_type('Color')
@ft.value
class Color:
    color: str | None = None
    opacity: int | None = None

    @property
    def flet_colors(self):
        if self.color is None:
            return None
        
        return ft.Colors(self.color)

    def get_value(self, default: ft.Colors | None = None):
        color_value = self.flet_colors or default
        if self.opacity is not None and color_value is not None:
            color_value = ft.Colors.with_opacity(max(0, min(100, self.opacity)) / 100, color_value)

        return color_value

@register_type(Color)
def color_input(obj: FieldConstructionObject[Color]):
    assert obj.value is not None
    def get_opacity():
        return int(opacity_field.value or '0')
    
    def pick_color(col: ft.Colors | None = None):
        if col is None:
            current_color_value = obj.value
            assert current_color_value is not None
            col = current_color_value.flet_colors
        
        col_value = Color(col, get_opacity())

        obj.value = col_value

        color_showcase.bgcolor = col_value.get_value()
        color_text.value = col.name if col is not None else ''
        color_text.color = ft.Colors.GREY_500 if col is None else None
        container.update()
        
        obj.page.pop_dialog()
    
    def create_popup():
        dialog = ft.AlertDialog(
            title='Pick Color',
            content=ft.GridView(
                expand=True,
                runs_count=5,
                max_extent=75,
                child_aspect_ratio=1,
                spacing=5,
                run_spacing=5,
                controls=[
                    ft.Container(
                        content=ft.Text(col.name.lower()),
                        ink=True, on_click=lambda _, c=col: pick_color(c)
                    )
                    for col in list(ft.Colors)
                ],
                width=400
            ),
            scrollable=True
        )
        
        obj.page.show_dialog(dialog)

    color_showcase = ft.Container(
        aspect_ratio=1.0,
        width=30, height=30, bgcolor=obj.value.get_value(), border_radius=5, border=ft.Border.all(width=1, color=ft.Colors.OUTLINE)
    )

    color_text = ft.Text(
        obj.value.flet_colors.name if obj.value.flet_colors is not None else 'Default', size=13,
        color=ft.Colors.GREY_500 if obj.value.color is None else None
    )

    opacity_field = ft.TextField(
        value='100',
        tooltip='Opacity',
        keyboard_type=ft.KeyboardType.NUMBER,
        text_size=13,
        border={
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE_VARIANT)),
            ft.ControlState.HOVERED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE)),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(side=ft.BorderSide(color=ft.Colors.OUTLINE))
        }, # type: ignore
        filled=True,
        bgcolor=ft.Colors.SURFACE_CONTAINER,
        content_padding=4,
        width=50,
        on_change=lambda _: pick_color()
    )
    
    opacity_percent_text = ft.Text('%', size=13, color=ft.Colors.GREY_500)

    container = ft.Container(
        width=200,
        height=80,
        padding=4,
        content=ft.Column(
            controls=[
                ft.Container(
                    ink=True,
                    on_click=lambda _: create_popup(),
                    padding=0,
                    expand=True,
                    content=ft.Row(controls=[color_showcase, color_text], alignment=ft.MainAxisAlignment.CENTER, expand=True),
                ),
                ft.Divider(height=1, color=ft.Colors.OUTLINE_VARIANT),
                ft.Row(controls=[opacity_field, opacity_percent_text], alignment=ft.MainAxisAlignment.CENTER, expand=True)
            ],
            spacing=4,
        ),
        border=ft.Border.all(width=1, color=ft.Colors.OUTLINE_VARIANT)
    )
    
    return ft.Row(
        controls=[
            property_field_text(obj.field.name),
            container
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
