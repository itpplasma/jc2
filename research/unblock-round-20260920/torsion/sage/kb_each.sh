#!/bin/bash
# KB decision per group with a short individual timeout (converging systems are fast)
cd "$(dirname "$0")"
while read -r n; do echo "--- $n"; timeout 240 gap -q -c "names := [ \"$n\" ];;" kb_decide.g 2>&1 | grep -v "^#I\|Syntax\|^ *comms\|^ *\^" | cut -c1-160; done < undecided_all.txt
