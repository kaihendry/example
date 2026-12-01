"""Cursor pagination example with an executable boundary case."""

from bisect import bisect_right


def page_after(values: list[int], cursor: int) -> list[int]:
    """Return all sorted values strictly greater than the cursor.

    >>> page_after([1, 2, 2, 3], 2)
    [3]
    >>> page_after([], 2)
    []
    """
    return values[bisect_right(values, cursor):]
