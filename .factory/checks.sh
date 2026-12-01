#!/usr/bin/env bash
# The factory's gate for factory-smoke-bare: the same commands CI's required `test` job runs.
# Non-interactive, writes nothing into the checkout, exit 0 only when the branch is fit to review.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
venv="$(mktemp -d)/venv"
trap 'rm -rf "$(dirname "$venv")"' EXIT
python3 -m venv "$venv"
"$venv/bin/pip" install -q pytest pytest-cov
"$venv/bin/python" -m pytest -q -p no:cacheprovider
