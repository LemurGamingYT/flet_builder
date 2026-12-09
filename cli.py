# TODO: commands
# flet_builder run [project file]
# flet_builder view [project file]
# Maybe shorten the name down to 'ftb'

from dataclasses import dataclass
from logging import info
from pathlib import Path
from typing import Iterable, Optional

from simple_parsing import ArgumentParser, field
import flet as ft

from app import Builder
from loader import load_py_module


async def main(page: ft.Page):
    info(f'{"-" * 20} run {"-" * 20}')
    
    if page.web:
        await ft.BrowserContextMenu().disable()
    
    Builder(page)

@dataclass
class RunCommand:
    file: Path = field(positional=True, help='The project you want to run')

    def execute(self, _):
        raise NotImplementedError

@dataclass
class ViewCommand:
    file: Path = field(positional=True, help='The project you want to view in the designer')

    def execute(self, _):
        raise NotImplementedError

@dataclass
class ExampleCommand:
    name: str = field(positional=True, help='The file example you want to run')

    def execute(self, parser: ArgumentParser):
        path = Path.cwd() / 'examples' / f'{self.name}.py'
        if not path.exists():
            parser.error('example file does not exist')

        module = load_py_module(path)
        assert hasattr(module, 'main')

        ft.run(module.main)

class FTBArgumentParser(ArgumentParser):
    def __init__(self):
        super().__init__()

        self._commands = {}
        
        self.subparsers = self.add_subparsers(dest='action', required=False, parser_class=ArgumentParser)

        self.add_command('example', 'Run an example', ExampleCommand)

    def add_command(self, name: str, help: str, cls: type):
        parser = self.subparsers.add_parser(name, help=help)
        parser.add_arguments(cls, dest='command')

        self._commands[name] = parser

    def parse(self, args: Optional[Iterable[str]] = None):
        parsed = self.parse_args(args=args)
        if parsed.action is None:
            ft.run(main)
            return

        parser = self._commands[parsed.action]
        return parsed.command.execute(parser)
