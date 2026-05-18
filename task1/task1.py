import argparse
import shutil
from pathlib import Path


def copy_files(source_dir: Path, dest_dir: Path) -> None:
    try:
        items = list(source_dir.iterdir())
    except PermissionError:
        print(f"Access denied: {source_dir}")
        return
    except OSError as e:
        print(f"Error reading directory {source_dir}: {e}")
        return

    for item in items:
        if item.is_dir():
            copy_files(item, dest_dir)
        elif item.is_file():
            extension = item.suffix.lstrip(".").lower() or "no_extension"
            target_dir = dest_dir / extension
            try:
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target_dir / item.name)
            except PermissionError:
                print(f"Access denied when copying: {item}")
            except OSError as e:
                print(f"Error copying {item}: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Recursively copy and sort files by extension."
    )
    parser.add_argument("source", help="Source directory path")
    parser.add_argument("destination", nargs="?", default="dist", help="Destination directory path (default: dist)",)
    args = parser.parse_args()

    source_dir = Path(args.source)
    dest_dir = Path(args.destination)

    if not source_dir.exists():
        print(f"Source directory does not exist: {source_dir}")
        return
    if not source_dir.is_dir():
        print(f"Source path is not a directory: {source_dir}")
        return

    dest_dir.mkdir(parents=True, exist_ok=True)
    copy_files(source_dir, dest_dir)
    print(f"Done. Files copied to: {dest_dir}")


if __name__ == "__main__":
    main()
