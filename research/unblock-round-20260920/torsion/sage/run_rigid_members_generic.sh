#!/bin/bash
# usage: run_rigid_members_generic.sh <enumeration log> <output log>: compute groups (and export presentations) of all RIGID lines
cd "$(dirname "$0")"
grep RIGID "$1" | while read -r line; do
  rs=$(echo "$line" | sed -E 's/^\(([0-9]+),([0-9]+)\).*/\1 \2/'); mus=$(echo "$line" | sed -E 's/.*crit-mults=(\[[^]]*\]).*/\1/'); Ks=$(echo "$line" | sed -E 's/.*conditions K=(\([^)]*\)).*/\1/')
  echo "=== $line"; timeout 1500 sage vertical_config_enumerator.sage $rs "$mus" "$Ks" 2>&1 | grep -v "^#" | cut -c1-220
done > "$2" 2>&1
