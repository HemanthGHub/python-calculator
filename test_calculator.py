import unittest

from basic_ops import add, subtract, multiply, divide
from advanced_ops import power, square_root, percentage, modulus
from scientific_ops import sine, cosine, tangent, log10, natural_log, factorial


class TestBasic(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(subtract(10, 5), 5)
        self.assertEqual(multiply(10, 5), 50)
        self.assertEqual(divide(10, 5), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


class TestAdvanced(unittest.TestCase):
    def test_advanced_operations(self):
        self.assertEqual(power(2, 10), 1024)
        self.assertEqual(square_root(81), 9)
        self.assertEqual(percentage(200, 15), 30)
        self.assertEqual(modulus(17, 5), 2)

    def test_advanced_errors(self):
        with self.assertRaises(ValueError):
            square_root(-4)
        with self.assertRaises(ValueError):
            modulus(5, 0)


class TestScientific(unittest.TestCase):
    def test_scientific_operations(self):
        self.assertEqual(sine(30), 0.5)
        self.assertEqual(cosine(60), 0.5)
        self.assertEqual(tangent(45), 1)
        self.assertEqual(log10(1000), 3)
        self.assertEqual(natural_log(1), 0)
        self.assertEqual(factorial(5.0), 120)

    def test_scientific_errors(self):
        with self.assertRaises(ValueError):
            tangent(90)
        with self.assertRaises(ValueError):
            log10(0)
        with self.assertRaises(ValueError):
            factorial(2.5)


if __name__ == "__main__":
    unittest.main()
