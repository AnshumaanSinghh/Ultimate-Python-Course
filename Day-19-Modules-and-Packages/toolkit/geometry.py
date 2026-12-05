"""toolkit.geometry - simple shape and distance calculations."""

# An ABSOLUTE import of a standard-library module.
import math

__all__ = ["circle_area", "rectangle_area", "distance"]


def circle_area(radius):
    """Return the area of a circle with the given radius."""
    return math.pi * radius ** 2


def rectangle_area(width, height):
    """Return the area of a rectangle."""
    return width * height


def distance(point_a, point_b):
    """Return the straight-line distance between two (x, y) points."""
    # math.dist (Python 3.8+) works for points with any number of dimensions.
    return math.dist(point_a, point_b)
