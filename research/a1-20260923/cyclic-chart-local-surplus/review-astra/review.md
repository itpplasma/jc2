# Independent review: cyclic-chart local surplus

23 September 2026. Fresh reviewer; no authority edits.

VERDICT: PASS WITH SCOPE (INDEPENDENT-PASS-WITH-SCOPE).
REVIEWED SCOPE: the local formula `mu(H)=g*b_z-g+1`, its actual-normalizer
application using the stated BGV/chart premises, and the complete-ledger
consequences `B>=#Sing(Y)` and `L=0 => Y smooth`.
FIRST BAD BRIDGE: none in this scope.

## Frozen evidence

Base: `7e9f1db64f242a8872d14a2663e8136d46a5027a`.
Proof SHA256: `383781ecb9ef1bcbb0fa6c4bda8346675d2860d36309441a125dff5dd7a5e6bb`.
Frozen patch SHA256: `22b8a33872b30bd549f9c9e9aa9b0a94f40a2c0568de2d2847619c6ff7183341`.
Both hashes were reproduced. The singular-chart, ADM-singular-residue, and
nori-source-continuation dependency directories had no diff against that
base when read. Origin was fetched; incoming work was not integrated.

I read the exact singular-chart author packet and its repaired scoped review,
ADM conventions, B0--B5 and C2 with their review, and the smooth polar identity
and its review. The proof-audit skill governed this review.

## Source applicability

I independently opened [BGV, arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1),
Theorem 11.2 on printed p.52, its characteristic-zero quotient argument on
p.54, and Corollary 11.4 and its proof on p.55. The corollary gives disjoint
actual affine-line boundary components and affine partial opens. The theorem
allows normal singular surfaces and supplies the cyclic base-change bundle
cover; the stabilizer, rather than the full Kummer group, supplies the local
quotient. This is quoted theorem-level evidence, not an audit of all BGV
prerequisites or a literature-registry promotion.

The actual finite normalization is affine, integral and normal and contains
the original plane openly. Thus the stated hypotheses apply. Its partial
open at each boundary component retains the same germ of the finite map.
The repaired chart review supplies the pole coordinate and faithful action;
neither must be inferred from a model surface. At the singular point the
stabilizer order is `g`, both weights are primitive, and `u=0` maps with
local degree `g`. At smooth points use the identity local chart, so `g=1`.
This avoids confusing the global boundary-cover degree with a local degree
at a nonfixed boundary point.

## Reconstruction of the decisive calculation

The quotient cover is finite as a germ, even though its selected global
chart need not be finite onto the whole partial open. Composing with the
finite normalization map gives a finite plane germ of degree `g*ell_z`.
The normal local germ has a connected generic punctured cover, whose sheets
are precisely those converging to `z`; this is ADM's orbit `O_z`. Hence
`ell_z=|O_z|`. A generic transverse branch meridian moves `f_z` disjoint
`e`-cycles, giving `j_z=(e-1)f_z` in the same orbit.

On the smooth cover the Jacobian has divisor exactly `(e-1){u=0}`.
Generic boundary etaleness preserves the tame different exponent. Away
from that axis the quotient is etale and the original Keller coframe is
nonvanishing. A holomorphic coefficient on a smooth surface cannot have an
isolated zero without a divisorial zero; thus the remaining coefficient is
a unit. The exact chart Jacobian independently supplies the same conclusion.
There is no extra quotient ramification divisor.

For a transverse target line, `H(0,c)` has order `g*f_z*m` and is nonzero.
Every punctured point of its zero curve is off the axis and is smooth by
etaleness. Every repeated factor would remain repeated at its generic point,
so `H` is reduced, with finite Milnor number. Intersection degree of the
finite plane germ gives `I(H,G)=g*ell_z`; no invariant Artin-ring length is
divided by a group order here. Consequently

```
I(H,J(H,G)) = (e-1)*g*f_z*m.
```

The polar formula works for any finite pair with reduced `H`. To check its
use independently, choose a generic source coordinate `a` and complementary
`b`. On each normalized branch of `H=0`, differentiation gives
`J(H,G)=-H_b G'/a'`. Summing orders gives
`I(H,J)=I(H,H_b)+I(H,G)-I(H,a)`.
The plane polar formula `I(H,H_b)=mu(H)+I(H,a)-1` then gives exactly the
claimed identity. Finiteness excludes a constant restriction of `G` on a
branch. The smooth case follows directly by using `H` as a coordinate.
Substitution proves `mu(H)=g*b_z-g+1`.

At a singular quotient point no nonzero invariant linear form exists, so
`H` is singular and `mu(H)>=1`; hence `b_z>=1`. At a smooth point the formula
gives `b_z=mu(H)>=0` for arbitrary local residue degree. All singular points
are missing points, and disjoint boundary components ensure each occurs
once. Away from finitely many singular target branches the local smooth
branch model has `b_z=0`. Thus the complete ADM sum is finite and gives
`B>=#Sing(Y)`. Its residue losses `c_i-t_beta=sum(f_z-1)` are nonnegative,
so zero total loss implies zero `B` and smoothness.

## Independent exact controls

A fresh rational SymPy calculation, exit 0, reproduced both Jacobians and
the involution invariance. As an independent degree oracle for ADM, factor
`P=c(u+c^3)`. On `c=0`, `Q=3u^2/8`; on `u=-c^3`, `Q=-c^6/8`.
Intersection additivity gives cover degree `2+6=8`, hence quotient degree
four. The Hessian determinant of `P` at zero is `-1`, so its Milnor number
is one; it stays one for generic transverse lines. This yields `b_z=1`.
The displayed Groebner basis was also reproduced, but is not the independent
oracle. Replacing quotient degree four by eight incorrectly gives `-3`.

For the smooth control, eliminating `u=-c^2/2` gives `Q=3c^5/8`;
`P_u=2`, so degree five and Milnor number zero follow directly. Its Jacobian
is `15u^2` and its surplus is zero. Thus the singular inequality is sharp
and does not incorrectly exclude smooth zero-loss germs.

## Boundaries

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: the numerical zero-loss singular entrance
is excluded; subsequent coprime/Stein consumers retain all their own scoped
hypotheses. Their full composition was not re-reviewed here.
UNNECESSARY DEPENDENCIES: local residue one, coprime infinity, global Kummer
degree, and global chart polynomiality are unnecessary for the local polar
calculation once the finite faithful quotient and sole critical axis are
established. BGV is used for actual-source admission, not for polar algebra.
NON-CLAIMS: no positive-loss contradiction, universal normalizer smoothness,
chart integrality, or solution of unrestricted JC2. This is specifically
plane-curve polar geometry, not a dimension-free inverse argument.
REOPENING CONDITION: a change to the faithful local quotient, sole critical
divisor, actual orbit identification, or completeness of the ledger requires
fresh review. No such defect was found in the frozen packet.
