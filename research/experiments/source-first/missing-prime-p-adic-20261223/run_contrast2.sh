#!/bin/sh
# one process per case, each with an overall wall-clock limit of 300 s
grep -v '^#' cases_contrast2.txt | grep -v '^$' | while read name e M N FM GN mP mQ p; do
  timeout 300 sage toplocal1.sage $name $e $M $N "$FM" "$GN" $mP $mQ $p 60 8 100 2>&1 | grep -v '^$' | tail -2
  echo "-- end $name e=$e p=$p"
done
