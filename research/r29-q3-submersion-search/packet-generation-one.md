# Mutation packet: q=3 submersion search, generation 1

## Objective
Propose source polynomials with NO affine critical points.
Score is L = dim C[x,y]/(P_x,P_y), computed exactly by Groebner basis.
L = 24 is the reference sample. L = 0 is the goal. Lower is better.

## Construction (fixed, do not change)
A0(u) = (u - p)^2 * (u^4 + q3 u^3 + q2 u^2 + q1 u + q0)
B(u)  = b0 + b1 u + b2 u^2
D(u)  = d0 - b2 u
P is then built from A0, B, D by a fixed normalization you do not control.

## Hard constraints
- all values are exact rationals, written as strings ("0", "-3", "5/2")
- lam = b1 + d0 must be NONZERO (this is the q=3 residual class)
- keep numbers small: numerators and denominators |.| <= 12

## Your output
A JSON list of exactly 30 objects, each:
{"p": "..", "quartic": ["q3","q2","q1","q0"], "b": ["b0","b1","b2"],
 "c": ["c0","c1","c2"], "d0": ".."}

## Known results so far
- p=0, quartic=[0,0,0,1], b=[0,1,0], c=[0,0,0], d0=0  ->  L = 22
- the squarefree reference sample                     ->  L = 24

## Strategy guidance
Favour STRUCTURAL variety over coefficient jitter: vary where the repeated
root p sits, whether the quartic shares a root with it (higher multiplicity),
whether the quartic is itself a square or has rational roots, and the
support pattern of b and c (which entries are zero). Include a few candidates
with p nonzero, a few where the quartic vanishes at p, and a few with
b2 and c2 nonzero. Do not submit 30 near-copies.
