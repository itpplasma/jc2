#!/usr/bin/env bash
# Regenerate src/generated/series_a_terms.f90 from equation (III) with fortsym
# and fail if the checked-in file differs.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd gen && fpm run gen_series_a -- "$tmp/series_a_terms.f90")
diff -u src/generated/series_a_terms.f90 "$tmp/series_a_terms.f90"
echo "src/generated/series_a_terms.f90 is up to date"
