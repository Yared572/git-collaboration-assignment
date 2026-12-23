import unittest
from calculator import add, subtract


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(5, 5), 10)

    def test_subtraction(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_subtraction_negative_result(self):
        self.assertEqual(subtract(5, 10), -5)


if __name__ == "__main__":
    unittest.main()
