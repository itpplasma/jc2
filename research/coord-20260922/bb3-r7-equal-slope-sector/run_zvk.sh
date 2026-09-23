#!/bin/sh
# usage: run_zvk.sh words.g NIDX
printf 'WORDS := "%s";; NIDX := %s;; REVS := %s;;\n' "$1" "$2" "${3:-[false,true]}" > /tmp/claude-1000/zvk_hdr_$$.g
cat /tmp/claude-1000/zvk_hdr_$$.g zvk.g | timeout 120 gap -q
