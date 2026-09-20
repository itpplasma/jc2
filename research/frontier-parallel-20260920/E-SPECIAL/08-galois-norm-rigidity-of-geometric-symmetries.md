# E-SPECIAL 08: Galois norm rigidity removes the geometric-unit obstacle

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. No CAS,
gate, Lean, or independent-review execution is claimed.

Continuation initial main: `bd97494aaccfab5645367f86e6c9a0bdb5bde9fa`.
Dependency/pre-write refresh: `c2bdd91c038a0a81217bdcf61964f220e7a54ca4`.
The fresh scoped review `07-luna-review-centroid.md` and concurrent
E-GENERIC/04--05 were read. They do not prove geometric symmetry existence.
This note neither overwrites those files nor promotes any shared graph node.

## 0. New object and precise claim

The reviewed note 06 handles automorphisms defined over k=C(P). Its scalar
coframe argument uses O(U)^*=k^*, which does NOT imply that geometric units
are constant after extending k. That prevents a direct copy of the argument
for a symmetry defined only over an algebraic extension.

Here the replacement is a Galois norm of a differential ratio, combined with
a positive-definite norm on the INTEGER coefficient vector of a boundary
divisor. It forces individual divisor invariance, not merely invariance of an
average. No ordering, positivity, or complex absolute value of function-field
coefficients is used.

**Theorem GDR (geometric divisor rigidity).** Let k be a characteristic-zero
field, C/k a smooth projective geometrically integral curve, S a finite
reduced k-divisor, and U=C minus S. Assume O(U)^*=k^*. Let D be a k-rational
integral divisor supported on S. If a geometric automorphism sigma of
(C,S) satisfies sigma^*D linearly equivalent to D, then sigma^*D=D as actual
divisors.

**Corollary GDC (exact differential rigidity).** Suppose additionally that
q is a nonconstant element of O(U) and dq is nowhere zero on U. Then every
geometric automorphism sigma of (C,S) satisfies

    sigma^*(dq)=a_sigma dq,
    sigma^*(q)=a_sigma q+b_sigma,
    a_sigma nonzero, a_sigma,b_sigma in kbar.             (0.1)

When g(C)>=2, every sigma has finite order. If k=C(t), then a_sigma is a
complex root of unity. This corollary does NOT yet descend sigma itself to k;
that is the separate all-finite-value inertia argument pursued next.

## 1. Quantifiers and Galois setup

Choose a finite Galois extension K/k which defines sigma, splits S, and
defines a rational function f with

    div(f)=sigma^*D-D.                                  (1.1)

Such an extension exists by the hypothesis of geometric linear equivalence.
Enlarge it to contain all conjugate automorphisms when convenient. This is
an actual coefficient extension of C, not a change in the original source.
Geometric integrality ensures C_K is integral and the function-field Galois
action has fixed field k(C).

Both f and f^(-1) are regular on U_K, because their divisor is supported on
S_K. For G=Gal(K/k), let

    N(f)=product_(g in G) g(f).

This is a G-invariant unit on U_K and descends to a unit on U. Thus

    N(f) in k^*,     div(N(f))=0.                       (1.2)

Importantly, we have NOT asserted O(U_K)^*=K^*. Equation (1.2) uses only the
unit group over the ORIGINAL field k.

As D is defined over k, applying g to (1.1) gives

    div(g(f))=sigma_g^*D-D,
    sigma_g=g sigma g^(-1).

All sigma_g preserve the complete geometric set S_K. Summing and using
(1.2) proves the actual divisor identity

    sum_(g in G) sigma_g^*D = |G| D.                    (1.3)

Residue degrees are not omitted: after splitting, one closed point of degree
d contributes its d conjugate geometric points. The equation is on that
complete split divisor group and descends back afterwards.

## 2. Why averaging forces EACH conjugate to fix D

Write the coefficients of D on the finite set S_K as an integer vector v.
Each sigma_g acts by a permutation matrix P_g, hence preserves the ordinary
Euclidean norm of this integer vector. Equation (1.3) is

    sum_g P_g v=|G|v.

There is an exact sum-of-squares identity

    sum_g ||P_g v-v||^2
       =2|G| ||v||^2-2 <sum_g P_g v,v>
       =0.                                             (2.1)

Every term is a nonnegative integer. Each is therefore zero, including the
term g=identity. Thus sigma^*D=D. This proves GDR.

This argument works with negative coefficients and zero coefficients. It
would be invalid to apply positivity to residues in C(t); no such operation
occurs. The positive form is on a finite free abelian divisor group.

An equivalent extremal-coefficient proof repeatedly uses that an average of
permuted copies cannot attain the maximal coefficient at a point unless all
copies have that maximal coefficient there, and then removes those points.
Equation (2.1) is the shorter exact certificate.

## 3. Apply the theorem to the canonical DIFFERENTIAL, not just its class

Take

    D=div(dq).

It is defined over k. It is supported on S: q has no pole on U, and dq has no
zero there by hypothesis. A geometric automorphism preserves the canonical
class, and explicitly

    f=sigma^*(dq)/dq

has divisor sigma^*D-D. Theorem GDR proves its divisor is zero everywhere on
the projective curve. Hence f=a_sigma belongs to K^*, since every globally
regular invertible function on the geometrically integral projective C_K is
a scalar.

The relative differential over K now gives

    d(sigma^*q-a_sigma q)=0.

In characteristic zero its kernel in K(C) is the relative algebraic closure
of K, which is K by geometric integrality. This proves (0.1).

If sigma has order n, iterating its pullback on dq gives a_sigma^n=1.
When k=C(t), all n-th roots of unity already belong to C. Thus

    a_sigma in C^*.

When a_sigma=1, finite order also gives n b_sigma=0, so b_sigma=0.
For genus at least two finiteness of the geometric automorphism group gives
the required finite order. The proof of divisor rigidity itself did not
require that order assumption.

All q-poles are preserved with their orders because q transforms affinely.
At a finite marked ramification point the coefficient e-1 is preserved.
Unramified omitted points have coefficient zero in D, but remain in S and
are still required to be preserved by the automorphism hypothesis.

## 4. Actual Keller adapter and polynomial centroid

Let P,Q in C[x,y] satisfy J(P,Q)=1. Fix the source and legal target reduction,
with every P-c irreducible. Put

    k=C(P), B=(C[P] minus {0})^(-1) C[x,y], U=Spec B.

The irreducible-fiber UFD argument proves B^*=k^*: if f/s(P) has an inverse,
f divides a polynomial in P, so all its prime factors are the irreducible
P-c. The Keller equation gives Omega_(B/k)=B dQ. The generic curve is
geometrically integral, as in the reviewed source reduction. Therefore the
hypotheses of GDC hold for the ACTUAL generic U and q=Q.

Assume the complete nonproper locus D_F is nonempty and finite over the fixed
P. Its monic reduced equation is Delta(t,q) in C[t,q], of q-degree d>=1.
Equivalently its generic roots are the complete set of distinct finite
omitted q-values, including values of omitted unramified sheets. Define

    zeta(t)=-[q^(d-1)]Delta/d in C[t].                   (4.1)

Since sigma preserves S and the q-poles, it permutes this finite value set
by q -> a_sigma q+b_sigma. Taking its centroid gives

    b_sigma=(1-a_sigma)zeta(t),
    sigma^*q=a_sigma q+(1-a_sigma)zeta(t).               (4.2)

Thus EVERY geometric pointed symmetry, not just a k-defined one, already
has the same POLYNOMIAL target action as in reviewed note 06. Its possible
non-descent is confined to the lift in the source field, not the target
coefficients and not finite parameter poles of b_sigma.

In the high-genus branch there are at least two finite branch values of q:
otherwise the possible finite value and infinity contribute at most
2(deg(q)-1) to Riemann--Hurwitz, forcing genus zero. They are omitted by the
affine coframe. Hence the nonempty-centroid condition is automatic there
once the complete finite projection has been fixed. The D_F=empty
polynomial inverse case stays separate.

Note 07's centered coefficient invariant therefore bounds the target action
of EVERY geometric pointed symmetry. If

    Delta(t,Z+zeta)=Z^d+sum_(i=2)^d c_i(t) Z^(d-i),
    r=gcd{i:c_i not identically zero},

then a_sigma^r=1. This does not yet decide whether any nonidentity lift
exists, nor allow a field lift to ignore missing-sheet labels.

## 5. Controls, including genuinely nonconstant geometric units

### 5.1 Dropping the ORIGINAL unit condition is false

On U=G_m inside P1 over k=C(t), q=z and sigma(z)=1/z give

    div(dq)=-2[infinity],
    div(sigma^*dq)=-2[0],
    sigma^*dq/dq=-z^(-2).

The boundary is preserved and the ratio is a nonconstant unit. Here
O(U)^* is not k^*, so (1.2) is unavailable. This is an exact falsifier of
the unguarded assertion, not a counterexample to GDR.

### 5.2 The proof must allow extra units AFTER scalar extension

Take C=P1_z over k=C(t) and remove the ONE closed point z^2=t. Thus
U=P1 minus {sqrt(t),-sqrt(t)}, with infinity RETAINED. An affine presentation
is

    U=Spec k[u,v]/(v^2-u-t u^2),
    u=1/(z^2-t), v=z/(z^2-t).

A k-rational principal divisor supported on the single closed boundary point
has degree zero only if it is zero, so O(U)^*=k^*. But after adjoining
sqrt(t),

    (z-sqrt(t))/(z+sqrt(t))

is a nonconstant unit. The rational differential

    omega=dz/(z^2-t)

has coefficient -1 at both boundary points and no other zeros or poles.
The divisor-rigidity theorem correctly fixes this coefficient vector under
all boundary-preserving geometric automorphisms. This control verifies that
we have not smuggled in geometric triviality of the unit group.

Omega here is not dq for a rational q: its residues at the two boundary
points are nonzero. Therefore it tests GDR, not the exact-differential
corollary's additional hypothesis.

### 5.3 The localized E controls stay legal

For t=y^2-x^n on C[x,y,y^(-1)], the source has the extra unit y and the
unique generic lift still has its 1/t pole. For note 05's literal-Jacobian-one
cuspidal source, x is a nonconstant unit and the target functions have actual
x-denominators. Neither satisfies the original unit/source hypotheses.

Omitting an actual e=1 puncture from S invalidates the automorphism premise;
the coefficient zero in div(dq) is not permission to discard that puncture.

## 6. Scope, first remaining implication, and finite Luna obligations

The theorem closes the scalar-differential step for symmetries over ANY
finite algebraic extension of C(P). It does not yet prove that such a
symmetry commutes with the Galois action or extends to the original plane.
The next precise target is to extend (4.2) to the smooth original-source
base change and show all finite base inertia centralizes the finite symmetry
group. There is no generic-lift existence premise in GDR/GDC.

Fresh Luna should: reconstruct the norm descent to the original unit group;
check all conjugations and complete geometric-point coverage in (1.3);
independently verify (2.1); apply the argument to the actual divisor of dq,
not merely its Picard class; check the integration constant and root-of-unity
steps; verify the complete polynomial centroid, including e=1 omissions;
and replay both rational-curve controls directly from their equations.

The ingredients are basic divisor/norm theory and finite-dimensional integer
linear algebra; the proofs are supplied here rather than imported under a
new theorem name. Historical novelty is not claimed. The original source
unit/coframe and centroid dependencies are those of reviewed note 06 and
`07-luna-review-centroid.md`. No CAS or external model was asked to certify
this argument. Shared graph/literature updates belong in the later lane
integration proposal, not in this file.
