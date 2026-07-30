# CSE 2050 Gradescope Lab 2 / Module 2, Alondra Martinez

import math

class Circle:
    def __init__(self, center_x, center_y, radius):
        """Initializes a circle with center coordinates and radius"""
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius

    def area(self):
        """Returns the area of the circle using pi * r^2"""
        return math.pi * self.radius ** 2

    def contains_point(self, x, y):
        """Returns True if the point (x, y) is inside or on the circle, False otherwise"""
        # Calculate distance from the point to the center of the circle
        distance = math.sqrt((x - self.center_x) ** 2 + (y - self.center_y) ** 2)
        
        # Point is inside or on the circle if distance <= radius
        return distance <= self.radius

    def intersects(self, other):
        """Returns True if this circle intersects or touches another circle, False otherwise"""
        # Calculate distance between the two circle centers
        distance_between_centers = math.sqrt((other.center_x - self.center_x) ** 2 + 
                                            (other.center_y - self.center_y) ** 2)
        
        # Circles intersect if distance between centers <= sum of radii
        return distance_between_centers <= (self.radius + other.radius)