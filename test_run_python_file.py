
import unittest
from functions import run_python_file

from config import ERROR_PREFIX


class TestRunPythonFile(unittest.TestCase):

    def test_non_existing_file(self):
        out = run_python_file.run_python_file(
            "calculator", "main.py"
        )
        self.assertNotIn(ERROR_PREFIX, out)
        print(out)

    def test_perform_calculation(self):
        out = run_python_file.run_python_file(
            "calculator", "main.py", ["3 + 5"])
        self.assertNotIn(ERROR_PREFIX, out)
        print(out)

    def test_run_tests(self):
        out = run_python_file.run_python_file("calculator", "tests.py")
        self.assertNotIn(ERROR_PREFIX, out)
        print(out)

    def test_not_granted_dir(self):
        out = run_python_file.run_python_file("calculator", "../main.py")
        self.assertIn(ERROR_PREFIX, out)
        print(out)

    def test_non_existing_file(self):
        out = run_python_file.run_python_file("calculator", "nonexistent.py")
        self.assertIn(ERROR_PREFIX, out)
        print(out)

    def test_not_a_python_file(self):
        out = run_python_file.run_python_file("calculator", "lorem.txt")
        self.assertIn(ERROR_PREFIX, out)
        print(out)


if __name__ == "__main__":
    unittest.main()
