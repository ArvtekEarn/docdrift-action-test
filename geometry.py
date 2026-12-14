"""Small geometry helpers (test fixture for docdrift)."""


def scale(points, factor):
    """Scale points by a factor.

    Args:
        points (list): The points to scale.
        factor (float): The scale factor.

    Returns:
        list: The scaled points.
    """
    return [(x * factor, y * factor) for x, y in points]


def area(width, height):
    """Return the area of a rectangle.

    Args:
        width (float): Width of the rectangle.
        height (float): Height of the rectangle.

    Returns:
        float: The area.
    """
    return width * height
