# Contributing

## Development Setup

1. Create and activate a virtual environment.
2. Install the project in editable mode.
3. Run lint, tests, and build before opening a PR.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e . ruff build
ruff check src tests
PYTHONPATH=src python -m unittest discover -s tests
python -m build
```

## Pull Request Expectations

- Keep PRs focused and small.
- Add or update tests with behavior changes.
- Update README/usage docs when CLI behavior changes.
