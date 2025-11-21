from pathlib import Path

def normalize_path(path_str):
    if not path_str or path_str == ".":
        return Path.cwd()
    path = Path(path_str)
    if path_str.startswith("~"):
        path = path.expanduser()
    return path.resolve()

def check_path_exists(path_str):
    return Path(path_str).exists()

def is_directory(path_str):
    return Path(path_str).is_dir()