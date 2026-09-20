# Polar-residual endpoint identity: scoped survivor

**Date:** 2026-09-20
**Status:** `AUTHOR-DERIVATION`, independently reviewed with scope (Luna review 179)
**Frozen base:** `93bdc78cb9b744c32ac4ec73c52b09b174a72711`

## Scope

This note records the useful part of one Astra invention pass on the fixed
degree-nine/coprime-power endpoint survivor. It is a local completion-chart
statement, not a source-global contradiction and not a JC2 proof. The chart
must not be silently identified with all of the original polynomial plane.

Put (t=W) and (z=K/t) in the completed chart. With (f(0,z)=1), the
survivor has

\[
x=t^{-2},\quad y=t^{-3}f,
\quad f^2=(1+t^4)^2+t^9z,
\]

\[
H=t^2(1+tz),\ K=tz,\ L=z^2,
\quad U=z^3f,\quad V=zf(1+tz),\quad W=tf(1+tz)^2,
\]

and direct differentiation gives

\[
dx\wedge dy=\frac{t^3}{f}\,dz\wedge dt. \tag{1}
\]

The completed ((H,K))-quotient is

\[
\mathbf C[z,t]/(t^2,tz),
\]

so its reduced endpoint is the (z)-axis with a nilpotent thickening at
(z=0). This is chart data only.

## Candidate mechanisms and controls

### Node periods (insufficient)

On (K=0), (x=t^{-2}), (y=t+t^{-3}); the nodes occur at
(t=\pm\zeta), \(\zeta^4=-1). For polynomial (P,Q), the primitive
(P\,dQ-x\,dy=dF) gives, on the two branches,

\[
\int_{-\zeta}^{\zeta}p(t)q'(t)\,dt=\frac{16}{5}\zeta^3. \tag{2}
\]

The exact control

\[
P^\dagger=L+H^3,\qquad Q^\dagger=-11(U+H^2W)
\]

has endpoint restrictions (p=t^6), (q=-11(t^9+t^5)), satisfies (2),
and has the same (c^2,c^3) initials, but

\[
J(P^\dagger,Q^\dagger)(0,0)=11.
\]

Thus node periods do not detect the Keller condition.

### Finite-depth order-four calculation

Let (h(U,V)=0) be a reduced irreducible nonconstant endpoint image, at a
generic smooth point. If

\[
h(P,Q)=t^eA(z)+O(t^{e+1}),
\]

then (1) and (J(P,Q)=1) force (e=4). More generally (h^m) gives
(e=4m), so reducedness is essential. The formal cusp lift

\[
P=z^2+a\tau^2,\qquad Q=z^3+\tfrac32az\tau^2,
\quad \tau^4=4\int_0^t\frac{\sigma^3}{f(z,\sigma)}d\sigma,
\quad a^2=-\tfrac13,
\]

has the exact wedge (1), including its rank-drop point, and realizes every
finite transverse jet in the completion. It is not an exact global Keller
pair; finite jet depth is therefore not an obstruction.

### Undivided polar-residual identities (valid local lemma)

Differentiating (h(P,Q)=t^4A(z)+O(t^5)) and using (1) gives, without
dividing by (A,p'), or (q'),

\[
4A(z)p'(z)=h_V(p(z),q(z)),\qquad
4A(z)q'(z)=-h_U(p(z),q(z)). \tag{3}
\]

These identities remain valid at zeros, collisions and cusp points. Common
critical points or zeros of (A) map into the singular image; constant
endpoint, other infinity charts and the nilpotent point require separate
cases.

If, in addition (not as a consequence of the chart),

\[
p=\alpha z^r+\cdots,quad q=\beta z^s+\cdots,
\quad (r,s)=1,
\]

and the endpoint map is birational, then the top target equation is

\[
V^r-(\beta^r/\alpha^s)U^s,
\]

and

\[
\deg A=(r-1)(s-1),\qquad
\operatorname{lc}(A)=\frac{\beta^{r-1}}{4\alpha}. \tag{4}
\]

## Exact first unsupported implication

The positive source initial terms

\[
\operatorname{in}P=\alpha c^r,
\qquad \operatorname{in}Q=\beta c^s
\]

do **not** yet imply (deg(P|_E)=r), (deg(Q|_E)=s), or endpoint
birationality. Lower-weight terms can change the endpoint restrictions, and
the chart variable (c) is not automatically the global endpoint parameter
(z). This is the first unsupported source-to-chart adapter; (4) cannot be
used globally until it is proved.

## Controls and nonclaims

The node, localized (J=1), positive-essential polynomial, automorphism,
normal-depth (P=x^ry^s-y), cusp and unibranch controls remain at their
original scopes. No trace regularity, finiteness, integral trace-dual,
completion descent, retained-curve finiteness, or surviving filling quotient
is assumed. The result neither excludes coprime powers nor constructs a
polynomial Keller counterexample.

## Finite next checks

1. Replay (1)--(4), including signs and the (h^m) reducedness split.
2. Test whether any reviewed endpoint invariant identifies (c) with (z)
   without assuming trace regularity or finiteness.
3. Check the (z=0), constant-endpoint, second-chart and branch-collision
   strata separately; a failure is a control, not a promotion.

**Verdict:** `NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE`.
