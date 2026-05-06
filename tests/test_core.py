"""Example-based tests for :mod:`myproject.core`."""

from __future__ import annotations

import pytest

from myproject.core import factorial


class TestFactorial:
    """Spec-by-example tests grouped under one class for readability."""

    def test_zero_returns_one(self) -> None:
        assert factorial(0) == 1

    def test_one_returns_one(self) -> None:
        assert factorial(1) == 1

    @pytest.mark.parametrize(
        ("n", "expected"),
        [
            (2, 2),
            (3, 6),
            (5, 120),
            (10, 3_628_800),
        ],
    )
    def test_small_values(self, n: int, expected: int) -> None:
        assert factorial(n) == expected

    def test_negative_raises(self) -> None:
        with pytest.raises(ValueError, match="undefined for negative"):
            factorial(-1)
