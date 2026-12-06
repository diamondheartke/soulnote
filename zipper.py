from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import os

# The project directory is the directory containing this script.
PROJECT_ROOT = Path(__file__).resolve().parent

# Save the archive beside the project folder, not inside it.
OUTPUT_ZIP = PROJECT_ROOT.parent / f"{PROJECT_ROOT.name}_backup.zip"

# Paths are relative to PROJECT_ROOT.
EXCLUDED_DIRS = {
    Path(".git"),
    Path("soulnote/Lib"),
}


def should_exclude(relative_path: Path) -> bool:
    """Return True when a path is inside an excluded directory."""
    relative_path = Path(*relative_path.parts)

    for excluded in EXCLUDED_DIRS:
        # Exclude the directory itself and everything beneath it.
        if relative_path == excluded or excluded in relative_path.parents:
            return True

    return False


def create_archive() -> None:
    file_count = 0

    with ZipFile(OUTPUT_ZIP, "w", compression=ZIP_DEFLATED) as archive:
        for current_dir, dir_names, file_names in os.walk(PROJECT_ROOT):
            current_path = Path(current_dir)
            relative_dir = current_path.relative_to(PROJECT_ROOT)

            # Prune excluded directories before os.walk enters them.
            dir_names[:] = [
                name for name in dir_names
                if not should_exclude(relative_dir / name)
            ]

            for file_name in file_names:
                file_path = current_path / file_name
                relative_file = file_path.relative_to(PROJECT_ROOT)

                if should_exclude(relative_file):
                    continue

                # Avoid including the output archive if it is moved into
                # the project directory in the future.
                if file_path.resolve() == OUTPUT_ZIP.resolve():
                    continue

                archive.write(file_path, relative_file.as_posix())
                file_count += 1

    size_mb = OUTPUT_ZIP.stat().st_size / (1024 * 1024)
    print(f"\nArchive created successfully:")
    print(f"  {OUTPUT_ZIP}")
    print(f"Files included: {file_count}")
    print(f"Archive size:   {size_mb:.2f} MB")
    print("\nExcluded directories:")
    print("  .git/")
    print("  soulnote/Lib/")


if __name__ == "__main__":
    create_archive()
