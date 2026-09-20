# D0-22: no nontrivial Galois pseudo-covering; quadratic degree is impossible

20 September 2026. **AUTHOR-PROOF / CLASSICAL-IMPORTED interface; fresh Luna
review required before graph promotion.** No unrestricted JC2 conclusion is
claimed.

Live pre-write `main`: `352103381713b0b4c948b3da3f8592cb0da292ea`.
This packet writes only the D0 lane.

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
the Jacobian Conjecture*, arXiv:1504.07179v1, section 2.5, lines corresponding
to Lemma 2.5.1 and the paragraph immediately after it.

The primary HTML text states:

- an affine pseudo-covering is called Galois when k(Y)/k(X) is Galois;
- if f:Y->X is a Galois affine pseudo-covering with group G and
  \tilde Y is the normalization of X in k(Y), then Y is open in \tilde Y,
  G acts freely on \tilde Y, and purity of branch loci implies

      \tilde Y -> X

  is finite etale and \tilde Y is smooth.

This is CLASSICAL-IMPORTED mathematics. The application below is the new
source adapter.

## 3. Universal Galois exclusion for the terminal D0 map

THEOREM GP. Let F,G in R_n satisfy {F,G}=kappa in C*. Put

    K=Frac(R_n), E=C(F,G), m=[K:E].

Then K/E is NOT Galois.

Proof. By the reviewed D0/21 interface, H:X_n->A2 is an affine
pseudo-covering and its induced function-field extension is K/E.

Assume K/E is Galois. Let Ybar be the normalization of A2 in K. By the
Miyanishi theorem quoted above,

    Ybar -> A2

is a connected finite etale morphism of degree m. Connectedness follows
because K is a field.

But over C the affine plane has trivial finite etale fundamental group. Hence
a connected finite etale cover of A2 has degree one. Thus m=1.

D0/21 already excludes m=1 by the cyclic decoder/collision argument. This is a
contradiction. Therefore K/E is non-Galois. QED.

The theorem does not use the finite-normalizer of the decoded plane map and
does not infer anything from a formal deck symmetry. It applies directly to
the terminal pseudo-covering H.

## 4. Quadratic generic degree is impossible

COROLLARY Q2. Every bracket-one pair in R_n satisfies

    m>=3.                                               (1)

Indeed D0/21 gives m>=2. Every separable quadratic extension in characteristic
zero is Galois, so m=2 contradicts Theorem GP.

Consequently the decoded polynomial plane Keller map has geometric degree

    [C(x,y):C(P,Q)] = n*m >= 3n.                       (2)

In particular, for n=2 the degree of any decoded counterexample from this
producer is at least six.

This is an actual exclusion, not a heuristic lower bound from support or
polynomial degree.

## 5. Exact degree-three group structure

Suppose m=3. Since K/E is separable and non-Galois, its normal closure has
Galois group S_3.

Thus every minimal surviving degree-three pseudo-covering has:

- a unique quadratic resolvent subfield in its normal closure;
- three conjugate degree-three sheets over the generic target;
- nontrivial transposition inertia somewhere in the finite normalization of
  the target, because an everywhere-unramified normal closure over A2 would be
  a nontrivial finite etale cover.

This last statement concerns the NORMAL CLOSURE compact/finite-normalizer
boundary, not ramification of H on X_n: H itself is etale. Any inertia is
supported entirely in the omitted boundary of the normalization.

No claim is made that the quadratic resolvent embeds as a regular
pseudo-covering source. Treating it that way would be an invalid source
adapter.

## 6. Relation to the cyclic decoder

The plane decoder supplies a cyclic Galois extension

    L=C(x,y) / K

of degree n. Theorem GP concerns K/E.

These extensions must not be conflated. In particular, the cyclic decoder
group need not preserve E=C(F,G), so L/E need not be Galois. If it did preserve
E and made L/E Galois, the usual Galois Jacobian theorem would immediately
contradict the explicit decoded collision.

Hence a surviving D0 pair necessarily breaks the decoder cyclic symmetry at
the target-field level in addition to having non-Galois K/E.

For n=2 this says the involution of L/K cannot descend to an automorphism of
the target field E through the decoded pair.

## 7. New exact terminal degree-three target

After D0/22 the first unresolved generic degree is m=3.

To close it, one needs a source-faithful obstruction to an S_3 normal closure
whose degree-three open sheet is exactly X_n and whose ramification lies only
on the omitted boundary of the finite normalization over A2.

Useful possible consumers must retain:

1. the cyclic decoder extension L/K;
2. pi_1(X_n)=Z/nZ and Pic(X_n)=Z/nZ;
3. constant units of R_n;
4. the fact H is etale/almost-surjective but nonproper;
5. S_3 inertia only on omitted divisors, never inside X_n.

A naked statement that "S_3 has a quadratic subfield" is insufficient.

## 8. Fresh-Luna obligations

1. Verify the exact Miyanishi section-2.5 statement from primary text.
2. Reconstruct why the normalization in a Galois affine pseudo-covering is
   finite etale, including the purity input.
3. Verify trivial connected finite etale covers of A2 over C.
4. Check the m=2 corollary and the degree multiplication by the decoder.
5. For m=3, keep the normal closure, degree-three field and quadratic resolvent
   distinct; do not promote the resolvent to a regular source.
6. Check the statement about inertia being boundary-supported rather than
   source ramification.

Executed: live GitHub synchronization, primary-text verification, and exact
field-theoretic reasoning. Not executed: CAS, Lean, repository gate, or
independent review.
