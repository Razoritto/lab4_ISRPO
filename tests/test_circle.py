import unittest

import circle


class CircleTestCase(unittest.TestCase):
    def test_area_radius(self):
        self.assertAlmostEqual(circle.area(6), 113.09733553)

    def test_area_zero(self):
        self.assertAlmostEqual(circle.area(0), 0)

    def test_area_fractional(self):
        self.assertAlmostEqual(circle.area(0.5), 0.78539816)

    def test_perimeter_radius(self):
        self.assertAlmostEqual(circle.perimeter(6), 37.69911184)

    def test_perimeter_zero(self):
        self.assertAlmostEqual(circle.perimeter(0), 0)

    def test_perimeter_fractional(self):
        self.assertAlmostEqual(circle.perimeter(0.5), 3.14159265)
