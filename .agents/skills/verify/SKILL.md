---
name: verify
description: "How to prove a change in factory-smoke-bare: toolchain setup, the testing types this repo supports, the exact commands, and where evidence goes. Use before proving any Done when line here."
---

# Verify factory-smoke-bare

A single-module Python library (`greet.py`) with pytest tests in `tests/`. CI (`.github/workflows/ci.yml`, required check `test`) runs Python 3.12, `pip install pytest pytest-cov`, then `python -m pytest -q`.

## Setup on a fresh machine

```bash
python3 -m venv .venv            # ignored by .gitignore; coverage_diff.py picks up .venv/bin/python
.venv/bin/pip install pytest pytest-cov
export PYTHONDONTWRITEBYTECODE=1 # keeps __pycache__ out of the tree
```

## Testing types

| Type | Supported | How |
|---|---|---|
| Unit | yes | `.venv/bin/python -m pytest -q tests/<file>::<test>` |
| Integration, local stack, browser UI, mobile UI, e2e, eval | no | Nothing here has a service, a screen or a model. |

## Evidence

One bundle per Done when line, made with the factory's `evidence.py new` from outside the checkout:

```bash
python3 <factory>/scripts/evidence.py new /tmp/evidence/AC-1-<sha7>-api-after --ac AC-1 --kind unit --platform api --label after -- .venv/bin/python -m pytest -q tests/test_greet.py::<test>
```

Commit bundles to the orphan branch `factory-evidence/<issue id>` and link them at that commit. Validate with `evidence.py check <bundles> --commit <head>`.

## Gate

`.factory/checks.sh` runs the same commands as CI's `test` job in a throwaway virtualenv.
