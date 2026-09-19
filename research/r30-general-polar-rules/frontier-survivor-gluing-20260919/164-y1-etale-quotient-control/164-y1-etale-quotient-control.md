# Literal Y1 finite-cover quotient: exact source field control

20 September 2026. **EXACT-COMPUTATION-SCOPED; source-faithful control only.**
This packet supplies one new bounded field for the literal Y1 source. It does
not fill the hypothetical-Keller common record: the source pair used here is
deliberately non-Keller, and its branch divisor is not contained in its
nonproper divisor.

## Source and exact finite algebra

Use the literal source coordinates

\[
P=q=x,\qquad Q=s=xy^3+y^2-y.
\]

The source relation for the coordinate \(y\) is

\[
F(P,Q;y)=P y^3+y^2-y-Q=0.
\]

The nonproper locus of this map is the line \(P=0\): over \(P\ne0\), the
equation is monic after division by \(P\), while the previously recorded
boundary path realizes every finite \(Q\)-value over \(P=0\).

The critical-image equation is

\[
h(P,Q)=27P^2Q^2-18PQ-4P-4Q-1.
\]

Indeed,

\[
\operatorname{Disc}_y(F)=-h,
\qquad
\operatorname{Res}_y(F,F_y)=P h.
\]

Therefore on

\[
U=\operatorname{Spec}\mathbb C[P,Q,1/(P h)]
\]

the algebra

\[
\mathcal A=\mathbb C[P,Q,1/(P h)][y]/(F)
\]

is finite étale of rank three. The checker also verifies the explicit inverse
derivative identity

\[
\bigl(Ay^2+By+C\bigr)F_y\equiv h\pmod F,
\]

where

\[
A=-6P^2-2P,\quad B=9P^2Q-7P-2,\quad C=3PQ+4P+1.
\]

This is a source-faithful finite-algebra block, not a permutation record copied
from the synthetic Y4 fixture.

## Exact finite quotient

The cubic \(F\) is irreducible over \(\mathbb C(P,Q)\). One direct proof is
Gauss' lemma in \(\mathbb C(P)[Q][y]\): since \(F\) has degree one in \(Q\),
any factor independent of \(Q\) would have to divide the coefficient \(-1\)
of \(Q\), hence is a unit.

The discriminant is not a square. As a quadratic in \(Q\), the discriminant
of \(h\) is

\[
(-18P-4)^2-4(27P^2)(-4P-1)=16(3P+1)^3\ne0.
\]

Since an irreducible cubic with nonsquare discriminant has Galois group
\(S_3\), the finite étale cover over \(U\) supplies the exact transitive
quotient

\[
\rho:\pi_1(U)\twoheadrightarrow S_3
\]

in its natural degree-three action. A generic smooth meridian of \(h=0\) has
transposition inertia. This is the first exact quotient that is tied directly
to the literal source equation and its critical image.

## Scope boundary

The source pair is not Keller:

\[
J(P,Q)=3xy^2+2y-1.
\]

Moreover, the branch divisor \(h=0\) meets the target complement of the
nonproper line \(P=0\). Thus this quotient is an adapter/control for the
source-faithful finite-algebra block, not the \(\Gamma,H,H_{\rm fill}\) record
of a hypothetical Keller map. It does not assign based paths to the four
critical values, compute transported Hurwitz rows, or prove a filling
quotient.

## First unsupported bridge

The exact next global implication remains

\[
\text{actual hypothetical Keller source}
\Longrightarrow
\text{source-labelled finite algebra, branch locus contained in }D,
\text{ and based }(\Gamma,H)\text{ words}.
\]

The new quotient only shows that the finite-algebra block can be made exact
for a literal source without silently identifying it with the synthetic Y4
record. It cannot be promoted to the Keller common record until a genuine
Keller source supplies the corresponding source pair and path system.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/164-y1-etale-quotient-control/check_y1_etale_quotient_control.py
```

Expected status:

```text
PASS_EXACT_LITERAL_Y1_FINITE_ETale_S3_CONTROL_WITH_SCOPE
```

No PLAN, proof-graph, frozen-registry, or status promotion is made here.
