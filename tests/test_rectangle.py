import unittest

import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_area_different_sides(self):
        self.assertEqual(rectangle.area(5, 3), 15)

    def test_area_zero_width(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_equal_sides(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_perimeter_different_sides(self):
        self.assertEqual(rectangle.perimeter(5, 3), 16)

    def test_perimeter_zero_width(self):
        self.assertEqual(rectangle.perimeter(10, 0), 20)

    def test_perimeter_fractional(self):
        self.assertEqual(rectangle.perimeter(1.5, 2.25), 7.5)
