# calculator/tests.py
from config import TOOL_GET_FILE_CONTENT_MAX_CHARS
import unittest
from functions import get_file_content

ERROR_PREFIX = "Error:"


class TestCalculator(unittest.TestCase):

    def test_lorem_gets_max_allowed_chars(self):
        self.assertIn("[...File", get_file_content.get_file_content(
            "calculator", "lorem.txt")[-100:])

    def test_file_exists(self):
        out = get_file_content.get_file_content("calculator", "main.py")
        self.assertLessEqual(len(out), TOOL_GET_FILE_CONTENT_MAX_CHARS)
        print(out)

    def test_file_nested_exists(self):
        out = get_file_content.get_file_content(
            "calculator", "pkg/calculator.py")
        self.assertLessEqual(len(out), TOOL_GET_FILE_CONTENT_MAX_CHARS)
        print(out)

    def test_folder_not_exists(self):
        out = get_file_content.get_file_content("calculator", "/bin/cat")
        self.assertIn(ERROR_PREFIX, out)
        print(out)

    def test_file_not_exists(self):
        out = get_file_content.get_file_content(
            "calculator", "pkg/does_not_exist.py")
        self.assertIn(ERROR_PREFIX, out)
        print(out)


if __name__ == "__main__":
    unittest.main()
