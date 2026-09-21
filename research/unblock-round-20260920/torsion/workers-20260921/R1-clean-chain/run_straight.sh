#!/bin/bash
# run_straight.sh: straight-arm bases from several base points for several curves; chain test of each (straight.log)
cd "$(dirname "$0")"
run() { echo "### $(date -Is) sage straight_basis.sage $1 x0=($4,$5)"; timeout 600 sage straight_basis.sage "$1" "$2" "$3" $4 $5 2>&1 | grep -v '^$' | grep -v Traceback | tail -n 5; }
{
for x0 in "-4 3" "7 2" "1/3 1/5" "-1/4 -1/7" "50 -37" "-1/2 5"; do set -- $x0
run A1 "t^4+t^2+t" "24*t^5+20*t^3+15*t^2" $1 $2
done
for x0 in "-4 3" "1/3 1/5" "50 -37"; do set -- $x0
run T35b "t^3-3*t" "3*t^5+3*t^4-3*t^3-6*t^2-6*t" $1 $2
run E5 "t^5+t^2+t" "5*t^6+4*t^3+3*t^2" $1 $2
run N47 "t^4+t^3+t^2+t" "80*t^7+70*t^6+56*t^5+115*t^4+80*t^3+80*t^2+80*t" $1 $2
done
echo "### $(date -Is) chain test of all straight bases"
for f in *_straight_*_words.py; do nm=${f%_words.py}; python3 -c "
import sys; sys.path.insert(0,'.')
import chain
d = chain.load('$nm'); n = d['n']; bad = chain.bad_pieces(d)
print('$nm', 'x0=', d['x0'], 'bad clusters', chain.clusters(n, bad), 'chain index per j0:', [chain.chain_config(n, bad, j0)['index'] for j0 in range(1, n+1)])
"; done
echo "### done $(date -Is)"
} >> straight.log 2>&1
