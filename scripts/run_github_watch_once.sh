#!/usr/bin/env bash
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
# One-shot GitHub idea watch (commits + releases on curated repos).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
# Prefer project venv-less host Python; script only needs stdlib + optional gh.
exec python3 "$ROOT/scripts/github_idea_watch.py" "$@"
