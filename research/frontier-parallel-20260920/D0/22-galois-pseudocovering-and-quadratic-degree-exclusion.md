# D0-22: no nontrivial Galois pseudo-covering; quadratic degree is impossible

20 September 2026. **AUTHOR-PROOF / CLASSICAL-IMPORTED interface; fresh Luna
review required before graph promotion.** No unrestricted JC2 conclusion is
claimed.

Original pre-write main: `352103381713b0b4c948b3da3f8592cb0da292ea`.
Audit correction: section 6's symmetry-breaking assertion was false and is
replaced below. The proofs of GP and Q2 do not use that assertion. The
Miyanishi section-2.5 primary statement was checked again during the ed7c4
audit. No new independent review or full gate execution is asserted.

## 1. Exact source and reviewed input

Let

    X_n=Spec R_n,
    R_n=C[u,q,r]/(q^n-u-u^2r), n>=2,

with the Poisson bracket and decoder recorded in D0/21. The independent Luna
review of D0/21 passes the following interface:

- a regular pair F,G in R_n with {F,G}=kappa in C* defines an etale morphism

      H=(F,G):X_n -> A2;

- R_n^*=C*, hence Miyanishi Lemma 2.5.1 makes H an affine pseudo-covering;
- H is nonproper;
- if m=[Frac(R_n):C(F,G)] then m>=2;
- the decoded plane map has degree n*m and the explicit decoder collision.

The present theorem strengthens only the degree statement.

## 2. Primary theorem actually used

M. Miyanishi, *Lectures on Geometry and Topology of Polynomials -- Surrounding
the Jacobian Conjecture*, arXiv:1504.07179v1, section 2.5, Lemma 2.5.1 and
the paragraph immediately after it:
https://arxiv.org/html/1504.07179v1 .

An affine pseudo-covering is an etale, almost-surjective morphism with affine
source. For a Galois affine pseudo-covering Y->X of smooth affine varieties,
the normalization of X in C(Y) is finite etale over X.

The codimension-one reason is worth keeping explicit: almost-surjectivity
supplies a retained unramified prime over every target divisor; Galois
transitivity makes all primes above that divisor unramified. Purity then
removes codimension-two branching. This is classical imported mathematics,
not a new source-forcing theorem for JC2.

## 3. Universal Galois exclusion for the terminal D0 map

**Theorem GP.** Let F,G in R_n satisfy {F,G}=kappa in C*. Put

    K=Frac(R_n), E=C(F,G), m=[K:E].

Then K/E is NOT Galois.

Proof. By D0/21, H:X_n->A2 is an affine pseudo-covering. If K/E were Galois,
the normalization Ybar of A2 in K would be a connected finite etale cover
of degree m by the primary theorem above. Connectedness follows because K
is a field. Over C, A2 has no nontrivial connected finite etale covers,
so m=1. D0/21 excludes m=1 using the cyclic decoder and its explicit plane
collision. Contradiction. QED.

The theorem concerns the actual target-map extension K/E, not a formal deck
symmetry on a chart.

## 4. Quadratic generic degree is impossible

**Corollary Q2.** Every bracket-one pair in R_n satisfies m>=3.

Indeed D0/21 gives m>=2, and a separable quadratic extension is Galois.
Thus m=2 contradicts GP. The decoded plane map consequently has degree

    [C(x,y):C(P,Q)] = n*m >= 3n.

For n=2 its degree is at least six. This is a restriction within this
constructor, not an exclusion or realization of every plane map of degree
six. Polynomial degree, this field degree, and local ramification indices
must not be identified.

## 5. Exact degree-three group structure

For m=3, the normal closure of the separable non-Galois cubic K/E has group
S_3. It has a quadratic resolvent subfield. There must be nontrivial
finite-divisor inertia in the normal closure: otherwise purity would give
a nontrivial finite etale cover of A2. The inertia is supported outside the
etale source; it is not ramification of H on X_n.

No claim promotes the quadratic resolvent to a regular pseudo-covering
source. D0/23 supplies the more precise retained/missing cubic pattern.

## 6. Correct relation to the cyclic decoder

The field tower is

    E=C(F,G) subset K=Frac(R_n) subset L=C(x,y),
    Gal(L/K)=C_n.

EVERY element of Gal(L/K) fixes K pointwise, and therefore fixes E pointwise.
There is no target-field symmetry-breaking requirement. In particular for
n=2 the decoder involution restricts to the IDENTITY on E.

What does NOT follow is that L/E is Galois. Galoisness of the upper step in
a tower does not imply normality of the composite. If L/E were Galois, the
Galois case of the plane Jacobian theorem would contradict the explicit
decoder collision. Thus a survivor needs a NONNORMAL full extension L/E,
not failure of its existing automorphisms to fix the target.

A field-theoretic control is

    L=C(z), K=C(t), t=z^2, E=C(w), w=t^3+t.

The involution z->-z fixes E. Nevertheless [L:E]=6 and L/E is not Galois:
an E-automorphism must fix the unique pole of w, so z->az+b; comparison of
z^5, z^6 and z^2 in (az+b)^6+(az+b)^2=z^6+z^2 gives b=0 and a=+/-1.
There are only two automorphisms, not six. This is a field control, not a
polynomial Keller counterexample.

For n=2,m=3 there is also a useful necessary square-class test. Let d be the
discriminant of any separable cubic primitive polynomial for K/E, taken as
a class in E*/E*^2. Since L=K(sqrt(u)), a survivor must satisfy

    [d] != [u] in K*/K*^2.

Otherwise L=K(sqrt(d)) would be the S_3 normal closure of the cubic K/E,
and hence Galois over E, giving the preceding contradiction. The class of
d is nontrivial in K because [K:E] is odd. Replacing the cubic generator
changes d by a square and does not change this test. This is a constructor
filter; it neither supplies F,G nor proves any universal JC2 statement.
The new test requires fresh independent review before reliance.

## 7. Exact terminal degree-three target

The first unresolved degree of H is m=3. The source-faithful task is to
construct or exclude a non-Galois cubic H:X_n->A2, retaining the cyclic
upper extension L/K, pi_1(X_n)=Z/nZ, Pic(X_n)=Z/nZ, constant units,
etaleness/almost-surjectivity, and the full missing boundary.

An anonymous S_3 group or the mere existence of a quadratic resolvent is
insufficient. A no-go for this constructor does not cover all plane Keller
pairs without an additional all-source theorem.

## 8. Fresh-Luna obligations

Check the Miyanishi hypotheses, retained-prime/purity argument, m=2
corollary and degree multiplication. Keep E, K, L, the cubic normal closure
and the full normal closure distinct. Verify the corrected fixed-subfield
statement and square-class filter; do not use the removed symmetry-breaking
sentence. Separate generic divisorial inertia from singular/intersection
points and source ramification.

Executed in the original packet: live GitHub synchronization and primary
text reading. Audit addition: direct field-theoretic reconstruction above.
Not asserted: CAS verification of all-degree theorems, Lean, full repository
gate, or fresh independent review of this correction.
