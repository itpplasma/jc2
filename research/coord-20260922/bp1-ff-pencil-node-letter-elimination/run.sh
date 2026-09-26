#!/bin/bash
# usage: run.sh CURVE   (curve file in ../existential-generation)
cd "$(dirname "$0")"
EG=../existential-generation
echo "== $1"
printf 'Read("%s/%s.g"); Read("frame.g"); r := FindFrames(); for x in r do Print(x, "\\n"); od; QUIT;\n' $EG $1 > /tmp/claude-1000/nle_$1.g
timeout 120 gap -q -o 4g /tmp/claude-1000/nle_$1.g
