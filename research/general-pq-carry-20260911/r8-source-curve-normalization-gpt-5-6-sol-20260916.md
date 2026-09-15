# R8 Fitting continuation: normalization of every one-dimensional `bc != 0` component

**AUTHOR PROOF**, unreviewed. This strengthens the source-image compression
checkpoint but does not prove B16. Here `c` is the miner/source variable
`mu_3=q(0)`, not the Route-B jet variable and not the R5 notation
`c=[y^2]A`.

Branch: `worker/r8-resj-ten-generator-fitting-support-gpt-5-6-sol-20260916`.
Input: source-image compression theorem at `494b876a2a531cac0e9dd0eeea1b018f9a757ef2`.

    TERMINAL CLAIM: b in radical(I_d), d>=10, both roots.
    ESTABLISHED: A_d is finite over the source image K[b,c]; every
      b-nonzero source contraction is dominant, (c), or
      (b^d-alpha*c^(2d-1)).
    FIRST GAP: exclude the resulting weighted orbit constants from the
      actual residual equations; normalization itself gives no emptiness.
    FALSIFIER: a one-dimensional graded domain with both b,c nonzero whose
      normalization has grading step >1 or degree-zero fraction field >k.
    FORBIDDEN: normalization is equality of the original component ring;
      a weighted orbit is automatically impossible; finite cover is flat.
    CHECK: the proof is semigroup/graded-field algebra; the companion
      source checker already verifies gcd(d,2d-1)=1 and the binomial lattice.

Work over an algebraically closed characteristic-zero field k after choosing
one leading-root factor. Let A be a finitely generated positively graded
k-domain, A_0=k, dim A=1. Put

    Gamma={n in Z : Frac(A) contains a nonzero homogeneous element of degree n}.

It is a subgroup `g Z` for a unique g>=1.

## Lemma 1: graded curve normalization

**Lemma 1.** The degree-zero subfield `Frac(A)_0` is k. Every homogeneous
component of Frac(A) is therefore one-dimensional over k. If t is a
homogeneous element of least positive degree g in Frac(A), then

    Frac(A)=k(t),

and the normalization of A is `k[t]` after replacing t by a scalar; `deg t=g`.
Equivalently A is, after homogeneous rescaling of its generators, a numerical
semigroup subalgebra of k[t].

Proof. The degree-zero fraction field has transcendence degree
`dim A-1=0` over k. Since k is algebraically closed, it equals k. If x,y are
nonzero homogeneous fractions of the same degree, x/y has degree zero, so
x/y is in k; hence each homogeneous fraction space has dimension one.
Choose t of degree g. Every homogeneous fraction is a scalar power of t,
and the degree group is gZ, so Frac(A)=k(t).

Let H={n>=0:A_(ng)!=0}. Finite generation makes H a finitely generated
subsemigroup of N with gcd(H)=1. Choosing one nonzero element in each
occupied degree identifies A, after recursively rescaling a finite set of
homogeneous generators, with a subalgebra k[t^H] inside k[t]. Its integral
closure in k(t) is k[t]: H is a numerical semigroup, so it contains every
large integer, hence t is integral over k[t^H] (for example t^N and
t^(N+1) lie in the ring for all large N), and k[t] is integrally closed.
The integral closure of A is therefore k[t]. QED.

No smoothness, reduced fiber, or flatness assumption is used; A itself can
be nonnormal and need not equal k[t].

## Theorem 2: no hidden cover on a `bc != 0` component

Let `Q` be a homogeneous prime of the actual residual algebra A_d such that

    dim(A_d/Q)=1,   b notin Q,   c notin Q.                    (1)

**Theorem 2.** After algebraic closure, the normalization of `A_d/Q` is
`k[t]` with `deg t=1`, and there are constants

    beta,gamma in k^*,  a_i in k

such that in the normalization

    b=beta*t^(2d-1),  c=gamma*t^d,
    q_i=a_i*t^i  (1<=i<=d-2).                                (2)

Consequently the source contraction is

    b^d-alpha*c^(2d-1),
    alpha=beta^d/gamma^(2d-1),                                (3)

and the normalized component is the closure of a single weighted G_m orbit.
There is no nontrivial ramified source cover hidden behind (3).

Proof. Lemma 1 gives normalization k[t] with degree step g. Since b and c
survive, their degrees `2d-1` and d both lie in gZ. Their gcd is one, so
g=1. Every surviving homogeneous element of degree i is a scalar multiple
of t^i, proving (2). Equation (3) follows immediately. QED.

This is stronger than merely saying that a source image is binomial: the
normalization parameter has the repository's original integer grading, not
a fractional grading from a finite cover.

## Corollary 3: exact dehomogenized target

Every one-dimensional `bc != 0` obstruction to B16 is determined by one
constant tuple

    (a_1,...,a_(d-2), gamma, beta), beta*gamma!=0,             (4)

satisfying the dehomogenized residual equations obtained by substituting
(2) and cancelling the common power `t^e` from every weight-e row. Conversely
such a nonzero constant tuple generates its weighted orbit closure.

Thus, after the source-axis and source-dominant cases are excluded, the
remaining geometric problem has no extra curve parameter or ramification
data: it is exactly the projective residual zero problem. This is a useful
simplification for Fitting determinants and mixed-source lanes, but it is
not itself an exclusion theorem.

## Controls and first gap

The cusp subring k[t^d,t^(2d-1)] is a hostile nonnormal example: its
normalization is k[t], but the original ring is not k[t]. This prevents the
forbidden equality inference. If only b survives and c=0, the degree group
need not be Z, so Theorem 2 is deliberately not applied to the source-axis
case. Both leading roots are handled componentwise before algebraic closure.
No coordinate is inverted in A_d, and zero q_i strata are retained by
allowing a_i=0.

First gap: prove that no constant tuple (4) satisfies all actual residual
rows, or prove directly that b is nilpotent. The theorem removes a possible
finite-cover complication but does not close that algebraic zero problem.
