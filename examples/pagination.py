"""A reference implementation for cursor pagination on sorted integers."""


def page_after(values: list[int], cursor: int) -> list[int]:
    """Return the sorted values strictly greater than cursor.

    >>> page_after([1, 2, 2, 3], 2)
    [3]
    >>> page_after([1, 2], 2)
    []
    """
    return [value for value in values if value > cursor]
