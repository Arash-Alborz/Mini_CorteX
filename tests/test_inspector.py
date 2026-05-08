"""
>>> Unit tests for inspect_image().

Checks: function returns the expected JSON structure and correct data types / 
The status field has valid values / 
Proper error handling for missing files
"""

import unittest
import os

from src.inspector import inspect_image


class TestInspector(unittest.TestCase):

    def setUp(self):
        # dummy image
        self.test_image_path = "test_image.jpg"
        with open(self.test_image_path, "wb") as f:
            f.write(b"\x00\x00\x00")

    def tearDown(self):
        if os.path.exists(self.test_image_path):
            os.remove(self.test_image_path)

    def test_output_structure(self):
        result = inspect_image(self.test_image_path)

        # checking keys
        self.assertIn("filename", result)
        self.assertIn("status", result)
        self.assertIn("confidence", result)
        self.assertIn("defect_type", result)
        self.assertIn("processing_time_ms", result)

        # checking types
        self.assertIsInstance(result["filename"], str)
        self.assertIn(result["status"], ["defect_detected", "no_defect"])
        self.assertIsInstance(result["confidence"], float)
        self.assertIsInstance(result["defect_type"], str)
        self.assertIsInstance(result["processing_time_ms"], float)

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            inspect_image("non_existent.jpg")


if __name__ == "__main__":
    unittest.main()