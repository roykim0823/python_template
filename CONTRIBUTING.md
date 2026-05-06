# Contributing

Thanks for your interest! This template aims to make new Python projects
start with safe, modern defaults — every change should move that goal
forward without making the template harder to consume.

## Quick start

```bash
# 1. Install uv (https://docs.astral.sh/uv/) and Python 3.12+
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Sync dev + docs dependencies into a virtualenv
uv sync --all-groups

# 3. Run the quality gate
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
```

Or — easier — install pre-commit and let it run on every commit:

```bash
uv tool install pre-commit
pre-commit install
pre-commit install --hook-type commit-msg
```

See [`.pre-commit-config.yaml`](.pre-commit-config.yaml) for the hooks
that get run.

## Commit messages

This repo uses [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>[optional scope]: <description>

[optional body]
[optional footer]
```

Common types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`,
`build`, `perf`. Examples:

```
feat(core): add streaming variant of compute_stats
fix(cli): handle empty stdin without crashing
docs: clarify how dependency groups work in pyproject.toml
```

`commitlint` (run in CI via `.github/workflows/commitlint.yml`) will fail
on non-conforming PR titles.

## Pull request checklist

- [ ] Tests added or updated (`tests/test_*.py`).
- [ ] `uv run ruff check` passes (no lint regressions).
- [ ] `uv run mypy` passes (strict mode).
- [ ] `uv run pytest` passes with coverage ≥ 80 %.
- [ ] If your change is user-visible, add a line to the `Unreleased`
  section of `CHANGELOG.md`.
- [ ] If you added a public API, add or update its docstring — the docs
  site (mkdocstrings) renders straight from those.

## Reporting bugs

Please use the **Bug report** issue template. Include:

- Python version (`python --version`).
- uv version (`uv --version`).
- The full error output, in a fenced code block.

## Reporting security issues

See [`SECURITY.md`](SECURITY.md) — please do **not** open a public issue
for security vulnerabilities.

## Code of conduct

Participation in this project is governed by the
[Code of Conduct](CODE_OF_CONDUCT.md).
