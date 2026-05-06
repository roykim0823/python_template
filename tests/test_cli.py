"""Smoke tests for the command-line entry point."""

from __future__ import annotations

import pytest

from myproject import __version__
from myproject.__main__ import main


def test_default_argument(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "10! = 3628800" in out


def test_explicit_argument(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["5"]) == 0
    out = capsys.readouterr().out
    assert "5! = 120" in out


def test_negative_returns_error_code(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["-3"]) == 2
    err = capsys.readouterr().err
    assert "undefined for negative" in err


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    out = capsys.readouterr().out
    assert __version__ in out


def test_invalid_argument_exits_2(capsys: pytest.CaptureFixture[str]) -> None:
    """argparse uses exit code 2 for parse errors — pytest catches via SystemExit."""
    with pytest.raises(SystemExit) as excinfo:
        main(["not-an-int"])
    assert excinfo.value.code == 2
