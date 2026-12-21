import sys
import os

# Add the src/main/python directory to the path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../src/main/python')))

import unittest
from calculator import add, subtract, multiply, divide, modulus, power, square_root


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(1, 2), 3)

    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_modulus(self):
        self.assertEqual(modulus(10, 3), 1)
        self.assertEqual(modulus(9, 3), 0)
        with self.assertRaises(ValueError):
            modulus(5, 0)

    def test_power(self):
        self.assertEqual(power(2, 5), 32)
        self.assertEqual(power(7, 0), 1)
        self.assertEqual(power(4, 0.5), 2)

    def test_square_root(self):
        self.assertEqual(square_root(25), 5)
        self.assertEqual(square_root(0), 0)
        with self.assertRaises(ValueError):
            square_root(-4)


if __name__ == '__main__':
    unittest.main()
