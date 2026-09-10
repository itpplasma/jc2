# CX programme: counterexample-guided rank-two mechanism

10 September 2026. Controller: this session. Packet: prompts/final-attack-cx.md.
Workers write only inside their own lane directory here and never edit
PLAN.md or other repository files. The controller integrates and commits.

## Mechanism of the three-variable counterexample (from Tao, 21 July 2026)

F is the multiplication map (L,Q) -> LQ from Sym^1 x Sym^2 of binary forms
to Sym^3, restricted to the resultant hypersurface Res(L,Q)=1 (which
quotients the scaling symmetry (L,Q)->(lambda L, lambda^-1 Q), under which
Res scales by lambda), and then to the preimage of an affine hyperplane in
Sym^3 avoiding the origin. Non-injectivity: a cubic L1 L2 L3 has three
factorizations (L_i, L_j L_k), each normalizable to Res=1. Local injectivity:
where Res!=0 the root of L is separated from the roots of Q. The plane
analog Sym^1 x Sym^1 fails because (lambda L, lambda^-1 L') preserves Res,
so no normalization exists; in general Res(lambda L, lambda^-1 Q) scales by
lambda^(b-a), which needs a!=b, hence a+b>=3 and target dimension >=3.

Verified in this repository: det=-2; F_1=(1+xy)(z(1+xy)^2+y^2(4+3xy));
restriction to 1+xy=0 is (0,-2y,-5/y+z/y^3); three-point collision; generic
fiber 3; the field certificate t=y+1/x with g(t)=c t^3-2t^2+bt-2a=0 and
x=2/g'(t) (docs/control-normalization.md).

## Lanes

- jelonek/  : non-properness set S_F, components, fiber counts, relation to
              Disc_t(g) and {c=0}; escaping-sheet structure.
- sheets/   : the three sheets over the target plane {a=0}: the open
              immersion of V(1+xy) and the two sheets from A=0.
- family/   : the factorization family Sym^a x Sym^b, explicit change of
              variables to the printed F, escaping structure over the
              discriminant and the triple locus, and candidate universal
              ingredients I_j stated for general n.
- hilbert/  : sanctioned Hilbert-function experiment on the full coefficient
              ideal of three small two-line sectors in the centered chart.

Each lane ends with a report.md stating exactly what was computed, what was
proved, first failures, and non-claims, plus scripts and evidence hashes.
