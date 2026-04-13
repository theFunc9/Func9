# Contributing to Func9

## Getting Started

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

## Signal Guidelines

Each signal must:
- Accept a `Func9Snapshot` as its sole argument
- Return a `float` in `[0.0, 100.0]` — use `clamp()` from `func9.utils.normalizer`
- Handle edge cases: zero wallets, zero prev volume, zero depth
- Include at least 8 unit tests

## Commit Style

```
feat(signals): add new_signal_name
fix(engine): correct weight normalization
test(signals): add edge case for zero input
docs: update signal formula reference
```

Always include:
```
Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
```

## Branch Naming

- `feature/signal-name`
- `hotfix/issue-description`
- `chore/maintenance-task`

## Pull Requests

- All PRs must pass CI (pytest across Python 3.10–3.12)
- Signal formula must match the docstring
- At least 8 tests per new signal
