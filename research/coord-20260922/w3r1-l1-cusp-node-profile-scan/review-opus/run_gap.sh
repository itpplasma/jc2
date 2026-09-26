#!/bin/sh
# usage: run_gap.sh NAME ; runs oracle, then GAP coset enumeration + abelian invariants + low-index counts
python3 "$(dirname "$0")/zvk_oracle.py" "$1" > "${TMPDIR:-/tmp}/$1.g" || exit 1
head -1 "${TMPDIR:-/tmp}/$1.g" | cut -c1-300
{ tail -n +2 "${TMPDIR:-/tmp}/$1.g"; cat <<'G'
G:=f/rels;;
Print("nrels ", Length(rels), " abinv ", AbelianInvariants(G), "\n");
Print("index<g1> ", Index(G, Subgroup(G,[G.1])), "\n");
Print("lowindex counts n=1..5 ", List([1..5], n->Length(LowIndexSubgroupsFpGroup(G, n))), "\n");
Print("homs onto S3,S4 (classes) ", Length(GQuotients(G, SymmetricGroup(3))), " ", Length(GQuotients(G, SymmetricGroup(4))), "\n");
QUIT;
G
} | timeout 110 gap -q
