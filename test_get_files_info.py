# calculator/tests.py

import unittest
from functions import get_files_info

ERROR_PREFIX = "Error:"


class TestCalculator(unittest.TestCase):

    def test_files_calculator(self):
        out = get_files_info.get_files_info("calculator", ".")
        self.assertNotIn(ERROR_PREFIX, out)
        print(out)

    def test_files_calculator_pkg(self):
        out = get_files_info.get_files_info("calculator", "pkg")
        self.assertNotIn(
            ERROR_PREFIX, out)
        print(out)

    def test_non_existing_path(self):
        out = get_files_info.get_files_info(
            "calculator", "/bin")
        self.assertIn(ERROR_PREFIX, out)
        print(out)

    def test_going_out_allowed_dir(self):
        out = get_files_info.get_files_info(
            "calculator", "../")
        self.assertIn(ERROR_PREFIX, out)
        print(out)


if __name__ == "__main__":
    unittest.main()
