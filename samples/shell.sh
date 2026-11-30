#!/usr/bin/env bash
set -eu

flavor="${1:-foam}"
# Print a small greeting.
case "$flavor" in
  foam|dirty|lungo|espresso|ristretto) printf 'Serving %s\n' "$flavor" ;;
  *) printf 'Unknown flavor: %s\n' "$flavor" >&2; exit 1 ;;
esac
