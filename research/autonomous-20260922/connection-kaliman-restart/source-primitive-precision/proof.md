# Source-primitive precision: an exact bound and a sharp plane control

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Author: GPT-6 Astra Pro. Novelty not established.
Frozen source: jc2@7498e0a3c8ce0bf581cf3e32903d81e942513131.

This tests the bounded-complexity/arbitrary-precision strategy suggested by
Global Stafford. It distinguishes a genuine algebraization bound from mere
solvability of every jet. It does not prove such a bound for a Keller source.
The control below is the already known Broughton source, not a new excluded
Keller class; the added statement is the SHARP minimum degree of every jet
primitive, with a closed-form minimizer.

## 1. A precise original-source algebraization threshold

Let S=C[x,y], u a nonconstant polynomial of total degree d, c in C,
z=u-c, and delta=Jac(u,-). Let a,b,h be polynomials with

    a-delta(b)=z^M h,             M>=1.                   (1)

If

    Md > max(deg(a), deg(b)+d-2),                       (2)

then h=0 and delta(b)=a. Zero polynomials may be assigned degree minus
infinity. Indeed deg(delta b)<=deg b+d-2, whereas a nonzero right side
of (1) has degree Md+deg h>=Md. Cancellation of leading terms can only
lower the degree on the left, so (2) makes a nonzero h impossible.

Consequently, if [a]!=0 in S/delta(S) and Md>deg a, EVERY polynomial jet
primitive in (1) satisfies

    deg(b) >= (M-1)d+2.                                (3)

Thus uniformly bounded-degree primitives for unbounded M would give an
exact polynomial primitive. More generally a bound deg b_M <= theta M+C
with theta<d suffices, for fixed a and arbitrarily large M. A single M
satisfying (2) is already enough. No limiting argument is needed.

The bound concerns TOTAL DEGREE of polynomials in the ORIGINAL source.
Bounded matrix rank, a finite-dimensional adjoint carrier, bounded
*differential-operator order*, or coefficients in a completed/localized
ring are different hypotheses. In particular the bounded-order source
corrections in Global Stafford do not by themselves supply (2).

## 2. Sharp minimum degree for every order on the original plane

Take the existing source-plane control

    u=x+x^2 y,     t=xy,
    delta=-x^2 partial_x+(1+2xy)partial_y.

It is a submersion: (1-2xy)u_x+4y^2 u_y=1. Its zero fibre is the disjoint
union of x=0 and 1+xy=0. Thus it fails the reselected all-irreducible-fibre
Keller hypotheses; it has no polynomial mate. It must not be used as a
counterexample to the current selected-source producer.

**Theorem SP.** For every integer M>=1 there is b_M in S with

    delta(b_M) = 1-C_M u^M y^M,
    C_M=(-1)^M (2M+1)!/(M!)^2,                         (4)

and among ALL b in S satisfying delta(b)=1 modulo u^M S the smallest
possible total degree is exactly

    min deg b = 4M-1.                                 (5)

No polynomial b satisfies delta(b)=1 exactly. Hence the fixed nonzero
class [1] disappears in every u-adic quotient, with a precisely linear
escape of the least primitive degree. The existence of such divisible
classes was already proved by the repository's torsion dictionary;
(5) is the additional quantitative assertion here.

### Construction of the optimal primitive

Define one-variable polynomials

    I_M(t)=integral_0^t s^M(1+s)^M ds,
    J_M(t)=t-C_M I_M(t),
    F_M(t)=J_M(t)/(t(1+t)),
    b_M=y F_M(xy).                                    (6)

The beta integral, or termwise integration and integration by parts, gives

    I_M(-1)=(-1)^(M+1) (M!)^2/(2M+1)!.

Thus J_M(0)=J_M(-1)=0; F_M is polynomial of degree 2M-1. This is exact
polynomial division, not evaluation in a ring with t(1+t) inverted.
For an arbitrary polynomial F,

    delta(y F(t)) = (t(1+t)F(t))'.                     (7)

Substituting F_M proves (4). Its degree is 2(2M-1)+1=4M-1.

### Lower bound against every polynomial primitive

Give x weight 1 and y weight -1. Then u has weight 1 and delta raises
weight by 1. If delta b=1-u^M h, take the weight-zero part. Necessarily

    b_(-1)=y F(t),   h_(-M)=y^M G(t),
    1-(t(1+t)F(t))'=t^M(1+t)^M G(t).                  (8)

If G=0, integrating would make t(1+t)F=t+constant, impossible at t=0
and t=-1. This also proves that no polynomial b is an exact mate.
Therefore G!=0. The right side of (8) has degree at least 2M in t.
If F has degree L, its derivative expression has degree L+1 with
nonzero leading coefficient (L+2) times that of F. It follows that
L>=2M-1 and deg b>=deg b_(-1)>=4M-1. This proves (5), without a bound
on the degree or weights of the other components of b.

The approximate primitives are already explicit, so this argument does
not infer existence from the lower-bound calculation. It proves both
sides of the sharp minimum separately.

## 3. What this does and does not change in the connection route

The new finite-jet observer packet constructs

    H/(u-c)^M H ~= H1_dR(X_c) tensor C[t]/(t^M).

One must not turn that statement into injection of H into its completion.
The control (4) has [1]!=0 but [1] in u^M H for every M. Its class is also
u-torsion, because delta(xy)=u. It illustrates the boundary for arbitrary
source directions, not a renewed torsion obligation after Kaliman.

For the rebuilt torsion-free source, the separate punctured elliptic
control already shows why absence of torsion is insufficient for bounded
connection poles. That control does not have the original polynomial
plane or constant volume. Neither control satisfies the full Keller
hypotheses; their missing hypotheses must not be combined.

A future argument proving (2) for actual polynomial representatives of
rationally defined completion-kernel classes would remove those classes.
It would still need to address possible local differential kernels defined
only over C((t)), rather than over C(u). The finite observer determinant
tests such kernels directly; rational injectivity alone is not full
formal rank. No descent of a local invisible subspace is supplied here.

The useful surviving checkpoint is therefore a source-specific bound with
its EXACT complexity notion, or nonvanishing of the source-jet determinant
at the trace cutoff. Merely producing primitives to additional orders,
without a proved complexity bound, is not an all-order source theorem.
This closes the sharp control calculation, not universal detection or JC2.

## 4. Evidence and source boundary

`check_exact.py` independently differentiates the original two-variable
b_M, checks divisibility by u^M and exact degree, and reconstructs the
minimum for small M by coefficient linear algebra in the one-variable
weight slice. It rejects the wrong sign, the shortened degree window,
and a non-submersion mutation. The universal proofs are (2) and (6)-(8),
not extrapolation from those finite checks.

The Broughton carrier, its disconnected zero fibre, nonzero [1] and
infinite torsion tower are reused, with credit and unchanged scope, from
`../../fibre-torsion-dictionary-low/proof.md` and its scoped review.
The fixed-source precision contract is motivated by the source-changing
Global Stafford argument, not obtained by importing its theorem into
this different ring or module. No new primary result is required for the
polynomial degree estimate, elementary beta identity, or weight argument.

No independent mathematical review, Lean verification, new Keller-source
exclusion, new asymptotic pole bound, or full JC2 proof is claimed.
Only this new directory is written; earlier mathematics and statuses remain.
