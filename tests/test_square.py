import unittest

import square


class SquareTestCase(unittest.TestCase):
    def test_area_side(self):
        self.assertEqual(square.area(6), 36)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_fractional(self):
        self.assertEqual(square.area(2.5), 6.25)

    def test_perimeter_side(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_fractional(self):
        self.assertEqual(square.perimeter(2.5), 10)
