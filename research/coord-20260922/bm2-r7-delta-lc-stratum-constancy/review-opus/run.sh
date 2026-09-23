#!/bin/sh
# usage: run.sh tag args...   (writes tag.g and tag.log)
tag=$1; shift
timeout 110 python3 bm_own.py "$@" > $tag.g && (cat $tag.g; echo 'QUIT;') | timeout 110 gap -q > $tag.log 2>&1; head -2 $tag.g | grep '#' >> $tag.log; cat $tag.log
