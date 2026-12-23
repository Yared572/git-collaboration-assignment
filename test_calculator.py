import unittest
from calculator import add


class TestAddition(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(add(5, 5), 10)

    def test_zero(self):
        self.assertEqual(add(5, 0), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-5, -5), -10)


if __name__ == "__main__":
    unittest.main()
