import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(Calculator.add(3, 2), 5)
        self.assertEqual(Calculator.add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(Calculator.subtract(10, 3), 7)
        self.assertEqual(Calculator.subtract(3, 10), -7)

    def test_multiply(self):
        self.assertEqual(Calculator.multiply(4, 5), 20)
        self.assertEqual(Calculator.multiply(7, 0), 0)

    def test_divide(self):
        self.assertEqual(Calculator.divide(10, 2), 5)
        self.assertAlmostEqual(Calculator.divide(1, 3), 0.3333333333, places=5)


if __name__ == "__main__":
    unittest.main()