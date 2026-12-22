import shutil
from pathlib import Path


def create_workspace(run_dir, template="workspace_template"):

    source = Path(template).resolve()
    destination = (Path(run_dir) / "workspace").resolve()

    if destination.exists():
        raise FileExistsError(f"Workspace already exists: {destination}")

    shutil.copytree(source, destination)

    return destination


def list_files(workspace):

    root = Path(workspace).resolve()

    return [
        str(path.relative_to(root))
        for path in root.rglob("*")
        if path.is_file()
    ]


def read_file(workspace, relative_path):

    root = Path(workspace).resolve()
    path = (root / relative_path).resolve()

    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("Invalid file path")

    return path.read_text(encoding="utf-8")


def write_file(workspace, relative_path, content):

    root = Path(workspace).resolve()
    path = (root / relative_path).resolve()

    if not path.is_relative_to(root):
        raise ValueError("Invalid file path")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
