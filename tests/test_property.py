"""Property-based tests for :mod:`myproject.core`.

Hypothesis is the Python equivalent of the C++ template's libFuzzer harness:
it generates many inputs to exercise invariants the developer specifies,
catching edge cases that example-based tests miss.
"""

from __future__ import annotations

from hypothesis import given
from hypothesis import strategies as st

from myproject.core import factorial


@given(st.integers(min_value=0, max_value=20))
def test_factorial_is_positive(n: int) -> None:
    """``factorial(n) >= 1`` for all non-negative ``n``."""
    assert factorial(n) >= 1


@given(st.integers(min_value=1, max_value=20))
def test_factorial_recurrence(n: int) -> None:
    """``n! == n * (n-1)!`` — the defining recurrence."""
    assert factorial(n) == n * factorial(n - 1)


@given(st.integers(min_value=0, max_value=20))
def test_factorial_is_monotone(n: int) -> None:
    """``factorial`` is non-decreasing on the non-negative integers."""
    assert factorial(n) <= factorial(n + 1)
