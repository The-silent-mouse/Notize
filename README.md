# Notize

A small Python command-line tool that checks whether a repository contains its required project files.

## Requirements

- Python 3.10 or newer

## Usage

Run the checker from the repository root:

```bash
python check_repository.py
```

Or pass the path to another repository:

```bash
python check_repository.py /path/to/repository
```

The checker reports each required file. It exits with status `0` when every file is present, `1` when one or more are missing, and `2` when the provided path is not a directory.

The required files are `README.md`, `LICENSE`, `.gitignore`, and `CONTRIBUTING.md`.

## Tests

Run the test suite with the Python standard library:

```bash
python -m unittest discover -s tests -v
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
