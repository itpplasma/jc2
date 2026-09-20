# E: exact symmetry lifting, three separate tests, and frozen handoff

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
No CAS execution, repository gate, Lean verification, or independent review
is claimed for notes 05--07. This file is not a shared strategy dashboard.

Initial continuation main: `cc46c7fbacfe8883fdf34857dca2f3637542cc21`.
Dependency/instruction rereads: `d5a7c2025ce352f6c821dca47cccdfea2b12b47d`,
`eb411d67e7ce7e0c0bf0b397c77ff9cdd0d77e77`,
`7adeecd8be26ec0dbffb3954134b19a0252d75e7`, and
`cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f`.
Pre-write ref: `89c3a9d49fa1060d1477cfc09ca2fec0347f4afb`.
The most recent comparison adds only D0/10, not an E dependency. The latest
AGENTS, PLAN and research-workflow changes were read, as was the statement
of C0/E-continuation/01. That trace theorem is NOT a premise here.

## 0. What is now explicit

Note 06 proves an all-finite-value extension and inverse consumer for an
actual descended generic-fiber symmetry. It does not produce such a symmetry.
This note supplies an EXHAUSTIVE finite description of the possible
symmetries and separates their three genuinely different requirements:

    affine symmetry of the complete finite value set;
    lift to the ACTUAL finite function-field extension;
    preservation of the ACTUAL missing boundary.

Two exact controls below separate the second and third requirements. A third
control shows that even all three on a localized Jacobian-one source do not
supply the polynomial-plane hypothesis. No generic jet-vanishing or symmetry-
existence theorem is inferred from this finite description.

## 1. Exact source and centered coefficient invariant

Keep the original source hypotheses of note 06. Write

    R=C[P,Q], S=C[x,y], K=C(P,Q), L=C(x,y), mu=[L:K],
    k=C(P), B=k tensor_(C[P]) S,
    A=integral closure of R in L, X=Spec A, M=X minus Spec S.

Let the complete nonproper locus D be nonempty and finite over the FIXED P.
Its monic reduced equation is Delta(t,q), of q-degree d. Assume d>=2.
This is automatic on the intended positive-genus branch: if q had at most
one finite branch value, that value and infinity would contribute at most
2(mu-1) to Riemann--Hurwitz, forcing genus zero. Every finite branch value
is among the finite omitted values because dQ is nowhere zero on the actual
affine source. The count d is not the number of missing components or mu.

Define

    zeta(t)=-[q^(d-1)]Delta/d in C[t],
    Phi(t,Z)=Delta(t,Z+zeta(t))
            =Z^d+sum_(i=2)^d c_i(t) Z^(d-i),
    I={i : c_i is not identically zero}, r=gcd I.        (1)

I is nonempty because Phi is generically squarefree and d>=2. It consists
of indices, not of roots of coefficient polynomials. A coefficient which
vanishes at some finite parameter remains a nonzero member of this record.

**Theorem CG.** The entire group of k-affine transformations of q preserving
the complete DISTINCT finite omitted-value set is

    tau_a(t,q)=(t,a(q-zeta(t))+zeta(t)),   a^r=1.        (2)

All a are complex roots of unity. There are exactly r such transformations.

Proof. Any affine permutation q->a q+b of the finite set preserves its
centroid, giving b=(1-a)zeta. Centering reduces the condition to invariance
of the roots of Phi under Z->aZ. Since Phi is monic and squarefree over k,
this is equivalent to Phi(aZ)=a^d Phi(Z). Comparing coefficients yields

    a^i=1 for every i in I.                             (3)

Bezout's identity for the integers in I makes (3) equivalent to a^r=1.
Conversely (3) proves the polynomial identity and hence set preservation.
This also shows that a belongs to C, even if initially allowed in k*. QED.

The use of DISTINCT values in this theorem is legitimate: it is a statement
about the affine transformation of the value set. It does not discard the
multiple missing points, their conjugates, their ramification orders, or
unramified omissions. Those belong to the later source test.

This invariant differs from E-GENERIC's differential test c_i'=i a(t)c_i.
Here the finite rotation a is constant and obeys (3). No differential
compatibility follows from a nontrivial r, or conversely.

## 2. Exact lift criterion in the actual field

Choose a primitive element eta for the actual separable extension L/K and
its monic irreducible polynomial f(W) in K[W], of degree mu. The coefficient
record must certify L=K[eta]; a polynomial with the same discriminant but a
different field is not an admissible replacement.

Fix a in the group (2), and let tau_a act on coefficients of f.

**Theorem FL.** Extensions of tau_a to field automorphisms sigma:L->L are in
bijection with the roots eta' IN L of

    (tau_a f)(eta')=0.                                 (4)

The root determines sigma by sigma|K=tau_a and sigma(eta)=eta'. There are at
most mu candidates for each a. Every such extension has finite order.

Proof. Any extension must send f(eta)=0 to (4). Conversely tau_a f is
irreducible over K because tau_a is a field automorphism. A root eta' in L
therefore has degree mu over K, so K(eta')=L. The map on the primitive
presentation determined by the coefficient automorphism and eta->eta' is
then an isomorphism L->L. Different roots give different maps. Separability
gives at most mu roots. If a has order m, sigma^m fixes K and belongs to the
finite group Aut_K(L), of cardinality at most mu. Hence some positive power
of sigma^m is the identity. QED.

A root in an algebraic closure or a larger field is NOT a root in L and
provides no extension in this theorem. No base change is hidden in (4).

For a finite positive certificate write

    eta'=sum_(j=0)^(mu-1) b_j(P,Q) eta^j,  b_j in K.

Substitute in tau_a f and reduce using f. The zero remainder, together with
the primitive/irreducibility certificate, proves (4). To certify that all
candidates have been considered, factor tau_a f over the ACTUAL field L and
retain every linear factor; finding one root does not prove completeness.
No a priori bound on the degrees of the rational b_j is assumed. This is a
finite algebraic certificate contract, not a claimed bounded search receipt.

The case a=1 includes possible nontrivial deck automorphisms. Discard only
the identity root eta'=eta; do not discard all roots over the identity
target action.

## 3. Missing-sheet preservation is a separate exact test

Let I_M be the reduced ideal of the ENTIRE missing set M in A. Every field
extension sigma in Theorem FL preserves A because tau_a preserves R: apply
sigma and its inverse to monic integral equations. Thus sigma defines an
automorphism of the SAME finite normalization X, whether or not it
preserves the original source.

**Theorem ML.** This field extension preserves the original source if and
only if

    sigma(I_M)=I_M in A.                               (5)

Under the source hypotheses and d>=2, all elements of Aut_k(B) are obtained
by (1)--(5). In particular there are at most r*mu candidates before test (5).

Proof of the first assertion. Equality (5) is precisely preservation of the
closed reduced missing set by the automorphism of X. Taking its complement
gives preservation of U=Spec S, with both inverse maps regular. Conversely
an automorphism preserving U preserves its closed complement and its
reduced ideal. The assertion does not replace I_M by the target ideal of D.

For exhaustion, start with ANY sigma in Aut_k(B), without assuming finite
order. By the source-unit/coframe argument of note 06,

    sigma Q=a Q+b,    a in k*, b in k.

Its action on the full boundary gives an affine permutation of the finite
value set. Theorem CG makes it one of (2), so sigma is a field lift in
Theorem FL and consequently has finite order. Note 06's normalization,
horizontality and closure argument extends it across all finite values,
giving (5). Conversely any candidate surviving (5) is an automorphism of
the original plane fixing P, hence of B. This proves exhaustion and the
finite candidate bound. QED.

In a certified presentation of A, equality (5) can be checked by two finite
ideal-containment certificates on a finite generating set of I_M. Equally,
one may certify a permutation of ALL missing height-one prime ideals.
That alternate test uses the purity and horizontality proved in note 06;
it includes their special points by taking the whole prime-divisor closures.
Ramification indices alone cannot implement this test: a missing sheet of
index one is invisible to the branch locus.

There is no additional forgotten infinity test. The affine q transformation
preserves the pole divisor of q on the complete generic curve. The ring A
is the actual finite normalization over the AFFINE target; preserving A and
M preserves the original affine curve, whose remaining missing points at
q=infinity are already preserved by the affine q action.

By note 06, any NONIDENTITY candidate surviving all tests gives a polynomial
inverse of F, with the four identities and coordinate transport stated there.
Thus a hypothetical noninvertible high-genus Keller survivor must have no
such candidate. This is not proof that a nonidentity candidate exists.

## 4. Exact control: a value symmetry that has NO field lift

Take k=C(t), L=k(w), q=w^3(w-1), and K=k(q). The degree is four, with primitive
polynomial

    f(W)=W^4-W^3-q.

The two finite branch values are 0 and alpha=-27/256. Their set admits the
involution q->alpha-q. But the ramification profiles are different:

    q=0:      w^3(w-1),                    profile (3,1),
    q=alpha:  (w-3/4)^2*(w^2+w/2+3/16),   profile (2,1,1).

The quadratic factor has nonzero discriminant and neither root is 3/4.
A field automorphism intertwining this target involution would induce an
isomorphism of the smooth projective source curve carrying the first fiber
to the second and preserving ramification indices. The two profiles forbid
this. Consequently tau(f) has NO root in L, despite exact symmetry of the
complete branch-value set. One may take the affine source obtained by
removing the full inverse image of these two values and infinity; then
these are its complete finite omitted values as well.

This is an exact rational-curve control of (4), not a polynomial-plane Keller
example. It proves that the coefficient condition (3) cannot silently stand
in for an actual field lift.

## 5. Exact control: field lifts that fail the missing-sheet test

Take k=C(t), L=k(w), q=w^2, K=k(q), and the finite affine normalizer k[w].
Delete precisely

    M={w=0, w=1, w=i, w=-i}

from that affine curve. On the projective completion infinity is also an
actual puncture. All ramification is removed, and the complete finite omitted
VALUE set is {0,1,-1}; its equation is Delta=q(q^2-1).

The target involution q->-q preserves that value set. Both roots of the
transformed primitive polynomial W^2+q lie in L: they are i*w and -i*w.
Thus BOTH field lifts exist and have order four. Neither preserves M.
Indeed over q=1 only w=1 is missing and w=-1 is retained; over q=-1 both
w=i and w=-i are missing. A permutation of the whole missing set cannot
interchange these fibers. Explicit substitution also sends a missing point
to w=-1 under either lift.

This isolates (5) from (4). The failure occurs at UNRAMIFIED omitted points,
so a test recording only branch divisors or ramification multiplicities would
accept an invalid source lift. The control is a localized affine curve,
not a polynomial Keller plane.

## 6. Exact high-genus control: all tests on the wrong source

Use note 05's family for an EVEN integer k>=4:

    p0=u+w^2, q0=uw+(2/3)w^3,
    P=p0+q0^k, Q=q0, U={u!=0}, x=u, y=uw.

Its centered Delta has nonzero coefficient indices

    {k,2k,3k-2,3k}.

Therefore r=gcd(k,2): it is two for even k and one for odd k. In the even
case the nonidentity value symmetry q->-q lifts to

    sigma(u,w)=(u,-w),  sigma(x,y)=(x,-y),
    sigma(P)=P, sigma(Q)=-Q.

It preserves the actual missing divisor u=0 and every retained sheet.
All three symmetry tests pass on this localized source, while note 05 proves
its arbitrarily high generic genus and nonzero generic E obstruction.

There is no contradiction with note 06. The functions P,Q have genuine poles
along x=0 and are NOT a polynomial map on the original plane. The fixed line
y=0 is only a punctured line inside U, not an entire source affine line for
the one-line polynomial inverse theorem. Exact J_(x,y)=1 on U does not
repair either missing hypothesis. This control is stronger than a source
with a merely nonconstant-unit Jacobian.

## 7. Why the finite symmetry proof does NOT produce an infinitesimal lift

One tempting final shortcut is invalid: use B*=k* to claim that every
infinitesimal change of the Keller coframe must also have a scalar multiplier.
Let B_epsilon=B[epsilon]/(epsilon^2). Its units are

    B_epsilon^*={u(1+epsilon h): u in B*, h in B}.       (6)

Indeed the constant term must be a unit, and the inverse of 1+epsilon h is
1-epsilon h. Thus B*=k* does NOT imply B_epsilon^*=k[epsilon]^*.

For any k-derivation D of B, id+epsilon D is an automorphism of B_epsilon,
with inverse id-epsilon D. Taking D=Q^2 D_q gives

    Q -> Q+epsilon Q^2,
    dQ -> (1+2 epsilon Q)dQ.                           (7)

The coframe multiplier is a unit but is not a scalar over k[epsilon]. These
formulas hold on any actual generic affine curve with Omega^1=B dQ; no
special polynomial example is needed. They do not give an automorphism of
the complete pointed curve or a finite-order automorphism over k.

Consequently the argument in note 06 is a finite-symmetry consumer and cannot
be repackaged as a proof of generic jet-class vanishing. This identifies the
precise nilpotent-unit defect instead of leaving that shortcut implicit.

## 8. First remaining source gap

The old generic route still needs actual polynomial Keller source => zero
complete E jet class, equivalently the common affine-velocity equation or
the complete source-dual annihilation in E-GENERIC 01/03. The reviewed
E-SPECIAL finite-monodromy consumer closes the implication AFTER that input.

The new alternate route needs a NONIDENTITY candidate in (1)--(5). Its exact
failure criteria are now finite and separated: no suitable nonidentity
value action/deck root, no root of the transformed primitive polynomial in
the ACTUAL field, or failure to preserve the whole missing ideal. Abstract
curve symmetry, identical discriminants, local inertia and branch-set
symmetry do not bypass these tests.

No theorem here forces r>1, a nontrivial deck automorphism, or success of a
field/ideal test for an arbitrary Keller source. Hence no unrestricted red
parent is claimed closed. The source with no pointed generic symmetry and
a nonzero E class is the exact remaining class after these consumers.

## 9. Frozen commits, review scope and proposed integration

All new files are confined to research/frontier-parallel-20260920/E-SPECIAL/.
The two earlier continuation commits were remotely read back:

| file | creation commit | Git blob |
|---|---|---|
| 05-literal-jacobian-one-cuspidal-control.md | c5ae7ee234081691982b232fa9fae36a1237cb63 | 60e0b5e4e27dbcc966f885b9b47af10e6071b438 |
| 06-integral-centroid-symmetry-descent.md | 13fda125c81839cfb031f8df30d6f2e7f7dfbb5d | 28d42103af8df33f5c20e29b2cd7302632558e27 |

The exposed GitHub contents API made these actual commits directly on main.
No local git push, force push, full checkout, repository gate, CAS run, or
Lean run is claimed. New author proofs are not reviewer receipts.

The fresh review in 04-luna-finite-monodromy-review.md, blob
05e60d3432988687821f657322eb9aacd8e3d655, gives the PREVIOUS FM/GL result a
PASS WITH SCOPE. The separate 02-luna-review.md checks the earlier exact
extension-defect packet. Neither review certifies new notes 05--07.

Proposed graph/ledger additions, to be integrated by the coordinator after
fresh review rather than editing the shared dashboards here:

* AUTHOR-PROOF integral-centroid descent: finite generic pointed symmetries
  of an actual Keller source with nonempty finite-over-P D extend across
  every finite value, including rational special fibers.
* AUTHOR-PROOF symmetry inverse consumer: any nonidentity such symmetry
  yields a polynomial inverse; high-genus noninvertible survivors must be
  pointed-asymmetric over C(P).
* AUTHOR-PROOF complete finite lifting test: centered coefficient gcd,
  transformed primitive roots in L, and actual missing-ideal preservation
  exhaust the generic symmetry candidates at the stated d>=2 scope.
* AUTHOR-PROOF controls: literal-Jacobian-one high-genus localized cusp family;
  value symmetry without a field lift; field lifts without missing-sheet
  preservation; and the infinitesimal-unit defect.

The classical primary sources and their exact read-depth/applicability
records are in note 06 Section 8: Kraft--Russell, arXiv:1204.3196v1, Section 3
Lemma 2 specialized to a point and a finite cyclic group; Gwozdziewicz,
arXiv:alg-geom/9305008v1, Theorem 1.1; and Stacks 54.17 for the independent
surface-valuation lemma. Their primary theorem text was checked again before
this checkpoint; both pages of Gwozdziewicz were visually inspected. Proposed
shared literature entries must preserve these exact scopes. No new external
theorem is needed for the algebraic tests or controls in this note.

## 10. Finite Luna obligations

Rebuild notes 05 and 06 from their original formulas, not from this summary.
Then independently verify: (i) the centered coefficient group, including
identically-zero versus specially-vanishing coefficients; (ii) necessity and
sufficiency of (4) and the finite-order argument; (iii) equality (5) in A,
not an ideal in R, with all unramified omissions; (iv) the two exact profile/
missing-sheet controls; (v) the even-k high-genus involution and its genuine
Laurent poles; (vi) the dual-number-unit calculation; and (vii) the distinction
between an exhaustive finite test and a universal symmetry producer.

A successful checker replay may certify only its specified finite algebra.
The original-source identification, normalization, boundary completeness,
coframe/units theorem and classical inverse consumer still require their
written applicability checks. No status promotion is supplied by this file.
