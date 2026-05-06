# Dummy Python Dev — Build `python_template` from Scratch

A step-by-step tutorial: starting from an empty directory, recreate this
project one file at a time. Each step explains *what* you're adding and
*why*.

You'll end up with the same repository you're reading from — but the
goal is to understand every piece, not to copy it.

## Step index

1. [Dev container](#step-1--the-dev-container)
2. [`uv` and a first `pyproject.toml`](#step-2--uv-and-a-first-pyprojecttoml)
3. [Git basics](#step-3--git-basics) — `.gitignore`, `.gitattributes`, `.editorconfig`
4. [Source layout (`src/myproject/`)](#step-4--source-layout)
5. [CLI entry point](#step-5--cli-entry-point)
6. [Dependency groups (dev + docs)](#step-6--dependency-groups)
7. [Lint + format with ruff](#step-7--lint--format-with-ruff)
8. [Strict typing with mypy](#step-8--strict-typing-with-mypy)
9. [Testing with pytest](#step-9--testing-with-pytest)
10. [Property-based tests with Hypothesis](#step-10--property-based-tests-with-hypothesis)
11. [Coverage](#step-11--coverage)
12. [Security: bandit + pip-audit](#step-12--security-bandit--pip-audit)
13. [Building wheels and sdists](#step-13--building-wheels-and-sdists)
14. [GitHub Actions CI](#step-14--github-actions-ci)
15. [Docs with mkdocs-material](#step-15--docs-with-mkdocs-material)
16. [Pre-commit hooks](#step-16--pre-commit-hooks)
17. [Conventional Commits + commitlint](#step-17--conventional-commits--commitlint)
18. [Community files](#step-18--community-files)
19. [Final polish + rename script](#step-19--final-polish--rename-script)

---

## Prerequisites

- **Docker Desktop** (or any Docker engine — Linux native, OrbStack on macOS)
- **VS Code** with the [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) extension installed
- **Git** and a terminal
- Basic familiarity with Python and the command line

> **Why we start with the container, not Python code.** The Python
> ecosystem has gotten much better — `uv` alone removes most of the
> "wrong Python on PATH" pain — but pinning the *toolchain* (interpreter,
> linters, doc builders) inside Docker is still the most reliable way to
> guarantee everyone gets the same setup.

---

## Step 1 — The dev container

> **Heads up.** The dev container has been **extracted out of this repo**
> into [polyglot_devcontainer](https://github.com/your-org/polyglot_devcontainer)
> so the same image can be reused by sibling templates (C++, Rust)
> without duplication. If you just want to *use* it, drop its `Dockerfile`
> + `devcontainer.json` into your project's `.devcontainer/` directory
> and skip the rest of this step. The walk-through below is preserved
> as educational content — useful if you want to recreate or fork the
> dev container.

**Goal**: a reproducible Linux environment with Python 3.13, `uv`, and
all the dev CLIs (ruff, mypy, pre-commit, bandit, pip-audit) pre-installed.

**Files added**

| File | Purpose |
| --- | --- |
| `.devcontainer/Dockerfile` | Image recipe — based on `mcr.microsoft.com/devcontainers/python:1-3.13-bookworm`. Adds Node.js (for commitlint), graphviz, shellcheck, and uv-managed Python 3.12 + 3.13 (the two supported minors). Installs ruff/mypy/pre-commit/bandit/pip-audit as `uv tool` envs. |
| `.devcontainer/devcontainer.json` | VS Code wiring — extensions (Python, Pylance, Ruff, mypy), per-language editor settings, `postCreateCommand: uv sync --all-groups`. |
| `.devcontainer/.dockerignore` | Excludes `.venv/`, caches, and build output from the docker build context. |

Read the actual files in `.devcontainer/` for the full content. Why
`uv tool install` instead of `pip install --user`? Each tool gets its
own isolated environment, so `mypy`'s deps can't conflict with `bandit`'s
deps, and the project venv stays clean.

> **Next**: install `uv` and write the first `pyproject.toml`.

---

## Step 2 — `uv` and a first `pyproject.toml`

**Goal**: a one-file declaration of the project — name, version, Python
version, dependencies — and a working `uv run` command.

**Why `uv`?** It bundles what used to be `pip` + `pip-tools` +
`virtualenv` + `pyenv` + `twine` into one Rust binary. `uv sync` resolves
deps and creates a `.venv/` in milliseconds; `uv run` executes a command
inside that venv without you needing to remember to `source` anything.

### 2a. Install uv (outside the container too, if you want)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2b. Write `pyproject.toml`

```toml
[project]
name = "myproject"
version = "0.1.0"
description = "A Python project template with modern tooling."
readme = "README.md"
requires-python = ">=3.12"
license = "MIT"
license-files = ["LICENSE"]
authors = [{ name = "Your Name", email = "you@example.com" }]
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/myproject"]
```

`hatchling` is the build backend — PEP 517-native, lightweight, the
default for modern uv projects. `requires-python = ">=3.12"` is the
floor; the CI matrix tests 3.12 and 3.13.

### 2c. Try it

```bash
uv sync                # creates .venv/, installs nothing yet
uv run python -c 'print("hello")'   # → hello
```

> **Next**: git hygiene baseline.

---

## Step 3 — Git basics

**Goal**: keep build/cache directories out of git, normalise line endings
across machines, and standardise indentation across editors.

### 3a. `.gitignore`

The Python equivalent of "ignore the build dir" is ignoring the venv,
package metadata, type-checker caches, and coverage data. Copy from
[`.gitignore`](.gitignore). The interesting non-obvious entries:

- `.venv/` — uv's default venv path; absent → re-created automatically.
- `.mypy_cache/`, `.ruff_cache/`, `.pytest_cache/`, `.hypothesis/` — tool caches.
- `# uv.lock` — **commented out** in the template. For an *application*
  you commit `uv.lock` so deployments are reproducible. For a *library*
  you usually don't, since downstream consumers resolve their own.

### 3b. `.gitattributes`

```
* text=auto eol=lf
*.py text eol=lf
*.bat text eol=crlf
```

`* text=auto eol=lf` makes every text file land with LF in the repo even
if a Windows contributor commits CRLF.

### 3c. `.editorconfig`

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 4

[*.py]
indent_size = 4
max_line_length = 100

[*.{yml,yaml,toml,json}]
indent_size = 2
```

`.gitattributes` fixes line endings *at commit time*; `.editorconfig`
fixes them (and indent style) *as you type*, in every editor that
supports it. Both — they're complementary.

> **Next**: lay out the source tree.

---

## Step 4 — Source layout

**Goal**: a `src/`-layout package that pip can install in editable mode
and tooling can import as `myproject`.

**Why `src/` layout?** Without `src/`, when you run `pytest` from the
project root, Python can `import myproject` from the working directory
*even if you forgot to install it*. That hides packaging bugs. With
`src/`, the only way to import the package is to install it (which `uv
sync` does automatically) — so your tests run against the same code
distributed users will get.

### 4a. The package skeleton

```
src/myproject/
├── __init__.py        # version + public re-exports
├── __main__.py        # `python -m myproject` entry point (Step 5)
├── core.py            # the actual domain code
└── py.typed           # empty marker file — tells mypy/pyright "I ship types"
```

### 4b. `src/myproject/__init__.py`

```python
"""myproject — a Python project template."""

from __future__ import annotations
from importlib.metadata import PackageNotFoundError, version
from myproject.core import factorial

__all__ = ["__version__", "factorial"]

try:
    __version__ = version("myproject")
except PackageNotFoundError:
    __version__ = "0.0.0+local"
```

The `importlib.metadata.version` call reads from the installed package
metadata — same string you put in `pyproject.toml`. The `try/except` is
the standard "what if someone runs from a source checkout that hasn't
been pip-installed" fallback.

### 4c. `src/myproject/core.py`

```python
"""Sample domain code — replace with your real code."""

from __future__ import annotations
from functools import reduce
from operator import mul


def factorial(n: int) -> int:
    """Return n!. Raises ValueError for negative inputs."""
    if n < 0:
        raise ValueError(f"factorial is undefined for negative integers: {n}")
    return reduce(mul, range(1, n + 1), 1)
```

### 4d. `src/myproject/py.typed`

An **empty** file. Per [PEP 561](https://peps.python.org/pep-0561/), its
presence tells type checkers that the package ships its own type
annotations and they should look at the source rather than fall back to
typeshed. Forget this file → your downstream users see `Any` everywhere.

### 4e. Try it

```bash
uv sync
uv run python -c 'from myproject import factorial; print(factorial(10))'
# → 3628800
```

> **Next**: a CLI entry point.

---

## Step 5 — CLI entry point

**Goal**: `python -m myproject 12` and `myproject 12` (after install)
both print `12! = 479001600`.

### 5a. `src/myproject/__main__.py`

```python
import argparse, sys
from collections.abc import Sequence
from myproject import __version__
from myproject.core import factorial

def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="myproject")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("n", type=int, nargs="?", default=10)
    args = parser.parse_args(argv)
    try:
        result = factorial(args.n)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    print(f"{args.n}! = {result}"); return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

The trick: `main()` returns the *exit code* (PEP 8: small functions,
testable). The `if __name__ == "__main__"` shim wraps that into
`SystemExit`, which is what Python actually wants for a process exit.

### 5b. Tell pyproject.toml about the script

```toml
[project.scripts]
myproject = "myproject.__main__:main"
```

After `uv sync` (or `pip install -e .`), the `myproject` command is on
`PATH` automatically.

### 5c. Try it

```bash
uv sync
uv run python -m myproject 5      # → 5! = 120
uv run myproject 5                 # → 5! = 120 (via the console script)
uv run myproject --version         # → myproject 0.1.0
```

> **Next**: split deps into runtime vs. development.

---

## Step 6 — Dependency groups

**Goal**: keep test/lint/docs tools out of the wheel that ships to PyPI.

PEP 735 introduced **dependency groups** — declared in `pyproject.toml`,
not part of the package's runtime dependencies, opted into via
`uv sync --group dev` (or `--all-groups`).

```toml
[dependency-groups]
dev = [
    "pytest>=8.3",
    "pytest-cov>=5.0",
    "hypothesis>=6.112",
    "ruff>=0.7",
    "mypy>=1.13",
    "bandit[toml]>=1.7",
    "pip-audit>=2.7",
    "pre-commit>=4.0",
]
docs = [
    "mkdocs>=1.6",
    "mkdocs-material>=9.5",
    "mkdocstrings[python]>=0.27",
]
```

```bash
uv sync --group dev          # install package + dev tools
uv sync --all-groups         # install everything (default for contributors)
uv sync                      # install package only (closest to what users get)
```

Compare to the older `[project.optional-dependencies] = { dev = [...] }`
pattern — that put dev deps in the *wheel* metadata, exposing them to
downstream `pip install myproject[dev]`. Dependency groups are
project-internal: they live in pyproject.toml but never reach the wheel.

> **Next**: ruff lints + formats.

---

## Step 7 — Lint + format with ruff

**Goal**: one fast tool that does the work of flake8, isort, pyupgrade,
black, and most of pylint.

### 7a. Configure ruff in `pyproject.toml`

```toml
[tool.ruff]
line-length = 100
target-version = "py312"
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "W", "F", "I", "B", "UP", "N", "C4", "SIM", "RUF",
          "PT", "PL", "S", "TID"]
ignore = ["E501", "PLR0913", "S101"]

[tool.ruff.lint.per-file-ignores]
"tests/**/*.py" = ["S", "PLR2004", "ANN", "D"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
docstring-code-format = true

[tool.ruff.lint.isort]
known-first-party = ["myproject"]
```

Each `select` prefix is a rule family — `E`/`W` (pycodestyle), `F`
(pyflakes), `I` (isort), `B` (likely-bug detection), `UP` (auto-upgrade
old syntax), `N` (PEP 8 naming), `C4` (comprehensions), `SIM`
(simplifications), `RUF` (ruff-native), `PT` (pytest style), `PL`
(pylint-derived), `S` (security via bandit subset), `TID` (relative
imports).

`per-file-ignores` for tests is the standard relax: assert is fine,
magic numbers are fine, undocumented test functions are fine.

### 7b. Try it

```bash
uv run ruff check                  # lint everything
uv run ruff check --fix            # auto-fix anything ruff knows how to
uv run ruff format                 # reformat (replaces black)
uv run ruff format --check         # CI-mode: fail on diff
```

> **Next**: strict static typing.

---

## Step 8 — Strict typing with mypy

**Goal**: every function annotated, no implicit `Any`, no untyped
function calls slipping through.

### 8a. Configure mypy

```toml
[tool.mypy]
python_version = "3.12"
strict = true
files = ["src", "tests"]
warn_unreachable = true
show_error_codes = true
pretty = true

[[tool.mypy.overrides]]
module = "tests.*"
disallow_untyped_defs = false
disallow_incomplete_defs = false
```

`strict = true` is shorthand for ~10 individual flags — it's the bar you
want for new code. The override relaxes test functions (return-type
annotations on every `test_xxx` would just be noise: they always return
`None`).

### 8b. Try it

```bash
uv run mypy
# Success: no issues found in N source files
```

If you see errors, fix them at the *source* — adding `# type: ignore`
should be a last resort, with a comment explaining why.

> **Next**: tests.

---

## Step 9 — Testing with pytest

**Goal**: a fast, descriptive test runner with built-in fixtures and
parametrisation.

### 9a. Configure pytest

```toml
[tool.pytest.ini_options]
minversion = "8.0"
addopts = [
    "-ra",
    "--strict-markers",
    "--strict-config",
    "--showlocals",
]
testpaths = ["tests"]
xfail_strict = true
filterwarnings = ["error"]
```

`--strict-markers` and `--strict-config` make typos in `@pytest.mark`
decorators or `[tool.pytest.ini_options]` keys fail loudly instead of
silently. `filterwarnings = ["error"]` promotes runtime warnings to
errors — test code surfaces deprecations early.

### 9b. Write a test

```python
# tests/test_core.py
import pytest
from myproject.core import factorial

class TestFactorial:
    def test_zero_returns_one(self):
        assert factorial(0) == 1

    @pytest.mark.parametrize(("n", "expected"),
        [(2, 2), (3, 6), (5, 120), (10, 3_628_800)])
    def test_small_values(self, n, expected):
        assert factorial(n) == expected

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="undefined for negative"):
            factorial(-1)
```

### 9c. Try it

```bash
uv run pytest -v
# → 6 passed in 0.05s
```

> **Next**: property-based testing.

---

## Step 10 — Property-based tests with Hypothesis

**Goal**: tests that generate hundreds of inputs to find edge cases your
example-based tests miss. The Python equivalent of the C++ template's
libFuzzer harness.

### 10a. Profile registration in `tests/conftest.py`

```python
from hypothesis import HealthCheck, settings

settings.register_profile("default", deadline=200, max_examples=50,
    suppress_health_check=[HealthCheck.too_slow])
settings.register_profile("ci", deadline=400, max_examples=200)
settings.load_profile("default")
```

Local runs use the fast `default` profile; CI sets
`HYPOTHESIS_PROFILE=ci` for thorough exploration.

### 10b. Write a property test

```python
# tests/test_property.py
from hypothesis import given
from hypothesis import strategies as st
from myproject.core import factorial

@given(st.integers(min_value=1, max_value=20))
def test_factorial_recurrence(n):
    """The defining property: n! == n * (n-1)!"""
    assert factorial(n) == n * factorial(n - 1)
```

The body looks like a regular test, but Hypothesis runs it 50× (or 200×
in CI) with different inputs in `[1, 20]`, automatically shrinking any
failure to the smallest counter-example.

### 10c. Try it

```bash
uv run pytest tests/test_property.py -v
# → 3 passed in 0.12s
```

> **Next**: coverage.

---

## Step 11 — Coverage

`pytest-cov` is already installed via the `dev` group. Configure it in
`pyproject.toml`:

```toml
[tool.pytest.ini_options]
addopts = [
    # ... previous flags ...
    "--cov=myproject",
    "--cov-branch",
    "--cov-report=term-missing",
    "--cov-report=xml",
]

[tool.coverage.run]
source = ["src"]
branch = true

[tool.coverage.report]
fail_under = 80
show_missing = true
exclude_lines = [
    "pragma: no cover",
    "raise NotImplementedError",
    "if TYPE_CHECKING:",
]
```

`branch = true` measures *branch* coverage (every `if/else` arm), not
just line coverage — a more honest metric. `fail_under = 80` makes
`uv run pytest` exit non-zero if coverage drops; tighten as your code
matures.

### Try it

```bash
uv run pytest
# → coverage report in the terminal + coverage.xml for codecov
```

> **Next**: security.

---

## Step 12 — Security: bandit + pip-audit

Two complementary tools:

- **bandit** — *static* security lint. Catches `eval`, `pickle.loads` on
  untrusted data, weak crypto, hardcoded passwords. Configured under
  `[tool.bandit]` in pyproject.toml.
- **pip-audit** — *dynamic* CVE check against installed deps using the
  PyPI advisory database.

```bash
uv run bandit -c pyproject.toml -r src
uv run pip-audit --strict
```

Bandit runs in pre-commit; pip-audit runs in CI (advisory, not a hard gate
— a vulnerable transitive isn't always actionable in a PR).

> **Next**: ship a wheel.

---

## Step 13 — Building wheels and sdists

```bash
uv build
# Produces:
# dist/myproject-0.1.0-py3-none-any.whl
# dist/myproject-0.1.0.tar.gz
```

Sanity-check the wheel installs cleanly:

```bash
uv venv /tmp/check
uv pip install --python /tmp/check/bin/python dist/*.whl
/tmp/check/bin/python -c 'import myproject; print(myproject.__version__)'
# → 0.1.0
```

Publishing to PyPI is one more command: `uv publish` (requires API
token configured via `UV_PUBLISH_TOKEN`).

> **Next**: CI.

---

## Step 14 — GitHub Actions CI

Mirror what you ran locally — but across a Python version matrix and on
Linux + macOS. See `.github/workflows/ci.yml` for the full file. Highlights:

```yaml
jobs:
  lint:                     # fast — gates the matrix
    steps:
      - uses: astral-sh/setup-uv@v4
        with: { enable-cache: true }
      - run: uv sync --group dev
      - run: uv run ruff check --output-format=github
      - run: uv run ruff format --check
      - run: uv run mypy

  test:
    needs: lint
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest]
        python-version: ["3.12", "3.13"]
    steps:
      - uses: astral-sh/setup-uv@v4
        with: { enable-cache: true }
      - uses: actions/setup-python@v5
        with: { python-version: ${{ matrix.python-version }} }
      - run: uv sync --group dev
      - run: uv run pytest -v
        env: { HYPOTHESIS_PROFILE: ci }

  security:
    steps:
      - run: uv run bandit -c pyproject.toml -r src
      - run: uv run pip-audit --strict
        continue-on-error: true   # advisory, not a gate

  build:
    needs: [lint, test]
    steps:
      - run: uv build
      - run: |
          uv venv /tmp/install-check
          uv pip install --python /tmp/install-check/bin/python dist/*.whl
          /tmp/install-check/bin/python -c "import myproject; print(myproject.__version__)"
```

`astral-sh/setup-uv@v4` installs uv and caches wheels — first run takes
~30 s, subsequent runs are seconds.

> **Next**: docs.

---

## Step 15 — Docs with mkdocs-material

**Goal**: a beautifully-themed docs site rendered from Markdown +
docstrings, deployed to GitHub Pages on every push to `main`.

### 15a. `mkdocs.yml`

```yaml
site_name: myproject
theme:
  name: material
  features: [navigation.tabs, content.code.copy, search.highlight]

plugins:
  - search
  - mkdocstrings:
      handlers:
        python:
          options:
            docstring_style: google
            show_signature_annotations: true
            separate_signature: true

nav:
  - Home: index.md
  - Getting started: getting-started.md
  - API reference: api.md

watch:
  - src/myproject     # live-reload when source changes
```

### 15b. `docs/api.md` — auto-generated from docstrings

```markdown
## `myproject.core`

::: myproject.core
```

mkdocstrings pulls every public function's docstring from
`src/myproject/core.py` and renders it. Edit the docstring → docs
update.

### 15c. Build and serve

```bash
uv run mkdocs serve            # → http://127.0.0.1:8000
uv run mkdocs build --strict   # CI-mode: fail on broken links / refs
```

The `docs.yml` workflow builds on every push and deploys to GitHub
Pages on pushes to `main`.

> **Next**: pre-commit.

---

## Step 16 — Pre-commit hooks

Catch formatting + hygiene errors *before* the commit lands so CI is
not the first place a contributor sees a failed format check.

```yaml
# .pre-commit-config.yaml — abridged
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.7.4
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.13.0
    hooks:
      - id: mypy
        additional_dependencies: [pytest>=8.3, hypothesis>=6.112]
        args: [--config-file=pyproject.toml]
        files: ^(src|tests)/

  - repo: https://github.com/PyCQA/bandit
    rev: 1.7.10
    hooks:
      - id: bandit
        args: ["-c", "pyproject.toml"]
```

```bash
uv tool install pre-commit
pre-commit install                           # registers .git/hooks/pre-commit
pre-commit install --hook-type commit-msg    # for conventional-commit checks
pre-commit run --all-files                   # one-time sweep
```

> **Next**: commit conventions.

---

## Step 17 — Conventional Commits + commitlint

Same setup as the C++ template — `commitlint.config.js` extending
`@commitlint/config-conventional`, enforced by
`.github/workflows/commitlint.yml` on PR titles and pushed commits.

```js
module.exports = {
  extends: ["@commitlint/config-conventional"],
  rules: {
    "type-enum": [2, "always",
      ["build", "chore", "ci", "docs", "feat", "fix",
       "perf", "refactor", "revert", "style", "test"]],
    "header-max-length": [2, "always", 100],
  },
};
```

Local enforcement comes from the `conventional-pre-commit` hook (Step 16).

> **Next**: community files.

---

## Step 18 — Community files

GitHub picks up these by convention — no workflow wiring needed:

| File | What GitHub does with it |
| --- | --- |
| `CONTRIBUTING.md` | Linked from "New issue" / "New PR" screens. |
| `CODE_OF_CONDUCT.md` | Shown on the Community Standards tab. |
| `SECURITY.md` | Adds a **Security** tab CTA. |
| `.github/ISSUE_TEMPLATE/{bug_report,feature_request,config}.yml` | Form-style issue creation. |
| `.github/PULL_REQUEST_TEMPLATE.md` | PR description scaffold. |
| `CHANGELOG.md` | Free-form, but the [Keep a Changelog](https://keepachangelog.com/) format is the de-facto standard. |

For `CHANGELOG.md`, structure looks like:

```markdown
# Changelog

## [Unreleased]
### Added
- ...

## [0.1.0] — 2026-01-15
### Added
- Initial release.

[Unreleased]: https://github.com/your-org/myproject/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/your-org/myproject/releases/tag/v0.1.0
```

> **Next**: final polish.

---

## Step 19 — Final polish + rename script

**README.md** — the project landing page. Cover: what it is, install,
quick start, link to the docs site.

**`rename.sh`** — a one-shot script to rename the template from
`myproject` to whatever the user picks. See the bundled file; key
operations:

```bash
git mv "src/myproject" "src/${NEW_NAME}"
sed -i -E "s/\bmyproject\b/${NEW_NAME}/g" pyproject.toml mkdocs.yml ...
```

Use word boundaries (`\b`) so substrings like `myprojectfoo` aren't
clobbered.

### Try it (full repo verification)

```bash
uv sync --all-groups
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest -v
uv run mkdocs build --strict
uv build
```

All green → you have a complete Python project template:

```
.
├── (no .devcontainer/ — see polyglot_devcontainer repo)
├── .editorconfig          ← Step 3
├── .github/               ← Steps 14, 17, 18
├── .gitignore
├── .gitattributes
├── .pre-commit-config.yaml ← Step 16
├── CHANGELOG.md           ← Step 18
├── CONTRIBUTING.md        ← Step 18
├── CODE_OF_CONDUCT.md     ← Step 18
├── SECURITY.md            ← Step 18
├── LICENSE
├── README.md
├── commitlint.config.js   ← Step 17
├── docs/                  ← Step 15
├── mkdocs.yml             ← Step 15
├── pyproject.toml         ← Steps 2, 6, 7, 8, 9, 11, 12
├── rename.sh              ← Step 19
├── src/myproject/         ← Steps 4, 5
└── tests/                 ← Steps 9, 10
```

### What you can do with it

| Task | Command |
| --- | --- |
| Fresh sync | `uv sync --all-groups` |
| Run lint + types + tests | `uv run ruff check && uv run mypy && uv run pytest` |
| Build docs | `uv run mkdocs serve` |
| Build wheel | `uv build` |
| Use the template | Click "Use this template" on GitHub, or `./rename.sh my_new_name` |
