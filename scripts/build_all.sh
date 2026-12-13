#!/usr/bin/env bash
# End-to-end rebuild. Resumable; safe to re-run.
set -euo pipefail
cd "$(dirname "$0")/.."

uv sync
uv run scripts/crawl.py --index
uv run scripts/crawl.py --pages --media --rps "${RPS:-8}" --concurrency "${CONCURRENCY:-12}"
uv run scripts/build_vault.py
uv run scripts/build_attribution.py
uv run scripts/build_epub.py
uv run scripts/verify.py

echo
echo "Done. Open this directory in Obsidian, or read exports/*.epub."
