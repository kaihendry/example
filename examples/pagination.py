"""Cursor pagination example with an executable boundary case."""

from bisect import bisect_right


def page_after(values: list[int], cursor: int) -> list[int]:
    """Return all values strictly greater than the cursor, in ascending order.

    >>> page_after([3, 1, 2, 2], 2)
    [3]
    >>> page_after([1, 2, 2, 3], 2)
    [3]
    >>> page_after([], 2)
    []
    """
    ordered = sorted(values)
    return ordered[bisect_right(ordered, cursor):]
