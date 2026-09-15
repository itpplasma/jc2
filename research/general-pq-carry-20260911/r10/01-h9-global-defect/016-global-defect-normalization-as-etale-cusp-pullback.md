# Global defect normalization as an étale pullback of the cusp normalization

Status: AUTHOR PROOF, unreviewed. Decision: INVENT A NEW PATH inside fallback D.
This is a global theorem for the SAME polynomial defect. It does not by itself
exclude the terminal positive contact.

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

is étale. Thus the normalization of the global defect curve has NO finite
ramification over the cusp parameter `s` at any point which remains in the
affine normalized curve.

Proof. The polynomial map

    Phi:A^2_(x,y) -> A^2_(u,v),  (x,y)|->(P,Q)           (6)

is étale because its Jacobian determinant is the unit `kappa`. Let

    nu:A^1_s -> A^2_(u,v),  s|->(s^m,mu*s^n).           (7)

Then (4) is exactly the fibre product

    C_tilde=A^2_(x,y) x_(A^2_(u,v)) A^1_s.              (8)

Étaleness is preserved by arbitrary base change, hence (5) is étale. In
particular `C_tilde` is regular and therefore normal.

The map to (3) is finite: `s` satisfies the monic equation `s^m-P=0`, and
(4) is a quotient of the resulting finite algebra. It is generically an
isomorphism on every one-dimensional component. Indeed away from `s=0` the
cusp normalization (7) is an isomorphism onto the smooth locus of
`v^m-Lambda*u^n=0`; equivalently, if `a*m+b*n=1`, then on that locus

    s = mu^(-b) P^a Q^b                                 (9)

in the function field. Every curve component meets this locus: a component
contained in `P=Q=0` would be contained in a fibre of the étale morphism
(6), but an étale morphism is quasi-finite and its fibres are zero-dimensional.

It remains only to know that (3) is reduced. Compute in the basis `dP,dQ`,
which is a basis of differentials because (1) is a unit:

    dDelta=m Q^(m-1)dQ-Lambda*n P^(n-1)dP.              (10)

Thus `dDelta=0` implies `P=Q=0`. That locus is zero-dimensional by the same
quasi-finiteness argument. If Delta had a repeated irreducible factor, its
generic divisor point would satisfy `dDelta=0`, impossible. Hence (3) is
reduced. A finite birational map from the normal curve (4) to the reduced
curve (3) is its normalization, component by component. QED.

No rational whole-contact factorization has been assumed: (4) is constructed
from the ORIGINAL global P,Q and the ONE global Delta.

## 2. Consequence for every compactified defect component

Let `X` be a connected component of `C_tilde`, with function field K_X.
Normalize `P^1_s` in K_X and complete to the corresponding smooth projective
curve `Xbar`. The induced map

    pibar:Xbar -> P^1_s                                  (11)

is finite. Since (5) is étale, every ramified point of (11) lies in the
boundary `Xbar\X`.

The image `pi(X)` is a nonempty Zariski-open subset of `A^1`: étale maps are
open and a nonconstant component map of curves is dominant. Hence

    S_X=A^1\pi(X)                                       (12)

is finite. Every finite branch value of (11) belongs to `S_X`; the only other
possible branch value is infinity. Equivalently, finite ramification of the
function-field extension is possible only at a finite cusp parameter value
which is actually OMITTED by this affine normalized component.

This isolates the exact global escape mechanism. The terminal H9 contact is a
boundary valuation with P,Q polar, hence `s` polar and its target value in
(11) is infinity. Its ramification is therefore compatible with Theorem 16.1
unless the complete marks separately rule out the necessary punctures or
infinity ramification.

## 3. Unit reformulation of omitted finite cusp values

For `a in k`, the following are equivalent on a connected affine component X:

1. `a` is omitted from `pi(X)`;
2. `s-a` has no zero on X;
3. `s-a` is a unit in `O(X)`.

The equivalence of 2 and 3 is the Nullstellensatz for the finitely generated
reduced k-algebra `O(X)`. Thus every finite branch value needed to compensate
boundary ramification appears algebraically as a NONCONSTANT UNIT of the
normalization algebra (4).

This is a sharper fallback-D target than a local contact factorization:
prove from the exact H6/U1 source marks that the relevant normalized defect
component has no such nonconstant units, or obtain a degree/ramification
contradiction after retaining them. Merely knowing constant Jacobian cannot
supply that conclusion; open curves such as `A^1\{a}` have precisely these
units.

## 4. Exact evidence boundary

Theorem 16.1 is global and all-strata: repeated terminal roots, coefficient
zero strata and both opposite-face beta cases do not enter its proof. It uses
only the original polynomial pair, nonzero constant Jacobian and the single
global defect (2).

It does NOT prove that `pi(X)=A^1`, that X is an affine line, that the compact
cover has only one point at infinity, or that terminal H9 ramification is
impossible. Those are the remaining normalization-route obligations. Claiming
any of them from étaleness alone would be false.
