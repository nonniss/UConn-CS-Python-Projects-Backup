# shapes.py
# Name: Alondra Martinez

import unittest


class Polygon:
    def __init__(self, sides):
        self.sides = sides

    def perimeter(self):
        return sum(self.sides)

    def area(self):
        return None  # subclasses override this

    def __str__(self):
        return f"Polygon with {len(self.sides)} sides"


class Rectangle(Polygon):
    def __init__(self, width, height):
        super().__init__([width, height, width, height])
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __str__(self):
        return f"Rectangle: width={self.width}, height={self.height}"

    # perimeter() inherited from Polygon


class Triangle(Polygon):
    def __init__(self, base, height, hypotenuse):
        # call parent init with the three sides as a list
        super().__init__([base, height, hypotenuse])
        # store each side as its own variable
        self.base = base
        self.height = height
        self.hypotenuse = hypotenuse

    def area(self):
        # triangle area formula
        return 0.5 * self.base * self.height

    def __str__(self):
        return f"Triangle: base={self.base}, height={self.height}, hypotenuse={self.hypotenuse}"


# ── Tests ──────────────────────────────────────────────────────────────

class TestPolygon(unittest.TestCase):
    def test_perimeter(self):
        self.assertEqual(Polygon([3, 4, 5]).perimeter(), 12)

    def test_area(self):
        self.assertIsNone(Polygon([3, 4, 5]).area())

    def test_str(self):
        self.assertEqual(str(Polygon([1, 2, 3])), "Polygon with 3 sides")


class TestRectangle(unittest.TestCase):
    def test_perimeter_inherited(self):
        self.assertEqual(Rectangle(4, 6).perimeter(), 20)

    def test_area(self):
        self.assertEqual(Rectangle(4, 6).area(), 24)

    def test_str(self):
        self.assertEqual(str(Rectangle(4, 6)), "Rectangle: width=4, height=6")

    def test_is_polygon(self):
        self.assertIsInstance(Rectangle(3, 5), Polygon)


class TestTriangle(unittest.TestCase):
    def test_sides_stored(self):
        t = Triangle(3, 4, 5)
        self.assertEqual(t.base, 3)
        self.assertEqual(t.height, 4)
        self.assertEqual(t.hypotenuse, 5)

    def test_perimeter_inherited(self):
        self.assertEqual(Triangle(3, 4, 5).perimeter(), 12)

    def test_area(self):
        self.assertEqual(Triangle(3, 4, 5).area(), 6.0)

    def test_str(self):
        self.assertEqual(str(Triangle(3, 4, 5)), "Triangle: base=3, height=4, hypotenuse=5")

    def test_is_polygon(self):
        self.assertIsInstance(Triangle(3, 4, 5), Polygon)


if __name__ == "__main__":
    unittest.main(verbosity=2)