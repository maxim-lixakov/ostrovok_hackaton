#!/usr/bin/env bash
set -e

python -m secret_guest.db.migrations upgrade head
python -m secret_guest.db.scripts.seed_data --demo
exec python -m secret_guest.server --host 0.0.0.0 --port 8000 "$@"
