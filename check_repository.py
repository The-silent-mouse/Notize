"""Check that a repository contains the files required by this project."""

from argparse import ArgumentParser
from collections.abc import Sequence
from pathlib import Path

REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    ".gitignore",
    "CONTRIBUTING.md",
)


def check_repository(folder: str | Path = ".") -> bool:
    """Print the status of each required file and return whether all are present."""
    repository = Path(folder)
    all_present = True

    for filename in REQUIRED_FILES:
        file = repository / filename
        if file.is_file():
            print(f"[OK] {filename}")
        else:
            print(f"[MISSING] {filename}")
            all_present = False

    if all_present:
        print("[OK] All required files are present.")
    else:
        print("[ERROR] One or more required files are missing.")

    return all_present


def main(argv: Sequence[str] | None = None) -> int:
    """Parse command-line arguments and return the process exit status."""
    parser = ArgumentParser(
        description="Check that a repository contains its required project files."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=".",
        type=Path,
        help="repository directory to check (default: current directory)",
    )
    args = parser.parse_args(argv)

    if not args.folder.is_dir():
        parser.error(f"not a directory: {args.folder}")

    return 0 if check_repository(args.folder) else 1


if __name__ == "__main__":
    raise SystemExit(main())
