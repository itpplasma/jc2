# Global polar removal in the irreducible-fibre frame

17 September 2026. AUTHOR-PROOF; independent review pending. No novelty claim.
This is an original-ring theorem with an explicit GLOBAL hypothesis, not a
consequence of local symplectic gluing. Predictions were committed in 00a.
Checker: `verify_reconstruction.py --section fibres`.

## 1. Exact theorem

Let A=C[x,y], K=C(x,y), and let P be nonconstant. Assume that P-c is an
irreducible polynomial for EVERY c in C; in particular these fibres are reduced.
Write delta=J(P,-), the original polynomial Hamiltonian derivation. Then

    {q in K : delta(q) in A} = A + C(P).                   (1)

Equivalently, whenever a polynomial f has a rational primitive q in the actual
field K, one can subtract a rational function of P so that the corrected
primitive is polynomial on the entire original affine plane. No smoothness of
all fibres, coordinate hypothesis on P, or Keller mate is assumed.

This does not assert that a formal or Puiseux primitive lies in K. Nor does it
assert that a polynomial mate makes (P,Q) invertible. Under an existing Keller
hypothesis its already-given polynomial Q is of course not newly produced.

## 2. Every prime pole is a vertical divisor

Suppose delta(q) is polynomial and q has pole order m>0 at the irreducible
prime f. Work in the actual DVR A_(f) and write q=f^(-m)u, with u a unit.
The polynomial derivation preserves this localization. Thus

    delta(q)=f^(-m)delta(u)-m*f^(-m-1)*u*delta(f).          (2)

If f does not divide delta(f), the second term has order -m-1 and the first
has order at least -m. The pole cannot cancel. Hence

    f divides J(P,f).                                    (3)

At the generic smooth point of the irreducible curve f=0, (3) says that the
restriction of dP to that curve is zero. A rational function with zero
differential on a complex algebraic curve is constant: otherwise it would be
a separating transcendence basis in characteristic zero. Therefore P modulo f
is a scalar c and f divides P-c. By the all-fibre irreducibility assumption,
f is associated to F=P-c.

This step uses actual affine primes, not corrected-series denominators or a
sum of conjugate residues.

## 3. Remove each complete polar part by a fibre constant

For F=P-c one has delta(F)=0. The induced derivation on

    k(F)=Frac(A/(F))

is nonzero. Indeed, a reduced irreducible polynomial F in characteristic zero
cannot divide both of its partial derivatives; hence delta cannot vanish on
both residue coordinates x,y. The field k(F) has transcendence degree one
over the algebraically closed field C. Constants of a nonzero derivation on
it are exactly C: a nonconstant invariant would make k(F) finite separable
over a field on which the derivation is zero, forcing the derivation zero.

Write q=F^(-m)u at this prime. Since delta(q)=F^(-m)delta(u) is regular, the
residue of u is annihilated by the induced derivation. It is consequently a
complex scalar b, and

    q-b/F^m

has smaller pole order at F. This subtraction introduces no poles at any
other affine prime. Repeat at this prime, then at every prime pole of q.
There are finitely many primes and finitely many orders. The result is a
rational function without any affine prime denominator. Unique factorization
in C[x,y] makes it a polynomial a0. The finite sum of subtractions is h(P),
with h in C(z). Thus q=a0+h(P), proving the forward inclusion in (1).
The reverse inclusion follows immediately from delta(h(P))=0. QED.

The argument is also local in the base values: poles over any c for which
P-c is irreducible can be removed in this way even when other fibres are
reducible. The theorem removes all poles precisely under its stated global
hypothesis.

## 4. Module consequence, with the finite-generation gap retained

The original quotient M=A/delta(A) is a C[P]-module because delta(P)=0.
Equation (1) implies

    M has no C[P]-torsion.                               (4)

Indeed if b(P)f=delta(a) with b nonzero and a,f polynomial, then
q=a/b(P) has delta(q)=f. By (1), q=a0+h(P) and f=delta(a0).

Torsion-free does NOT mean finitely generated. For example C[P,P^(-1)] is a
torsion-free rank-one C[P]-module but no finite set of elements bounds its
pole orders at P=0. It even has the natural differentiating connection.
Consequently the newly imported Friedland finite-generation reformulation on
main cannot be closed from (4). No index, conductor unit or field-degree-one
conclusion follows.

## 5. Finite algebraic primitives also descend, but formal series need not be algebraic

There is an additional exact adapter. Let E/K be a finite field extension and
extend delta to E. Characteristic zero gives a unique extension to every
algebraic separable extension. If q in E satisfies delta(q)=f in A, then

    qbar=Tr_(E/K)(q)/[E:K] in K,
    delta(qbar)=f.                                      (5)

For completeness: in a normal closure, uniqueness of the extended derivation
makes it commute with each K-embedding; differentiating the sum defining the
trace proves (5). Applying (1) to qbar produces a polynomial primitive.

This is not the old unsupported auxiliary-cover descent. It explicitly uses
an actual finite extension of the ORIGINAL field, the trace, and the new
all-irreducible-fibres hypothesis to remove every original affine denominator.
An arbitrary infinite formal primitive is not thereby algebraic; proving its
algebraicity is still a substantial missing step. The companion root-field,
coefficient-field and target-sheet extensions must still be distinguished.

## 6. Sharp actual-source controls

For every e>=1, put

    P=x+x^(e+1)*y, q=1/(e*x^e).

Then J(P,q)=1 exactly, but the zero fibre is x(1+x^e y)=0. The highest
P^(-e) polar coefficient on its two actual components is respectively

    (1/e, 0),

since P^e q=(1+x^e y)^e/e. Subtracting a function of P changes these two
coefficients by the same scalar and cannot cancel both. This is precisely
where the proof of (1) would fail without irreducibility: residue constants
on different components need not agree. It is a rational, not polynomial,
Keller control.

The exact regressions also retain:

- coordinate pencils P=x+y^3;
- non-coordinate P=x^2+y^3, with every P-c irreducible by the odd-degree
  discriminant as a quadratic in x;
- P=x+x^2y+y^4, whose all-fibre irreducibility was proved in note 01;
- q=a0+2/P+3/(P-1)^2-5/(P+2)^3, for which delta(q)=delta(a0) and all listed
  actual affine poles are removed together;
- a nonvertical denominator, for which differentiation creates the predicted
  uncancelled pole.

For P=x^2+y^3, the theorem also proves that no rational mate of nonzero
constant Jacobian exists: such a mate would descend to a polynomial one,
contradicting the actual critical point (0,0). This is a corollary of the
all-input proof, not a generic critical-point test for RNS.

## 7. Exact relevance to the terminal plan

Kaliman's theorem, at its imported scope, permits a separate JC2 strategy in
which all fibres of the first component are irreducible. In that frame (1)
removes an entire finite-affine-pole obstruction once a rational primitive is
in the original field, and (5) supplies an exact finite-cover adapter.

It does NOT allow simultaneously retaining an arbitrary minimal RNS frame;
that compatibility is still OPEN. Nor does it exclude the existing polynomial
Keller survivor, which already has a polynomial primitive. The potential new
producer is a theorem about the remaining rationality, generic-fibre periods,
or the actual nonproper curve in this frame. It cannot be replaced by another
local gluing statement or by a non-diagonal same-fibre polar vector after
irreducibility has already removed all such component choices.

Terminal verdict: OPEN.
