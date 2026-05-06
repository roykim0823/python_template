# Getting started

## Prerequisites

- Python ≥ 3.12
- [`uv`](https://docs.astral.sh/uv/) — install with:

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

## Install dependencies

```bash
uv sync --all-groups
```

This creates a project-local `.venv/`, installs the package in editable
mode, and adds the `dev` + `docs` dependency groups defined in
`pyproject.toml`.

## Run the quality gate

```bash
uv run ruff check          # lint
uv run ruff format --check # formatting
uv run mypy                # strict type check
uv run pytest              # unit + property tests with coverage
```

## Run the CLI

```bash
uv run myproject 12
# → 12! = 479001600
```

## Build the package

```bash
uv build
# Produces dist/myproject-*.whl and dist/myproject-*.tar.gz
```

## Build the docs locally

```bash
uv run mkdocs serve
# → open http://127.0.0.1:8000
```

## Local hygiene with pre-commit

```bash
uv tool install pre-commit
pre-commit install
pre-commit install --hook-type commit-msg
```

After that, every `git commit` runs ruff, mypy, bandit, prettier,
shellcheck, and a Conventional-Commits check on the message itself.
