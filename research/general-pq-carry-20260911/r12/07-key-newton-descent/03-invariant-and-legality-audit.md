# R12-07.3: invariant and legality audit after the centering pivot

Status: AUTHOR PROOF / negative scope controls; independent review pending.
Checker: `check_key_newton_descent.py`.

## 1. The key is not a free new coordinate

In the pure-edge terminal sector, K has leading x term eta*x^d*y^e with
d>=1, e=beta*ell>0. Then

    J(x,y+K)=1+K_y,
    J(K,y)=K_x,
    J(x,K)=K_y.

All three are nonconstant: their highest-x terms contain respectively
eta*e*x^d*y^(e-1), eta*d*x^(d-1)*y^e, eta*e*x^d*y^(e-1).
For e=1 the first and third still depend on x; for d=1 the second still
depends on y. Thus none of these substitutions is a polynomial automorphism
or a constant-Jacobian source substitution. This is an exact obstruction to
these particular key-replacement maps, not to all transformations using K.

## 2. Source and target elementary degree reduction fail at a strict rectangle

Let f have support in [0,a]x[0,b], a,b>0, with nonzero coefficient at (a,b).
For h(y) of degree k>=2,

    deg f(x+h(y),y)=k*a+b > a+b=deg f.                  (1)

Indeed a term x^i*y^j can reach degree at most k*i+j<=k*a+b; equality
comes uniquely from the corner (a,b) and the all-h contribution, which has
nonzero coefficient. For k=1 the substitution is invertible affine and
preserves total degree; constants do also. Likewise

    deg f(x,y+h(x))=a+k*b

for deg h=k>=2. Thus neither orientation of a single nonlinear source shear
lowers the degree of either member of the prepared rectangle pair.

If deg P=mS, deg Q=nS, 1<m<n, gcd(m,n)=1, then for nonconstant h of degree k,

    deg(Q-h(P))=max(nS,kmS),                            (2)

since n!=km. In particular this target shear does not lower the degree of Q.
The other target shear P-h(Q) raises the degree of P. General invertible
linear target recombination cannot lower the degree sum below (m+n)S, since
at least one new member retains degree nS and an independent one has degree
at least mS. Source affine transformations preserve each degree.

These statements do NOT rule out a composite transformation with intermediate
increases, or a different measure. They do rule out the naive claim that a
single ordinary shear must lower the prepared pair's total degree.

For a genuine Keller regression control, (P,Q)=(x,y) becomes (x+y^k,y) under
an allowed shear. With the origin adjoined to each support, the first Newton
polygon's area goes from 0 to k/2, and its y-width goes from 0 to k. The inverse
shear reverses this. Thus area and width are not automatically monotone under
legal transformations. This is not a counterexample to existence of a carefully
selected descent for hypothetical nonautomorphisms.

## 3. Peeling a centre is either no descent or a change of valuation

Write X=A(t)+z*t^R. Rewriting it as X=B(t)+w*t^R requires

    w=z+(A(t)-B(t))*t^(-R).                             (3)

If deg(A-B)<=R, then w has finite generic residue at t=infinity, related to
z by an affine translation; this describes the SAME normalized valuation.
Intrinsic values and intrinsic ramification/different data have not decreased.
If deg(A-B)>R, then w has a pole at the old divisor. Declaring w to have
finite independent residue instead selects a DIFFERENT valuation. Escape of
P,Q at the old valuation does not imply escape at the new one.

For the exact f_H in note 01, the original valuation has nu(f_H)=0 whereas
the monomial valuation of weights (-H,H) has nu_1(f_H)=-2H<0. This is an
explicit loss of the escape property upon the naive monomial truncation.
It is the complete polynomial, not just its support estimate, that exhibits
that loss.

Changing t to a ramified parameter rescales a non-normalized valuation; it
must not be recorded as a strict decrease of its normalized intrinsic data.

## 4. Intrinsic different and conductor are invariant under complete isomorphism

Let B=C[P,Q] inside L=C(x,y), and let N be its integral closure in L.
For a polynomial target automorphism, C[P',Q']=B exactly. Hence N and
Omega_(N/B) are unchanged as objects. For a polynomial source automorphism,
the induced field and ring isomorphisms carry B,N and Omega_(N/B) to their
counterparts. Integral dependence is preserved because a monic equation is
transported coefficientwise; the differential-module assertion follows
from its universal derivation presentation. Consequently local different
lengths at corresponding places, ramification and residue degrees, and
lengths of corresponding conductor quotients are preserved whenever defined.
The same is true for a lattice index under an invertible change of the entire
marked lattice pair. Counting ALL places with transported weights cannot
create a strict descent under these isomorphisms.

A selected subset of places or a changed ambient lattice may give a changing
number, but then preservation of the COMPLETE marks and source class is an
additional theorem, not a consequence of the intrinsic invariant. This does
not refute a different-exclusion theorem; it identifies what a different-
DEScent theorem would need beyond invertible coordinate changes.

## 5. Precise residual A-DESC obligation

The repaired face equation, the exact coefficient decoder and the finite
centering theorem leave the nonresonant translation-reduced terminal keys.
Note 04 goes further: it exhausts the whole low-weight target group and leaves
only degrees outside its larger explicitly stated pivot set.
A successful next step must provide simultaneously:

    actual transformation + full raw coefficient/source covariance
    + all fixed endpoint/deck/moment re-marks
    + strict decrease in a specified well-founded order
    + exclusion of EVERY minimal state.

The simple numerical controls do not refute this combined theorem, and no
counterexample to it is claimed. They expose why the proposed shortcuts do
not prove it. Universal A-DESC remains OPEN.

## Primary-source positioning

The exact repairs and limited centering theorem are proved above rather than
imported from literature. Context checked on 2026-09-16:

* Guccione, Guccione, Valqui, arXiv:1401.1784v3, abstract: Newton-shape
  restrictions and adaptation of Moh's degree reduction, not an unrestricted
  legal marked A-DESC theorem. https://arxiv.org/abs/1401.1784
* Guccione, Guccione, Horruitiner, Valqui, arXiv:2204.14178, abstract:
  degree-pair exclusions below 125 with the stated remaining (72,108) pair.
  No universal descent is imported. https://arxiv.org/abs/2204.14178
* Makar-Limanov, Serdica Math. J. 51 (2025), 299-314, publisher abstract:
  further Newton-polygon shape information. No theorem beyond the checked
  abstract is consumed. https://doi.org/10.55630/serdica.2025.51.299-314

These were HTML abstract/publisher-page checks, not claims of full-text or
PDF audits. The mathematical dependency remains the explicit proofs here.
