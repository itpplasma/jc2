#!/bin/bash
cd "$(dirname "$0")"; EG=../existential-generation; echo "== $1"
printf 'Read("%s/%s.g"); Read("frame.g"); for j in [1..Length(g)] do Print(Greedy2(j), "\\n"); od; QUIT;\n' $EG $1 > /tmp/claude-1000/nle3_$1.g
timeout 120 gap -q -o 4g /tmp/claude-1000/nle3_$1.g 2>&1 | grep -v packagemanager | grep -v RootPaths
