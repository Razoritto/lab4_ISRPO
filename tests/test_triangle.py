import unittest

import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area_base_and_height(self):
        self.assertEqual(triangle.area(6, 3), 9)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_odd_product(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_perimeter_scalene(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(triangle.perimeter(4, 4, 4), 12)

    def test_perimeter_fractional(self):
        self.assertEqual(triangle.perimeter(1.5, 2, 2.5), 6)
