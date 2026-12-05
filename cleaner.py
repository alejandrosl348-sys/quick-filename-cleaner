import sys
from pathlib import Path


def clean_filename(name: str) -> str:
    cleaned = name.strip().lower().replace(" ", "_")
    return "".join(ch for ch in cleaned if ch.isalnum() or ch in ("_", "-", "."))


def preview_renames(folder: str) -> None:
    target = Path(folder)
    if not target.exists() or not target.is_dir():
        print(f"Carpeta no válida: {folder}")
        return

    for item in target.iterdir():
        if item.is_file():
            new_name = clean_filename(item.name)
            if new_name != item.name:
                print(f"{item.name} -> {new_name}")


if __name__ == "__main__":
    path_arg = sys.argv[1] if len(sys.argv) > 1 else "."
    preview_renames(path_arg)