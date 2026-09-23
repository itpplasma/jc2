# Reviewer handoff: finish the (4,10), I=1 source profile

Status: **AUTHOR-PROOF**, not IPWS. Frozen mathematical proof:
`aa72b1bfba27da712e615b65b98169a68c7541c7:research/connector-20260923/r6-prime-companion-small-gcd/proof.md`.

The new Theorem SG excludes every actual smooth one-missing-prime,
residue-one, mu=2e cap with end C_(2,a)(T(2,p)), p>=5 prime,
B_cap=a-2p+3 nonzero and gcd(e,B_cap)<=2. It includes negative B_cap
and regular A_cap=+1,-1 fillings. The proof generalizes the companion
arithmetic, not the topology by analogy: both are explicitly derived.

Theorem R410 applies it at j=11,15,17 and combines a separate literal
slope calculation at j=19,e=6 with the reviewed C410 cusp ceiling.
Together with the unchanged reviewed j=1,3,5,7,9,13 sectors, its
acceptance would close the whole (4,10), I=1 profile. The incoming
j=9 theorem was read and is not counted as new work. No global JC2
or row-8c admission is proved.

## First decisive review questions

1. Reconstruct the complete source-star and all retained-leaf degrees.
   The output sheet sums must be those of the SAME original S^3.
2. Re-derive (p+2)r=(p-2)q+E with E in {2p,p,2,2-p}; the primality
   assumption is not removable in this four-value cone list.
3. Check r<q and q!=3r as integral lemmas with no degree cutoff.
4. At G=2 retain all three cases (k,t,v)=(2,1,0),(0,2,0),(1,1,1).
   A_cap=+1,-1 is regular; do not count it as another order-two cone.
5. At j=19,e=6 verify h0=19d-9hC, N=1, L<=12, hence q=1 and r=0.
6. Match C410, I=1 entrance, all-level e<=4 and node-free scopes on the
   same complete actual divisor. Verify the inherited 1<=j<=19 bound.

A fresh reviewer should return a scoped pass or first invalid bridge.
The author has not independently reviewed this packet and has not
changed PLAN, graph, registry, or ledger. Existing authority files are
left to the coordinator after review. Other degree types and I>=2
remain outside the full R410 conclusion.

## Exact reproducibility

    timeout 120 python3 research/connector-20260923/r6-prime-companion-small-gcd/check.py > /tmp/r6-sg-output.json

Python 3 standard library only. No Sage, network, floats, or random
sampling. The checker reconstructs rational orbifold characteristics
and finite quotient-torus translations; it does not invoke the strict
ratio lemma as a filter. It found zero full arithmetic records in ten
remaining/comparison checkpoints. Positive records and out-of-scope
controls survive. summary.json contains the executed script SHA-256,
counts and full stdout SHA-256. The finite diagnostics corroborate,
but do not prove, source admission or the all-index result.

## Publication safety

Read base: 9a1d5c937df1c6ef7fab93ac37c5d21e8663d9d5.
Pre-proof refresh: 8405747c9dff3006d04e67b096a7469248a11717.
Proof commit: aa72b1bfba27da712e615b65b98169a68c7541c7.
This computation/handoff packet adds only new paths in this owned
directory, with the proof unchanged. No remote work is reset, stashed,
force-pushed, overwritten or silently promoted.
