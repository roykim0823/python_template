# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial scaffold of the Python project template.
- `pyproject.toml` with hatchling build backend, ruff/mypy/pytest/coverage
  configuration, and `dev` + `docs` dependency groups for `uv sync`.
- Sample library `src/myproject/` with `factorial(n)` and a CLI entry point.
- `tests/` with example-based pytest tests and Hypothesis property tests.
- `.pre-commit-config.yaml`: ruff, mypy, bandit, prettier, shellcheck, hygiene.
- `commitlint.config.js` + `.github/workflows/commitlint.yml` for
  Conventional Commits enforcement.
- `mkdocs.yml` + `docs/` powered by mkdocs-material + mkdocstrings.
- GitHub Actions: `ci.yml` (matrix 3.12–3.13), `docs.yml`, `codeql.yml`,
  `commitlint.yml`. Dependabot config.
- Dev container with Ubuntu 24.04 + uv-managed Python 3.13 and all dev tools.
- Community files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`,
  issue templates, PR template.
- `.editorconfig`, `.gitignore`, `.gitattributes`.
- `dummy_python_dev.md` step-by-step rebuild tutorial.
- `rename.sh` one-shot project rename script.

[Unreleased]: https://github.com/your-org/myproject/compare/HEAD
