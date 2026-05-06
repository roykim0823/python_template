"""Command-line entry point.

Invoked by `python -m myproject` or by the `myproject` console script
defined in ``pyproject.toml``.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from myproject import __version__
from myproject.core import factorial


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="myproject",
        description="Sample CLI demonstrating the project template.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "n",
        type=int,
        nargs="?",
        default=10,
        help="Compute factorial of N (default: 10).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI. Returns the process exit code."""
    args = _build_parser().parse_args(argv)
    try:
        result = factorial(args.n)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"{args.n}! = {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
