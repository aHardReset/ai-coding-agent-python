import unittest
from functions import write_files

from config import ERROR_PREFIX


class TestCalculator(unittest.TestCase):

    def test_non_existing_file(self):
        out = write_files.write_file(
            "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        self.assertNotIn(ERROR_PREFIX, out)
        print(out)

    def test_existing_file(self):
        out = write_files.write_file(
            "calculator", "not_lorem.txt", "wait, this isn't lorem ipsum")
        self.assertNotIn(ERROR_PREFIX, out)
        print(out)

    def test_is_dir(self):
        out = write_files.write_file("./", "functions", "Overwrite")
        self.assertIn(ERROR_PREFIX, out)
        print(out)

    def test_out_of_wd(self):
        out = write_files.write_file(
            "calculator", "/tmp/temp.txt", "this should not be allowed")
        self.assertIn(ERROR_PREFIX, out)
        print(out)


if __name__ == "__main__":
    unittest.main()
