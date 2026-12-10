import json
import tempfile
import unittest
from pathlib import Path
from main import total, save_order


class OrderTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(total(350, 3), 1050)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            total(350, 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            total(-350, 3)

    def test_save(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "result.json"
            save_order(350, 3, path)
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")),
                             {"price": 350, "quantity": 3, "total": 1050})


if __name__ == "__main__":
    unittest.main()
