# Global defect normalization as an étale pullback of the cusp normalization

Status: AUTHOR PROOF, unreviewed. The normalization theorem below survives
hostile review. A stronger compactification inference from an earlier version
is RETRACTED in sections 2--3.
Decision: retain this theorem as a global control; do not use it as positive-contact exclusion.

## 1. Exact normalization theorem

Let `k=C`. Let `P,Q in k[x,y]` satisfy

    J(P,Q)=kappa in k^*.                                  (1)

Fix coprime integers `1<m<n` and `Lambda in k^*`. Choose `mu in k^*` with
`mu^m=Lambda`, and put

    Delta=Q^m-Lambda*P^n.                                 (2)

Let

    C_Delta=Spec k[x,y]/(Delta),                          (3)

and define

    C_tilde=Spec k[x,y,s]/(P-s^m, Q-mu*s^n).             (4)

**Theorem 16.1.** The finite map `C_tilde -> C_Delta` obtained by forgetting
`s` is the normalization of the complete affine defect curve. Moreover

    pi:C_tilde -> A^1_s                                  (5)

is étale. Thus the normalization of the global defect curve has no
ramification over the cusp parameter at any point which remains in the affine
normalized curve.

Proof. The polynomial map

    Phi:A^2_(x,y) -> A^2_(u,v),  (x,y)|->(P,Q)           (6)

is étale because its Jacobian determinant is the unit `kappa`. Let

    nu:A^1_s -> A^2_(u,v),  s|->(s^m,mu*s^n).           (7)

Then (4) is exactly the fibre product

    C_tilde=A^2_(x,y) x_(A^2_(u,v)) A^1_s.              (8)

Étaleness is preserved by arbitrary base change, hence (5) is étale. In
particular `C_tilde` is regular and normal.

The map to (3) is finite: `s` satisfies the monic equation `s^m-P=0`. It is
generically an isomorphism on every one-dimensional component. Away from
`s=0`, the cusp normalization (7) is an isomorphism onto the smooth locus of
`v^m-Lambda*u^n=0`; equivalently, if `a*m+b*n=1`, then there

    s = mu^(-b) P^a Q^b                                 (9)

in the function field. Every curve component meets this locus: a component
contained in `P=Q=0` would lie in a fibre of the étale morphism (6), whose
fibres are zero-dimensional.

It remains to know that (3) is reduced. Since `dP,dQ` form a basis of
differentials,

    dDelta=m Q^(m-1)dQ-Lambda*n P^(n-1)dP.              (10)

Thus `dDelta=0` implies `P=Q=0`, a zero-dimensional locus. A repeated
irreducible factor of Delta would force `dDelta=0` at its generic divisor
point, impossible. Hence (3) is reduced. A finite birational map from the
normal curve (4) to the reduced curve (3) is its normalization component by
component. QED.

No rational whole-contact factorization is assumed: (4) is constructed from
the original global P,Q and the one global Delta.

## 2. Correct compactification consequence

Let X be a connected component of C_tilde and extend its nonconstant étale map
`pi:X->A^1_s` to the finite map on the smooth projective completion

    pibar:Xbar -> P^1_s.                                 (11)

Since pi is étale, every ramification POINT of (11) which lies over a finite
s-value belongs to the boundary `Xbar\X`. This is the exact conclusion.

**RETRACTED stronger inference.** An earlier version claimed that every finite
branch VALUE of (11) must be omitted by pi(X). This is false for nonproper
étale maps: a removed ramified point and a retained unramified point may lie
over the same finite target value.

Exact countercontrol (also independently found on R10-07):

    X=A^1_z \ {1,-1},
    pi(z)=z^3-3z.

The derivative is `3(z^2-1)`, so pi is étale on X. It is nevertheless
surjective: over -2 the removed double point z=1 is accompanied by the retained
simple point z=-2, and over 2 the removed double point z=-1 is accompanied by
z=2. Thus compactification ramification at a removed finite point does not
imply omission of its branch value.

Consequently neither surjectivity of pi nor absence of omitted finite values
allows one to delete finite compactification ramification without controlling
ALL points in the fibre.

## 3. Unit statement, only when omission is independently known

For a finite value a, if it is independently proved that `a notin pi(X)`, then
`s-a` has no zero on X and is a unit in O(X), and conversely. This elementary
unit equivalence remains true. Theorem 16.1 itself does NOT prove such an
omitted value exists.

## 4. Exact evidence boundary

The normalization/base-change theorem is global and all-strata. It uses only
the original polynomial pair, nonzero constant Jacobian and the single global
defect. It does not prove a finite puncture, nonproper value, irreducibility,
properness, a degree bound, or terminal-contact impossibility.

Any future compactification argument must retain complete fibres above every
finite cusp value. The marked-incidence route does this automatically and is
the active continuation.
