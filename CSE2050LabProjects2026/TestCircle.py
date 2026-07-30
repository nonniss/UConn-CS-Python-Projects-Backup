# CSE 2050 Gradescope Lab 2 / Module 2, Alondra Martinez

import unittest
import math
from Circle import Circle # import class Circle from file Circle.py

class TestCircle(unittest.TestCase):
    def setUp(self):
        """Create some circles for testing"""
        # Circle at origin with radius 5
        self.c1 = Circle(0, 0, 5)
        # Circle at (3,4) with radius 2
        self.c2 = Circle(3, 4, 2)
        # Unit circle at (1,1)
        self.c3 = Circle(1, 1, 1)

    def test_init(self):
        """Tests that circles are initialized with correct attributes"""
        # Test circle 1 attributes
        self.assertEqual(self.c1.center_x, 0)
        self.assertEqual(self.c1.center_y, 0)
        self.assertEqual(self.c1.radius, 5)
        
        # Test circle 2 attributes
        self.assertEqual(self.c2.center_x, 3)
        self.assertEqual(self.c2.center_y, 4)
        self.assertEqual(self.c2.radius, 2)

    def test_area(self):
        """Tests that the area method correctly calculates the area of circles"""
        # Test area of circle at origin (c1: radius 5)
        # Area should be pi * 5^2 = 25 * pi
        self.assertAlmostEqual(self.c1.area(), math.pi * 25)
        
        # Test area of circle not at origin (c2: radius 2)
        # Area should be pi * 2^2 = 4 * pi
        self.assertAlmostEqual(self.c2.area(), math.pi * 4)

    def test_contains_point(self):
        """Tests that contains_point correctly identifies if a point is inside the circle"""
        # Test a point clearly inside the circle (c1 centered at origin with radius 5)
        # Point (0, 0) is at the center, so it's definitely inside
        self.assertTrue(self.c1.contains_point(0, 0))
        
        # Test a point exactly on the circle's circumference
        # Point (5, 0) is exactly 5 units from origin, right on the edge
        self.assertTrue(self.c1.contains_point(5, 0))
        
        # Test a point outside the circle
        # Point (10, 10) is way outside the circle
        self.assertFalse(self.c1.contains_point(10, 10))

    def test_intersects(self):
        """Tests that intersects correctly identifies if two circles overlap or touch"""
        # Test two circles that clearly overlap
        # c1 is at (0,0) with radius 5, c3 is at (1,1) with radius 1
        # Distance between centers is about 1.41, sum of radii is 6, so they overlap
        self.assertTrue(self.c1.intersects(self.c3))
        
        # Test two circles that just touch
        # Create a circle that exactly touches c1
        c4 = Circle(10, 0, 5)  # At (10,0) with radius 5
        # Distance between (0,0) and (10,0) is 10, sum of radii is 5+5=10
        self.assertTrue(self.c1.intersects(c4))
        
        # Test two circles that don't intersect
        # Create a circle far away from c1
        c5 = Circle(20, 20, 2)  # At (20,20) with radius 2
        # Distance is way more than 5+2=7, so they don't touch
        self.assertFalse(self.c1.intersects(c5))

unittest.main() # This line tells unittest to 
                #    1) create an object for every untitest.TestCase class
                #    2) Run every method that begins with 'test' in those objects