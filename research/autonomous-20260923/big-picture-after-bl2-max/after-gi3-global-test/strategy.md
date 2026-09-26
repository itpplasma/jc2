23 September 2026. Astra Max strategy and unreviewed calculations for the
controller. No result below is independently reviewed or promoted unless
an existing scoped review is explicitly linked. The exact base and source
hashes are in `sources.json`.

**Use exact CAS to test a global polar-curve support bound, after recording
the repair freedom in GI4–GI7.** A larger finite residue search is unlikely
to exclude this carrier: three previously unrestricted polynomial
coefficients can cancel its three new residues. The proposed global test
instead treats one entire unbounded family of original polynomial tails
and has a precise geometric falsifier. Its success would bound that
family, not establish unrestricted row8c admission.

The [GI2 review](../../row8c-second-leading-integral-low/review-luna/review.md)
now passes both the all-inverse-coefficient primitive necessity and the
second-layer equation. The
[original lower-edge filter](../../common-chart-lower-power-pole-low/review-luna/review.md)
also passes; its original-edge producer remains open. The
[frozen GI3 author packet](../../row8c-third-leading-integral-max/proof.md) gives

`v3=j/(6B)-h^2/(24B^3)`,
`GI3: 4j'(0)=[B^3]h^2`.

The corrected `h=-(B+3)/2`, `j=1` passes. No separate GI3 scoped review
is imported here. The [R6 small-G composition](../../r6-414-glemma-source-low/review-luna/review.md)
has now passed fresh Luna and was pushed at `a6901027`: actual `(4,14),I=1`
with `gcd(e,17-j)<=2`, including `(j,e)=(17,2)`, is closed. Its higher-G
residual is separate from row8c.

The following general GI4–GI7 residue-ideal diagnosis is an unreviewed
derivation for independent reconstruction. The author's separate
[exact oracle log](../../row8c-third-leading-integral-max/oracle-results.txt)
now confirms the concrete triangular repair below. That is AUTHOR-PROOF
and EXACT-COMPUTATION-SCOPED evidence, pending fresh review; I did not
duplicate the CAS run.

Use the SAME original ring `C[x,y]`, with

`t=xy`, `B=x^3y^2`, `x=B/t^2`, `y=t^3/B`,
`E: B=1+ts`, `M: s=tw`.

For clarity use `z` for the cubic normalization parameter, `z^3=B-1`,
and reserve `w` for the coordinate on M. The
[reviewed original-support and E/M conditions](../../row8c-multichart-support-low/review-luna/review.md)
give the six negative t-layers

```text
P=t^-6 a+t^-5 b+t^-4 c+t^-3 d+t^-2 e+t^-1 f+a0(B)+positive t layers,
a=B^6(B-1)^4,        b=B^3(B-1)^3 h,
c=B^2(B-1)^2 j,      d=B^2(B-1)^2 k,
e=B(B-1) l,          f=B(B-1) m,
h=-(B+3)/2,          j=1,
k,l,m,a0 in C[B].
```

Lagrange inversion provides a finite specification, not an assumed support
cutoff:

`v_n=(1/n)[T^(n-1)](a+bT+cT^2+dT^3+eT^4+fT^5+a0T^6+...)^(n/6)`.

Put `omega_n=v_n dB/B`. On `C(z)`, the deck transformation acts on this
differential by the character `zeta^(2n)`. For `n=4,5,7`, this is
nontrivial, so residues at the fixed places `z=0,infinity` vanish.
The only other possible finite poles are the three points over B=0;
their residues are scalar multiples of one another. Each n therefore
gives one scalar equation R_n. GI6 is automatic, because `v6=f/6` and
`omega6=(B-1)m dB/6` is polynomial.

With a nonzero cubic-root factor divided out, the remaining equations have
the triangular form

```text
R4 = k(0)/6 + an expression in the fixed h,j,
R5 = l(0)/6 + an expression in h,j and k mod B^3,
R7 = h(0)m'(0)/36
     + an expression in h,j,k mod B^7,l mod B^5,m(0).
```

Thus the exact residue ideal is `(R4,R5,R7)` in the fourteen coefficients
of `k mod B^7`, `l mod B^5`, `m mod B^2`. These separate jet bounds are
forced by the maximal B=0 pole orders: the terms `b^3 d`, `b^2 e`, `bf`
in v7 respectively require jets through orders 6, 4, 1. Their top
coefficients are nonzero since h(0) is nonzero. The a0 contribution to
omega7 is `a0(B) z^2 dB/6`, a polynomial differential in z; every positive
t-layer enters later. No degree of a0 or of either output has been bounded.

Since h(0)=-3/2, the coefficient of m'(0) is -1/24. First choose k(0),
then l(0), then m'(0). In particular the choices

`k=k0`, `l=l0(1-B)`, `m=m1 B`, `a0=0`

can solve all three equations. They preserve `P|M=w^2` and the E leading
quartic `s^2(s-1)^2`. The author's exact solution is
`K=29/729`, `L=15883/839808`, `mu=-69853933/2754990144` for
`k=K`, `l=L(1-B)`, `m=mu B`. Independent review should reconstruct
the higher coefficients by recursive sixth-root reversion and direct
rational z-line residues. A contradiction found only after setting k,l,m
to zero would exclude that ansatz alone.

**One next global test: the complete polar boundary for A+H(y).**

Use the following literal original polynomial, with the exact constants
above and `B=x^3y^2`:

```text
A = x^12 y^6 (B-1)^4 - x^4 y (B-1)^3(B+3)/2 + x^2(B-1)^2
    + K x^3 y(B-1)^2 - L x(B-1)^2 + mu x^5 y^3(B-1) - y.
```

The final `-y` retains the old positive layer. Consider EVERY
`H in y^2 C[y]`, without a degree bound, and `P_H=A(x,y)+H(y)` on the
original plane. These tails leave the negative
D0 layers and marked E/M leading data unchanged. Their degree is not
controlled by the local charts. A Keller mate, of any degree, nevertheless
requires P_H to have no affine critical point.

The polar equation `P_H,x=A_x=0` is fixed throughout this infinite family.
Take one irreducible component C on which y is nonconstant, normalize its
entire affine curve, and let `Cbar` be the smooth projective completion. Put
`g=A_y|C`, assumed nonzero. The proposed sufficient source-bound theorem is:

> If g has a pole at every boundary place where y is finite, set
> `M0=max(0,max_{p:ord_p(y)<0} (-ord_p(g))/(-ord_p(y)))`.
> Then existence of any polynomial Keller mate for P_H forces
> `deg H <= floor(M0)+1`.

The proof obligation is short and global. If `n=deg H'>M0`, at each
y-pole H'(y) dominates g strictly. At every other boundary place g has
a pole by hypothesis. Therefore `g+H'(y)` has a pole at every boundary
place and cannot have a zero there. Its nonzero principal divisor on the
complete curve must have an affine zero. Its image satisfies
`P_H,x=P_H,y=0`, contradicting any constant nonzero Jacobian. Affine
singularities cause no loss: a zero on the normalization maps to an actual
affine point. A polar component on which y is constant should be handled
directly before this test; it is not silently discarded.

This is a conditional complete-boundary bound, not an observed bound for
A. Its dimension-two step is that these two partial derivatives exhaust
the gradient; the same polar equation in three variables leaves another
partial derivative uncontrolled. It uses every place of one global polar curve, beyond any fixed E/M
jet. It also supplies an exact stopping rule for a later coefficient
calculation: only after the boundary hypothesis passes may one restrict
H to degree at most `floor(M0)+1`. That bound would cover all H and all
mate degrees in the specified family.

**First checkpoint and cheapest falsifier:** factor A_x and compute y and
g orders at every infinity place of each candidate component. One place
with y finite and g regular falsifies the required hypothesis on that
component. Report its exact place and orders; do not infer a bound from
only the D0/E/M places. If every component has such a place, stop this
support-bound attempt. A zero of `g+H'` at that omitted place can absorb
the divisor degree used by the argument.

One hand check makes the first checkpoint concrete. On the marked M chart,
`A=w^2+t(-2w^3+K w^2+mu w)+O(t^2)`. The polar equation there is
`t^3 A_t+(B+2)A_w=0`, so its branch through w=0 has
`w=-mu t/2+O(t^2)`. On this branch
`A_y=B^2 A_t/(t^2(B+2))=-mu^2/(6t)+O(1)` has a pole. Thus this
obvious marked end does not refute the hypothesis. This unreviewed local
check leaves the complete place census to the assigned tail-bound worker.

**Independent oracle:** compare a projective normalization and divisor
calculation with Newton–Puiseux expansions of the literal A_x factor at
each finite-y and infinite-y end, substituting directly into A_y. Preserve
exact algebraic coefficients and multiplicities. The calibration
`A=x+x^2 y` has polar curve `1+2xy=0`, with `g=x^2`; it forces every
nonlinear H(y) to create a critical point, which can also be verified by
the elementary one-variable critical equations. A resultant alone must
not merge distinct places or omit a branch going to infinity above a
finite y-value. This task does not ask the GI3 author to repeat its CAS.

The closest hostile controls are the reviewed arbitrary positive-tail
family and Briancon's critical-point-free single polynomial. The former
proves that local support does not bound degree; this test adds a complete
global polar divisor. The latter prevents turning a P-only critical-point
argument into a universal Keller theorem without checking the stated
boundary hypothesis. Mixed x-dependent positive tails alter A_x and are
outside the proposed bound. Extending it to those tails or showing that
an actual source reduces to this family is a further admission producer.

Exact CAS and historical methods can therefore help in a concrete way:
they can compute and verify this missing global boundary hypothesis.
[Orevkov's Sections 4.1–4.2](https://www.math.univ-toulouse.fr/~orevkov/jci-e.pdf)
likewise obtain support bounds from complete resolved-fibre data before
coefficient elimination. His bounded-polygon Lemma 4.2 does not bound the
present local carrier. Numerics can identify likely branches or critical
points, but the negative certificate or bound requires exact replay.
The [reviewed literature audit](../../../autonomous-20260922/closed-image-literature-low/audit.md)
also explains why an entire-function primitive or formal completion cannot
be substituted for polynomial mate termination.

Covering remains the more established source-exclusion programme after
the R6 and local-generation results. Row8c remains a serious parallel
route with two separate open producers: arbitrary original chart admission
and complete consumption of admitted charts. The reviewed common-chart
`d>=24` and same-morphism NQ `h_N>=80` remain exact scoped bounds. The
GI4–GI7 repair diagnosis lowers the priority of successive residue checks;
it does not refute a full global Jacobian attack. The proposed global test
can settle one unbounded tail direction with a clear success/failure
certificate. It gives no basis yet to forecast unrestricted row8c closure.

The [current coverage refresh](../../../final-assembly-20260921/22-coverage-refresh-20260923-loopC1.md)
adds no reviewed universal producer. Its bn1 multi-root calculation leaves
growing coefficient freedom, consistent with the GI repair above. The
proposed d=24 list has seven chart chains, all still OPEN; their missing
original-frame edge transfers cannot be replaced by a G44-shaped ansatz.
The A1-fibre/AMS route now has an explicit wrong-pole control, so a repaired
entrance must use the global Jacobian away from that fibre. The
[campaign matrix](campaign-checkpoints.md) assigns these remaining bridges
without reopening the already excluded scopes.
