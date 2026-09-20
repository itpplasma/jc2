# RNS angular-critical ideal: exact identity, no independent closure

**Evidence:** `INDEPENDENT-PASS-WITH-SCOPE` for the identities and
`FAIL-WITH-SCOPE` for the proposed obstruction.  The two fresh Luna reviews
agree that the ideal equality is a tautological consequence of the Keller
identity in this sector.  Unrestricted JC2 remains open.

## Scoped setup

Let

\[
H=x^u y^v,\quad u,v>0,\quad P=H^r+U,\quad
Q=\beta H^s+V,
\]

with \(1<r<s\), \(\gcd(r,s)=1\), and \(\beta\ne0\).  Put

\[
L=u y\partial_y-vx\partial_x,\qquad
W=rV-\beta sH^{s-r}U.
\]

Assume only the literal polynomial source and \(J(P,Q)=1\); the rectangle
hypotheses are not needed for the identity below.

## Exact identity

Since \(L(H)=0\),

\[
LP=LU,\qquad LQ=LV,\qquad LW=rLV-\beta sH^{s-r}LU.
\]

For every polynomial pair,

\[
-Q_xLP+P_xLQ=uyJ(P,Q),\qquad
-Q_yLP+P_yLQ=vxJ(P,Q).
\tag{1}
\]

With \(J(P,Q)=1\), (1) puts \(x,y\) in \((LU,LV)\).  Conversely, every
application of \(L\) kills constants, so \((LU,LV)\subseteq(x,y)\).  Hence

\[
\boxed{(LU,LV)=(x,y).}
\tag{2}
\]

The polynomial change \((LU,LV)\mapsto(LU,LW)) is invertible, with constant
diagonal coefficient \(r\), so also

\[
\boxed{(LU,LW)=(x,y).}
\tag{3}
\]

For example, certificates for (3) are

\[
ruy=(-rQ_x+\beta sH^{s-r}P_x)LU+P_xLW,
\]
\[
rvx=(-rQ_y+\beta sH^{s-r}P_y)LU+P_yLW.
\]

At the origin, \(J(U,V)(0)=1\), and the linear parts of \(LU,LV\) have
determinant \(-uv\ne0\).  Thus the origin is reduced; (2) has no hidden
zero-dimensional multiplicity issue.

## Why this is not a new RNS obstruction

The same calculation applies to every Keller pair in this monomial-centered
sector, independently of the coupled recurrence, the Hamiltonian image
sieve, or the literal rectangles.  It therefore does not force a non-origin
angular-critical point, a generator transition, or a support-lattice defect.

The binomial survivor supplied by the Astra packet illustrates the boundary.
For

\[
N=\lfloor s/r\rfloor,\quad \gamma=s-rN,
\quad U=x,
\]

and

\[
V=y+\beta\sum_{k=1}^N {s/r\choose k}H^{s-rk}x^k,
\]

the pair satisfies (2)--(3) and the weak image condition
\(1-J(U,V)\in J(H,\mathbb C[x,y])\), but

\[
J(P,Q)=1+ru\left(x^{ru-1}y^{rv}
-x^{u\gamma+N}y^{v\gamma-1}\right)\ne1.
\]

Thus the ideal test does not see the terminal coupled-row defect.

The translated full-support control from the Astra packet is deliberately
non-Keller.  For \(X=x+1,Y=y+1\),

\[
P=X^2Y^4+X,\qquad
Q=-\tfrac23X^3Y^6-X^2Y^2+Y,
\]

one has \(J(P,Q)=1+2XY^4-2X^2Y\), while the prescribed center remains
\(H=xy^2\).  Its angular equations have finite non-origin common zeros.  This
shows only that dropping the Keller identity breaks (2), not that the
identity supplies the missing RNS closure.

Localized Keller controls can satisfy the differential identities while the
source origin is absent or the ideal becomes a unit ideal.  Automorphisms
satisfy (2) and have no proper-power survivor.  No local node, cusp, trace,
or anonymous cover supplies the missing implication.

## First unsupported implication

\[
\boxed{
\text{The full coupled RNS rows force a non-origin zero of }(LU,LW),
\text{ or a legal polynomial transition preserving (3) and decreasing a rank.}
}
\]

Neither alternative follows from (1)--(3).  The angular ideal is conserved,
not decreasing.  Any future use must add a genuinely new recurrence invariant,
source adapter, or support theorem; this note does not promote one.

## Finite follow-up checks

1. Replay certificates (1)--(3) for both orientations \(r<s\) and \(r>s\).
2. Replay the displayed binomial survivor and its nonconstant Jacobian.
3. Verify that the translated control uses the original, not translated,
   monomial center.

**Nonclaims:** no RNS residual exclusion, no proper-power descent, no source
counterexample, and no JC2 conclusion.
