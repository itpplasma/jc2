#!/bin/bash
# run_prove.sh NAME j0 maxgam cosetlimit wrongframe LOG : coset-enumeration prover receipt
cd "$(dirname "$0")"
{ echo "### $(date -Is) gap NoFoldProve(${1}_data.g, j0=$2, maxgam=$3, cosetlimit=$4, wrongframe=$5)";
timeout 2400 gap -q <<GEOF 2>&1 | grep -v '^#I\|Syntax\|^ *F := \|^ *\^'
Read("nofold_test.g");; Read("nofold_words.g");;
r := NoFoldProve("${1}_data.g", $2, $3, $4, $5);;
Print("non-index-1 tuples: ", Filtered(r.results, x -> x.index <> 1), "\n");
GEOF
echo "### done $(date -Is)"; } > $6 2>&1
