import os
import unittest
from src.main import *


class Main_Test(unittest.TestCase):
    def setUp(self):
        self.path = "test.md"

    def tearDown(self):
        if os.path.exists(self.path):
            os.remove(self.path)

    def write(self, content):
        with open(self.path, "w") as f:
            f.write(content)

    def test_normal_title(self):
        self.write("# Hello World\nSome text")
        self.assertEqual(extract_title(self.path), "Hello World")

    def test_extra_spaces(self):
        self.write("#   Spaced Out   \nbody")
        self.assertEqual(extract_title(self.path), "Spaced Out")

    def test_title_only(self):
        self.write("# Only Title")
        self.assertEqual(extract_title(self.path), "Only Title")

    def test_no_title(self):
        self.write("Just text")
        with self.assertRaises(ValueError):
            extract_title(self.path)

    def test_subheading_is_not_title(self):
        self.write("## Subheading\ntext")
        with self.assertRaises(ValueError):
            extract_title(self.path)


if __name__ == "__main__":
    unittest.main()