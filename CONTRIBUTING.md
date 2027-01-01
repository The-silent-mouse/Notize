# Contributing

Thanks for your interest in contributing to Notize.

## Getting started

1. Fork the repository and create a branch for your change.
2. Make your changes using Python 3.10 or newer.
3. Add or update focused tests for behavior changes.
4. Run the test suite before opening a pull request:

   ```bash
   python -m unittest discover -s tests -v
   ```

5. Open a pull request with a clear summary of the change and its motivation.

## Project guidelines

- Prefer the Python standard library; avoid adding dependencies unless needed.
- Keep command-line behavior and documentation in sync.
- Keep changes focused and include tests for bug fixes or new behavior.
