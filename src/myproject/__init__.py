"""myproject — a Python project template.

Replace this docstring with a one-paragraph description of what your
package does. The package version is defined in pyproject.toml and
exposed here as ``__version__``.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from myproject.core import factorial

__all__ = ["__version__", "factorial"]

try:
    __version__ = version("myproject")
except PackageNotFoundError:
    # Package not installed (e.g., source tree without `pip install -e .`).
    __version__ = "0.0.0+local"
