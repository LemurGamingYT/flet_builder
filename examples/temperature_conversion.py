import flet as ft

from runtime import App


class Temperature_ConversionApp(App):
    def __init__(self, page: ft.Page) -> None:
        super().__init__(page)

        self.entry: ft.TextField = self.find('entry')

    def celsius(self):
        num = float(self.entry.value)
        self.entry.value = f'{round((num - 32) * 5/9)}°C'

    def fahrenheit(self):
        num = float(self.entry.value)
        self.entry.value = f'{round(num * (9/5) + 32)}°F'

def main(page: ft.Page):
    Temperature_ConversionApp(page)

if __name__ == '__main__':
    ft.run(main)
