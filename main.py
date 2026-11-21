from logging import INFO, basicConfig
from pathlib import Path

from cli import FTBArgumentParser
from loader import autoload_dir


def main():
    basicConfig(level=INFO)

    APP_DIR = Path(__file__).parent
    autoload_dir(APP_DIR / 'widgets')
    autoload_dir(APP_DIR / 'widget_type_factory')

    arg_parser = FTBArgumentParser()
    arg_parser.parse()

if __name__ == '__main__':
    main()
