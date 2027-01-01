import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from check_repository import REQUIRED_FILES, check_repository, main


class CheckRepositoryTests(unittest.TestCase):
    def test_returns_true_when_all_required_files_exist(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repository = Path(directory)
            for filename in REQUIRED_FILES:
                (repository / filename).touch()

            output = io.StringIO()
            with redirect_stdout(output):
                result = check_repository(repository)

        self.assertTrue(result)
        self.assertIn("[OK] All required files are present.", output.getvalue())
        self.assertNotIn("[MISSING]", output.getvalue())

    def test_returns_false_and_names_missing_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repository = Path(directory)
            (repository / "README.md").touch()

            output = io.StringIO()
            with redirect_stdout(output):
                result = check_repository(repository)

        self.assertFalse(result)
        self.assertIn("[MISSING] LICENSE", output.getvalue())
        self.assertIn("[ERROR] One or more required files are missing.", output.getvalue())

    def test_main_returns_nonzero_when_required_files_are_missing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = io.StringIO()
            with redirect_stdout(output):
                status = main([directory])

        self.assertEqual(status, 1)

    def test_main_rejects_a_path_that_is_not_a_directory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "not-a-directory"
            file_path.touch()

            with self.assertRaises(SystemExit) as error:
                main([str(file_path)])

        self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
