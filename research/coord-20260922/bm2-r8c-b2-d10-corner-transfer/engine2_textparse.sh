#!/usr/bin/env bash
# Engine 2: independent of engine1's transcription. Parses the helpy-extracted
# text of arXiv:1708.07936v1 (sec.5 pp.24-25, sec.6 pp.26-29) with awk and
# collects the FIRST integer pair on every table row (= A0 column), then looks
# up the chart corners A0=(d/2,G-d/2).
set -euo pipefail
cd "$(dirname "$0")"
extract() {  # print A0 of each table row: rows starting with F<k> or with "(" pair
  awk '
   { line=$0; gsub(/ /,"",line) }
   line ~ /^F[0-9]+\(/ || line ~ /^\([0-9]+,[0-9]+\)\(/ {
     if (match(line, /\([0-9]+,[0-9]+\)/)) print substr(line, RSTART, RLENGTH), FILENAME }' "$@"
}
extract alg-sec5-pp24-25.txt alg-sec6-pp26-29.txt | sort | uniq -c > engine2_A0_rows.txt
echo "table rows parsed (count A0 file):"; cat engine2_A0_rows.txt
echo "total rows: $(awk '{s+=$1} END{print s}' engine2_A0_rows.txt)"
for dG in "10 18" "10 20" "10 21" "18 36" "22 44" "22 42" "22 45" "8 16"; do
  set -- $dG; d=$1; G=$2; a=$((d/2)); b=$((G-d/2))
  if grep -q "($a,$b)" engine2_A0_rows.txt; then r="PRESENT"; else r="ABSENT"; fi
  # also raw grep of the whole extracted text, any spacing
  raw=$( { grep -c -E "\(\s*$a\s*,\s*$b\s*\)" alg-sec5-pp24-25.txt alg-sec6-pp26-29.txt || true; } | awk -F: '{s+=$2} END{print s+0}')
  echo "d=$d G=$G A0=($a,$b) v11=$((a+b)) maxdeg=$((3*G)): table-A0 $r; raw text occurrences=$raw"
done
