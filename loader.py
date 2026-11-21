from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from typing import Optional


def load_py_module(path: Path):
    # Thank you so much https://stackoverflow.com/questions/65123857/import-a-module-from-a-pathlib-source-file-path
    # I have been looking for a way to load a module from a Path object for so long
    spec = spec_from_file_location(path.name, path)
    assert spec is not None
    assert spec.loader is not None
    
    module = module_from_spec(spec)
    spec.loader.exec_module(module)

    return module

def autoload_dir(path: Path, exclude_files: Optional[set[Path]] = None):
    if exclude_files is None:
        exclude_files = set()
    
    for file in path.rglob('*.py'):
        if path in exclude_files:
            continue
        
        load_py_module(file)
