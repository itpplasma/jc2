# Luna Max review — smooth-family global mate obstruction

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
smooth-family rational-time/descent candidate and checker. It does not edit
`PLAN.md`, `docs/proof-graph.yaml`, or any authoritative status.

## Frozen packet

Reviewed base:

```text
5885191d5d17ea38521787f22bc53e772159ec21
```

Input hashes:

```text
7f91497f41864fc5665642f20f4d9466f8a7db38dd3acfa725a78d4aa79a929c  smooth-family-global-mate-obstruction-20260919.md
d9d502ad87fd72418aaf570139d061edc526d9e72aceae54d974e0e0aa7cdab3  check_global_mate_descent_family.py
```

## Replay

```text
python3 research/r30-general-polar-rules/check_global_mate_descent_family.py
PASS smooth-family local/global mate controls; author proof review pending
```

The checker covers 11 smooth-family/chart/primary controls, 70 finite
Laurent-ODE systems, and 7 exact resonant primitives with source Jacobian and
component-pole checks. These are regressions; the all-(n,b,d) statements are
supported by the algebra below.

## 1. Source family, support, and smoothness

For (n,b\ge1), (d\ne0), set

\[
 W=xy^b-1,\qquad H=y^{n+1}W,\qquad P=H^2+2dyW.
\]

Expansion gives

\[
 P=x^2y^{2n+2b+2}-2xy^{2n+b+2}+y^{2n+2}
   +2dxy^{b+1}-2dy.
\]

Thus (M=2), (N=2(n+b+1)), and (D=N+2), with corner coefficient
one and no hidden support/degree term. At (y=0), (P_y=-2d). For
(y\ne0), (P_x=0) gives

\[
 x_c=y^{-b}-dy^{-b-2n-1},qquad
 P(x_c,y)=-d^2y^{-2n},qquad
 P_y(x_c,y)=2nd^2y^{-2n-1}\ne0.
\]

The last equality is differentiation of the critical value along the
critical section. Hence the affine gradient ideal is the unit ideal for every
allowed parameter, not merely on the checker slices. All divisions used here
are by (y\ne0), (n\ne0), or (d\ne0), exactly as stated.

## 2. Exact chart and local resonance

Put (V=H+dy^{-n}). Direct expansion gives

\[
 P=V^2-d^2y^{-2n}.
\]

The chart

\[
 y=t^{-1},\qquad
 x=t^b-dt^{b+2n+1}+t^{b+n+1}V
\]

has (V) as the displayed bracket, and therefore

\[
 \widehat P=V^2-d^2t^{2n},qquad
 J_{(t,V)}(x,y)=t^{b+n-1}.
\]

It is a rational/formal source chart, not a polynomial automorphism. A
polynomial source mate pulls back to the Laurent ring C[[t,V]][1/t], and the
chain rule gives the resonance RHS (kappa t^{b+n-1}). The reviewed
terminal lemma applies with (r=2), terminal exponent (2n), and
(h=b+n-1\ge0); it forces (2n\mid b+n). Equivalently,

\[
 b=(2j+1)n,qquad j\ge0.
\]

This correctly excludes every nonresonant member independently of mate
degree. The finite-power Laurent pullback is available for an original
polynomial (Q(x,y)), so no unproved rational-source lifting is used here.

## 3. Generic-fiber field and rational-time classification

Let p be transcendental over C and define

\[
 z=y^{2n+1}W+d.
\]

Then

\[
 z^2=d^2+p y^{2n},
 x=\frac{z-d+y^{2n+1}}{y^{2n+b+1}}.
\]

Thus the source function field is (L=K(y,z)), (K=\mathbb C(p)), with
the displayed quadratic relation. The polynomial (d^2+p y^{2n}) has simple
nonzero roots over an algebraic closure of (K), so it is not a square in
(K(y)); (1,z) is a valid basis and the extension is genuinely quadratic.

Since delta=J(P,-) has delta(y)=2 z y^(b+1), the equation delta(R)=1 is
equivalent to

\[
 dR=\frac{dy}{2zy^{b+1}}.
\]

Writing (R=A(y)+zC(y)) and separating the two basis components gives
(A'=0) and

\[
 (d^2+p y^{2n})C'+np y^{2n-1}C=\frac1{2y^{b+1}}.       \tag{1}
\]

The pole/localization argument is sound. At any finite nonzero root
alpha of d^2+p y^(2n), a pole C ~ c(y-alpha)^(-m) has
leading coefficient

\[
 (\tfrac12-m)(d^2+p y^{2n})'(\alpha)c,
\]

which is nonzero for every integer (m\ge1). Since (y=0) is not a root,
the only possible finite pole is at zero; a rational function with no other
finite poles is a Laurent polynomial. The Laurent operator is

\[
 y^j\longmapsto d^2 j y^{j-1}+p(j+n)y^{j+2n-1}.         \tag{2}
\]

The lowest exponent must be (-b) to produce the RHS pole, while the highest
must be (-n) so its second coefficient vanishes. The chain advances by
(2n), and all coefficients before the endpoint are nonzero. Hence a finite
chain exists exactly when

\[
 -n=-b+2nj,qquad b=(2j+1)n.
\]

Other residue classes would be finite homogeneous chains; their lowest and
highest endpoint conditions are incompatible. This proves the stated
rational exactness classification. The same homogeneous calculation (or
the valuation of ((d^2+p y^{2n})C^2\in K) at a simple root) shows that the
constant field of delta is exactly K=C(P); no extra source
constant is being assumed in the descent step.

## 4. Resonant primitives and global polynomial descent

For (b=(2j+1)n), the displayed finite sum in the candidate is the integral
of ((V^2-P)^j) at fixed (P). Since

\[
 V^2-P=d^2t^{2n},qquad
 P_t\big|_V=-2nd^2t^{2n-1},
\]

its derivative gives (J_{(t,V)}(P,R_j)=t^{2n(j+1)-1}). This equals
(t^{b+n-1}=J_{(t,V)}(x,y)), so (J_{(x,y)}(P,R_j)=1). The denominator
(2n,d^{2j+2}(2i+1)) is invertible in characteristic zero with (n\ge1),
(d\ne0). Thus sufficiency and the rational primitive formulas are exact.

The zero fiber factors as

\[
 P=yW\bigl(y^{2n+1}W+2d\bigr).
\]

The three factors are distinct primitive linear polynomials in (x), pairwise
disjoint, and the fiber is reduced. The resonant (R_j) has a nonzero pole

\[
 -\frac1{2n(2j+1)d}\,y^{-b}
\]

at the generic point of (y=0), while it is regular at the generic points of
the other two components because (y) is a unit there. If a polynomial mate
Q existed, R_j-Q would be a delta-constant, hence rho(P) with rho in C(P).
Cancellation of the pole on y=0 requires a pole of rho at P=0, but that
creates a pole of the same
order on both other reduced zero-fiber components. This contradicts their
regularity. The argument is componentwise at generic points, so intersections
at infinity cannot affect it. Nonzero constant Jacobian values reduce to one
by rescaling (Q).

## 5. Polar/capacity control and scope

The candidate's direct homogenization gives

\[
 \operatorname{Res}_X(F,G)=8nd^2\sigma^{D+2n},
 \qquad I_{\rm primary}=D+2n,
\]

and the rectangular properness identity gives

\[
 B_{\rm extra}=2n+4b+3.
\]

These statements are consistent with the empty affine gradient locus and the
two coordinate infinity points. The candidate correctly warns that the
canonical formula (M(D-k-1)-b) agrees with this primary order only on the
subfamily (b=2n); it does not silently extend that formula to all (b).

## Verdict and first unsupported bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: all-n,b,d source algebra; support/degree and smoothness;
  rational chart/Jacobian; reviewed local resonance application; generic
  quadratic field identification; Laurent pole exclusion and endpoint chain;
  resonant rational primitives; three-component polynomial descent; and the
  primary/capacity controls.
FIRST BAD BRIDGE: none inside the displayed family theorem. The first
  unsupported implication is promotion from this exact family to arbitrary
  RNS sources, the full resonant canonical-kernel family, or JC2. The local
  resonance lemma itself is used only at its reviewed formal scope.
CONDITIONAL SUFFIX THAT SURVIVES: every nonresonant member is locally
  excluded from polynomial mates; every resonant member has an explicit
  rational primitive but is excluded globally by the reduced zero-fiber
  principal-part obstruction.
UNNECESSARY DEPENDENCIES: the finite checker is regression evidence only;
  the all-parameter classification follows from the Laurent operator and the
  componentwise pole argument. The cited R28 framework is contextual rather
  than needed for the displayed family proof.
NON-CLAIMS: no arbitrary-source bridge, no closure of the general resonant
  canonical family, no Keller counterexample, and no JC2 conclusion.
REOPENING CONDITION: prove a source-faithful reduction to this family or
  supply independent controls for the arbitrary/resonant source sectors.
```
