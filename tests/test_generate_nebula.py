import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tools.generate_nebula import generate_texture


class GenerateNebulaTests(unittest.TestCase):
    def test_generates_rgb_png_at_requested_size(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "nested" / "nebula.png"

            generate_texture(output, size=64)

            with Image.open(output) as image:
                self.assertEqual(image.size, (64, 64))
                self.assertEqual(image.mode, "RGB")
                self.assertEqual(image.format, "PNG")

    def test_output_is_deterministic(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            first = Path(temporary_directory) / "first.png"
            second = Path(temporary_directory) / "second.png"

            generate_texture(first, size=64)
            generate_texture(second, size=64)

            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_rejects_unsupported_size(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            with self.assertRaises(ValueError):
                generate_texture(Path(temporary_directory) / "invalid.png", size=8)


if __name__ == "__main__":
    unittest.main()
