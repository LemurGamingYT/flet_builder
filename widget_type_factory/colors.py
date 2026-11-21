import flet as ft

from widget_type_factory import FieldConstructionObject, property_field_text, register_type


@ft.value
class Color:
    color: ft.Colors | None = None
    opacity: int | None = None

    def get_value(self):
        color_value = self.color
        if self.opacity is not None and color_value is not None:
            color_value = ft.Colors.with_opacity(self.opacity / 100, color_value)

        return color_value

@register_type(ft.Colors)
def color_input(obj: FieldConstructionObject[ft.Colors]):
    def pick_color(col: ft.ColorValue | None = None):
        if col is None:
            col = getattr(obj.widget, f'{obj.field.name}_base', None)
            base_col = col
        else:
            base_col = col

        opacity = max(0, min(100, int(opacity_field.value or '0')))
        col = ft.Colors.with_opacity(opacity / 100, col) if col is not None else col

        obj.builder.set_value(obj.widget, obj.field, col)
        setattr(obj.widget, f'{obj.field.name}_base', base_col)
        
        color_showcase.bgcolor = col
        if isinstance(base_col, (ft.Colors, ft.CupertinoColors)):
            color_text.value = base_col.name.lower()
        else:
            color_text.value = str(base_col)
        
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
        width=30, height=30, bgcolor=obj.value, border_radius=5, border=ft.Border.all(width=1, color=ft.Colors.OUTLINE)
    )

    color_text = ft.Text(
        obj.value.name if isinstance(obj.value, ft.Colors) else str(obj.value) if obj.value is not None else 'Default', size=13,
        color=ft.Colors.GREY_500 if obj.value is None else None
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
