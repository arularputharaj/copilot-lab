"""Utility functions for sorting values and calculating the sum of squares."""


def bubble_sort(values):
    """Sort a sequence in ascending order using bubble sort.

    Args:
        values: A mutable sequence that supports item assignment and comparison.

    Returns:
        The same sequence, sorted in place.
    """
    n = len(values)

    while n > 1:
        last_swap = 0

        for i in range(n - 1):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        n = last_swap

    return values


def sum_of_squares(values):
    """Return the sum of the squares of the supplied values.

    Args:
        values: An iterable of numeric values.

    Returns:
        The sum of each value multiplied by itself.
    """
    return sum(value * value for value in values)

