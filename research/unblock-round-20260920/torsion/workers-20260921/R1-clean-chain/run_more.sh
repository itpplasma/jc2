#!/bin/bash
# run_more.sh: braid monodromy + chain test for the generated generic no-fold examples (bm_words.log, chain_more.log)
cd "$(dirname "$0")"
run() { echo "### $(date -Is) sage bm_words.sage $1"; timeout 600 sage bm_words.sage "$1" "$2" "$3" 2>&1 | grep -v '^$'; }
{
run N37 "t^3+t^2+t" "45*t^7+35*t^6+21*t^5+45*t^3+45*t^2+45*t"
run N47 "t^4+t^3+t^2+t" "80*t^7+70*t^6+56*t^5+115*t^4+80*t^3+80*t^2+80*t"
run N57 "t^5+t^3+t^2+t" "150*t^7+276*t^5+105*t^4+220*t^3+150*t^2+150*t"
run N49 "t^4+t^3+t^2+t" "224*t^9+189*t^8+144*t^7+84*t^6+224*t^4+224*t^3+224*t^2+224*t"
run N58 "t^5+t^3+t^2+t" "25*t^8+20*t^6+41*t^5+10*t^4+25*t^3+25*t^2+25*t"
run N67 "t^6+t^3+t^2+t" "72*t^7+72*t^6+63*t^4+128*t^3+114*t^2+72*t"
echo "### done $(date -Is)"
} >> bm_words.log 2>&1
{
echo "### $(date -Is) chain test of Sage bases (chain.py) for the new examples"
for nm in N37 N47 N57 N49 N58 N67; do
  [ -f ${nm}_words.py ] && python3 -c "
import sys; sys.path.insert(0,'.')
import chain, freegrp as F
d = chain.load('$nm'); n = d['n']; bad = chain.bad_pieces(d)
print('$nm', '(n,s)=', (n, d['s']), 'bad clusters', chain.clusters(n, bad), 'node count', sum(1 for pc in d['pieces'] if pc['expsum']==2), 'chain index per j0:', [chain.chain_config(n, bad, j0)['index'] for j0 in range(1, n+1)])
"
done
echo "### done $(date -Is)"
} >> chain_more.log 2>&1
