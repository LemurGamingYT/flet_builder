import flet as ft


@ft.control
class CollapsableContainer(ft.Container):
    title: ft.StrOrControl | None = None
    collapsed_by_default: bool = False

    @property
    def collapsed(self):
        return self._collapsed

    @collapsed.setter
    def collapsed(self, value: bool):
        self._collapsed = value
        if self._collapsed:
            self.collapse()
        else:
            self.uncollapse()

    def collapse(self):
        self._collapse_btn.icon = ft.Icons.ARROW_DROP_UP
        if self._collapse_content is not None:
            self._collapse_content.visible = False
        
        self.update()

    def uncollapse(self):
        self._collapse_btn.icon = ft.Icons.ARROW_DROP_DOWN
        if self._collapse_content is not None:
            self._collapse_content.visible = True

        self.update()

    def toggle_collapse(self):
        self.collapsed = not self.collapsed

    def init(self):
        top_row_controls = []
        top_row_alignment = ft.MainAxisAlignment.END
        if self.title is not None:
            if isinstance(self.title, str):
                top_row_controls.append(ft.Text(self.title))
            else:
                top_row_controls.append(self.title)

            top_row_alignment = ft.MainAxisAlignment.SPACE_BETWEEN

        self._collapse_btn = ft.IconButton(ft.Icons.ARROW_DROP_DOWN, on_click=self.toggle_collapse)
        top_row_controls.append(self._collapse_btn)

        column_controls: list[ft.Control] = [ft.Row(controls=top_row_controls, alignment=top_row_alignment)]
        self._collapse_content = self.content
        if self._collapse_content is not None:
            column_controls.append(self._collapse_content)
        
        self._collapsed = self.collapsed_by_default
        self.content = ft.Column(controls=column_controls)
