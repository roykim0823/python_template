"""Core library functions — replace this with your real domain code.

The sample :func:`factorial` mirrors the cmake_template's example
function so the two templates stay narratively in sync.
"""

from __future__ import annotations

from functools import reduce
from operator import mul


def factorial(n: int) -> int:
    """Return ``n!``.

    Args:
        n: A non-negative integer.

    Returns:
        The factorial of ``n``. ``factorial(0)`` is ``1`` by convention.

    Raises:
        ValueError: If ``n`` is negative.

    Examples:
        >>> factorial(5)
        120
        >>> factorial(0)
        1
    """
    if n < 0:
        msg = f"factorial is undefined for negative integers: {n}"
        raise ValueError(msg)
    return reduce(mul, range(1, n + 1), 1)
