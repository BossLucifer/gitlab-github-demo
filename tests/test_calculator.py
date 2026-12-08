import unittest
from calculator import add, subtract, divide


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(8, 2), 10)

    def test_subtract(self):
        self.assertEqual(subtract(8, 2), 6)

    def test_divide(self):
        self.assertEqual(divide(8, 2), 4)

    def test_zero(self):
        with self.assertRaises(ValueError):
            divide(8, 0)
