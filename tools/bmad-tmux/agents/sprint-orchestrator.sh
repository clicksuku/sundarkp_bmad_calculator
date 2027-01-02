#!/bin/sh
root_dir="$(cd -- "$(dirname -- "$0")/.." && pwd)"
exec python3 "$root_dir/bmad/runner.py" worker --role orchestrator  "$@"
