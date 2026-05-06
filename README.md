# python_template

[![CI](https://github.com/your-org/myproject/actions/workflows/ci.yml/badge.svg)](https://github.com/your-org/myproject/actions/workflows/ci.yml)
[![Docs](https://github.com/your-org/myproject/actions/workflows/docs.yml/badge.svg)](https://your-org.github.io/myproject/)
[![codecov](https://codecov.io/gh/your-org/myproject/branch/main/graph/badge.svg)](https://codecov.io/gh/your-org/myproject)
[![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13-blue)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A modern Python project template — fork it as a starting point, replace
`myproject` with your real package name, and start coding.

## At a glance

By default:

- 📦 **uv** for dependency + virtualenv + lockfile management
- 🦀 **ruff** for lint + format + import sort (one fast Rust tool)
- 🔍 **mypy** strict-mode type checking
- 🧪 **pytest** + **pytest-cov** + **hypothesis** (property-based) tests
- 🛡️ **bandit** + **pip-audit** for security
- 📚 **mkdocs-material** + **mkdocstrings** for docs
- 🪝 **pre-commit** hooks for local hygiene
- ✍️ **Conventional Commits** enforced by commitlint
- ⚙️ GitHub Actions CI matrix across Python 3.12 – 3.13

> **Looking for a dev container?** This repo no longer ships its own.
> Use the shared
> [polyglot_devcontainer](https://github.com/your-org/polyglot_devcontainer)
> — drop its `Dockerfile` + `devcontainer.json` into a local
> `.devcontainer/` directory and you get every tool listed in
> [Prerequisites](#prerequisites) pre-installed.

## Prerequisites

You only need two things to run the full quality gate:

| Tool | Minimum | Used for |
| --- | --- | --- |
| **Python** | 3.12 | runtime — CI tests 3.12 + 3.13 |
| **uv** | 0.5+ | dependency resolver, venv, lockfile, runner |

Install:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh

# Optional — uv installs Python on demand if missing, but you can pre-pull:
uv python install 3.12 3.13
```

Everything else (`ruff`, `mypy`, `pytest`, `mkdocs`, `bandit`, …) is
declared in `pyproject.toml`'s `[dependency-groups]` and installed by
`uv sync --all-groups`. No global pip/pipx setup required.

If you'd rather not install Python locally, see the
[polyglot_devcontainer](https://github.com/your-org/polyglot_devcontainer)
repo — its image ships uv + Python 3.12/3.13 + every dev CLI
pre-installed, and works for the C++ and Rust sibling templates too.

## Getting started

### Use the GitHub template

Click the green **Use this template** button at the top of the repo to
generate your own copy on GitHub. Then clone the result and run the
rename script:

```bash
git clone https://github.com/<user>/<your_new_repo>.git
cd <your_new_repo>
./rename.sh my_cool_project   # rewrites src/myproject → src/my_cool_project, etc.
```

### Or rename locally

If you cloned the template directly (no GitHub-template flow):

```bash
./rename.sh my_cool_project
```

The script validates the new name is a legal Python identifier, `git
mv`s `src/myproject/` to your name, and rewrites every `myproject`
reference. Delete `rename.sh` once done.

### Quick start

```bash
uv sync --all-groups       # install package + dev + docs deps
uv run pytest              # run the tests
uv run myproject 12        # run the CLI: → 12! = 479001600
```

## Project layout

| Path | What it is |
| --- | --- |
| `pyproject.toml` | The single source of truth — project metadata + ruff/mypy/pytest/coverage/bandit config + dependency groups. |
| `src/myproject/` | The Python package. `src/` layout so imports go through the installed package, not the working directory. |
| `tests/` | Pytest tests; `test_core.py` (example-based) and `test_property.py` (Hypothesis property tests). |
| `docs/` | mkdocs-material site source — Markdown + `::: module` directives that mkdocstrings expands from docstrings. |
| `mkdocs.yml` | mkdocs configuration. |
| `.github/` | GitHub Actions workflows (CI, docs, commitlint, codeql), dependabot config, issue/PR templates. |
| `.editorconfig` | Cross-editor whitespace + encoding baseline. |
| `.pre-commit-config.yaml` | Pre-commit hooks — ruff, mypy, bandit, prettier, shellcheck, conventional-commits check. |
| `commitlint.config.js` | Conventional Commits rule set, enforced by `.github/workflows/commitlint.yml`. |
| `CHANGELOG.md` | [Keep a Changelog](https://keepachangelog.com/) format. |
| `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` / `SECURITY.md` | Community files. |
| `rename.sh` | One-shot rename — delete after first use. |
| `dummy_python_dev.md` | Step-by-step tutorial: rebuild this template from an empty directory. |

## Daily commands

| Task | Command |
| --- | --- |
| Sync deps | `uv sync --all-groups` |
| Lint | `uv run ruff check` |
| Lint + auto-fix | `uv run ruff check --fix` |
| Format | `uv run ruff format` |
| Format check (CI) | `uv run ruff format --check` |
| Type check | `uv run mypy` |
| Test | `uv run pytest` |
| Test verbose | `uv run pytest -v` |
| Test single | `uv run pytest tests/test_core.py::TestFactorial::test_zero_returns_one` |
| Coverage report (HTML) | `uv run pytest --cov-report=html && open htmlcov/index.html` |
| Security lint | `uv run bandit -c pyproject.toml -r src` |
| CVE check | `uv run pip-audit --strict` |
| Docs serve | `uv run mkdocs serve` |
| Docs build | `uv run mkdocs build --strict` |
| Build wheel | `uv build` |
| Run CLI | `uv run myproject` |

## Local hygiene with pre-commit

```bash
uv tool install pre-commit
pre-commit install
pre-commit install --hook-type commit-msg
```

After that, every `git commit` runs ruff (lint + format), mypy, bandit,
file-hygiene hooks, prettier on Markdown/YAML/JSON, shellcheck on shell
scripts, and a Conventional Commits check on the commit message itself.

Force a full sweep with `pre-commit run --all-files`.

## Commit messages

This repo uses [Conventional Commits](https://www.conventionalcommits.org/):

```
feat(core): add streaming variant of compute_stats
fix(cli): handle empty stdin without crashing
docs: clarify how dependency groups work in pyproject.toml
```

The rule set is `commitlint.config.js`; CI enforces it via
`.github/workflows/commitlint.yml`.

## Configuration

Almost every knob lives in `pyproject.toml`:

| Section | Configures |
| --- | --- |
| `[project]` | Package metadata, Python version range, runtime deps. |
| `[project.scripts]` | Console-script entry points (the `myproject` command). |
| `[build-system]` | Build backend (hatchling). |
| `[dependency-groups]` | `dev` + `docs` groups (PEP 735). Not shipped in the wheel. |
| `[tool.ruff]` | Line length, target version, src layout. |
| `[tool.ruff.lint]` | Selected rule families, ignores, per-file overrides. |
| `[tool.ruff.format]` | Quote style, indent style, docstring formatting. |
| `[tool.mypy]` | Strict mode + per-module overrides for tests. |
| `[tool.pytest.ini_options]` | Strict markers, coverage flags, hypothesis profile. |
| `[tool.coverage.*]` | Coverage source, branch coverage, fail_under threshold. |
| `[tool.bandit]` | Security scan exclusions. |

## More

- 📖 [Build the template from scratch (tutorial)](dummy_python_dev.md)
- 📦 [Polyglot dev container (separate repo)](https://github.com/your-org/polyglot_devcontainer)
- 🤝 [Contributing guide](CONTRIBUTING.md)
- 🔐 [Security policy](SECURITY.md)
- 📜 [Changelog](CHANGELOG.md)

## License

[MIT](LICENSE) — replace the copyright holder with your name.
