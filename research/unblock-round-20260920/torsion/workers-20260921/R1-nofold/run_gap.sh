#!/bin/bash
# run_gap.sh NAME MAXINDEX : runs NoFoldTest on NAME_data.g, log NAME_gap.log
cd "$(dirname "$0")"
N=$1; M=$2
n=$(grep -o 'n := [0-9]*' ${N}_data.g | grep -o '[0-9]*')
{ echo "### $(date -Is) gap NoFoldTest(${N}_data.g, $M, [1..$n])";
timeout 1500 gap -q <<GEOF 2>&1 | grep -v '^#I'
Read("nofold_test.g");;
r := NoFoldTest("${N}_data.g", $M, [1..$n]);;
Print("SUMMARY ${N}: failing (index,j0) = ", Filtered(r, x -> not x.transitive), "\n");
GEOF
echo "### done $(date -Is)"; } > ${N}_gap.log 2>&1
