"""Small geometry helpers (test fixture for docdrift)."""


def scale(pts, factor, origin=(0.0, 0.0)):
    """Scale points by a factor around an origin.

    Args:
        points (list): The points to scale.
        factor (float): The scale factor.

    Returns:
        list: The scaled points.
    """
    ox, oy = origin
    return [(ox + (x - ox) * factor, oy + (y - oy) * factor) for x, y in pts]


def area(width, height, *, strict=False):
    """Return the area of a rectangle.

    Args:
        width (float): Width of the rectangle.
        height (float): Height of the rectangle.

    Returns:
        float: The area.
    """
    if strict and (width < 0 or height < 0):
        raise ValueError("negative size")
    return width * height
