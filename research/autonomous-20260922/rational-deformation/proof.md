# Exact polynomial intersection and the Danielewski endpoint

22 September 2026. AUTHOR-PROOF; not independently reviewed or promoted.
This classifies every rational target modification of one rational Keller
model that becomes polynomial on the original plane. It does not solve the
resulting bracket-one problem on the intermediate surface and makes no
unrestricted JC2 claim.

Let `S=C[s,t]`, `L=C(s,t)`, and put

    k=s^2t+1,  p=k(3k-2),  P=sp,
    v=k^2(k-1),  Q=v/P^2=t/(3k-2)^2,  a=-4/27.

Then `J_(s,t)(P,Q)=1`, `L=C(P,k)`, and

    [L:C(P,Q)]=3.                                        (1)

For completeness, the last equality is exact: with `z=P^2Q=v`, the polynomial
`T^3-T^2-z` is irreducible over `C(P,z)`, since
`z-(T^3-T^2)` generates a prime ideal in `C(P)[T,z]` and Gauss's lemma applies.

Define

    W=v(v-a)/P^2=t(3k+1)/27 in S,                       (2)
    B=C[P,v,W]=C[P,v,W]/(P^2W-v(v-a)),
    K=Frac(B)=C(P,v)=C(P,Q) subset L.                    (3)

The equality in (2) uses

    v-a=(3k-2)^2(3k+1)/27.

We prove

    S intersect K = B.                                  (4)

Thus (4) covers arbitrary rational functions of both target coordinates, with
arbitrary denominators and without a degree bound.

## 1. The intermediate surface is smooth and symplectic

Let `Y=Spec B`. For `H=P^2W-v(v-a)`, a singular point would satisfy

    P^2=0,  2PW=0,  2v-a=0,  H=0.

The first and third conditions give `P=0,v=a/2`, but then
`H=a^2/4 !=0`. Hence `Y` is a smooth normal affine surface.

The source Jacobian gives the exact brackets

    {P,v}=P^2,       {P,W}=2v-a,       {v,W}=2PW.        (5)

The last sign is positive for the convention
`{F,G}=F_sG_t-F_tG_s`. It also follows intrinsically by bracketing the defining
relation with `v`. The three expressions in (5) cannot vanish simultaneously:
`P=0` forces `v=0` or `a`, and then `2v-a` is nonzero. Thus the induced Poisson
bivector on `Y` is everywhere nondegenerate. On `P!=0` its two-form is

    omega=dP wedge dv/P^2,

whose pullback to the original plane is `ds wedge dt`.

Consequently the morphism

    phi:A2_(s,t) -> Y,   (s,t) |-> (P,v,W),              (6)

is etale everywhere: some pair among the three target generators has nonzero
Jacobian at every source point.

## 2. The image is exactly one puncture short

Let

    o=(P,v,W)=(0,a,0) in Y.                              (7)

We show `phi(A2)=Y-{o}`.

First suppose `P!=0`. Choose a root `k` of `k^3-k^2=v`. At least one root has
`p(k)!=0`. Indeed the only bad roots are `k=0,2/3`, with respective values
`v=0,a`; when `v=0`, the root `k=1` is good, and when `v=a`, the root `k=-1/3`
is good. Put

    s=P/p(k),       t=(k-1)/s^2.

Then (2) and the relation of `Y` give the prescribed `W`. Thus every point with
`P!=0` is hit.

If `P=0`, the equation of `Y` forces `v=0` or `v=a`. For `v=0`, take

    s=0,       t=27W/4;

then `k=1` and all values of `W` occur. For `v=a` and `W!=0`, choose either
square root satisfying

    s^2=-1/(27W),       t=-1/(3s^2).

Then `k=2/3` and (2) gives the prescribed `W`. Finally `o` has no preimage:
`v=a` forces `k=2/3` or `-1/3`; the first gives `W=-1/(27s^2)!=0`, while the
second has `p(k)=1`, so `P=0` would force `s=0` and hence `k=1`, a contradiction.
This proves the image assertion, including all exceptional fibers.

## 3. Proof of the exact intersection

The inclusion `B subset S intersect K` follows from (2). For the reverse, let
`h in S intersect K`. Regard `h` as a rational function on the smooth surface
`Y`. Every prime divisor `D` of `Y` meets `U=Y-{o}`. Since (6) is a surjective
etale morphism onto `U`, a point over the generic point of `D` defines a prime
divisor `E` of `A2`; the induced extension of DVRs is unramified. Therefore

    ord_E(phi^*h)=ord_D(h).                              (8)

The left side is nonnegative because `h in S`. Hence `h` has no pole along any
prime divisor of `Y`. Normality gives the standard Krull intersection

    B = intersection_(ht q=1) B_q inside K,

so `h in B`. This proves (4). Equivalently, regularity descends along the
surjective etale cover of `U`, and Hartogs extension across the smooth
codimension-two point `o` gives `Gamma(U,O_U)=B`.

## 4. Classification of all rational target modifications

Let `R(P,Q),T(P,Q)` be arbitrary rational target coordinates in `K`, and
suppose their pullbacks `F,G` belong to the original polynomial ring `S`.
Then (4) says exactly

    F,G in B.                                            (9)

If additionally `J_(s,t)(F,G)=1`, the Poisson embedding (5) gives
`{F,G}_B=1`. Hence

    H=(F,G):Y -> A2                                      (10)

is etale. Conversely every pair in `B` with bracket one pulls through (6) to
a polynomial Keller pair on the original plane. Thus arbitrary rational
target pole repair for this model is equivalent, with no lost polynomiality,
to finding an etale morphism (10).

Let

    delta=[K:C(F,G)].                                    (11)

It is finite because `F,G` are algebraically independent and both fields have
transcendence degree two. The tower law and (1) give the exact geometric degree

    [L:C(F,G)]=3 delta.                                  (12)

The case `delta=1` is impossible by Orevkov's Theorem 1.1: a polynomial
locally invertible map `C2->C2` cannot have generic degree three. The primary
statement defines multiplicity as generic preimage count and has no additional
one-dicritical hypothesis (S. Yu. Orevkov, *On three-sheeted polynomial
mappings of C2*, Math. USSR-Izv. 29 (1987), Theorem 1.1,
`https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf`). Therefore any solution
of (10) must have `delta>=2`, and its decoded plane Keller map would have
geometric degree at least six.

This is structurally parallel to the reviewed D0 pseudo-plane endpoint, but it
is a different surface. Here

    Y={P^2W=v(v-a)}

has two reduced affine-line components over `P=0`, whereas the displayed D0
surface `X_2={q^2=u+u^2r}` has a single nonreduced component over `u=0`.
No isomorphism or transfer of the D0 constructor exclusions is asserted.

For orientation, `B^*=C^*`: localization at `P` gives
`B[P^-1]=C[P,P^-1,v]`, so a unit is `cP^n`; its valuation along either component
over `P=0` forces `n=0`. Thus Miyanishi's affine-pseudo-covering lemma used in
the D0 endpoint would make any (10) almost surjective. It does not exclude such
a map. The exact remaining problem is therefore:

> Does the smooth Danielewski surface `P^2W=v(v-a)` admit a nonproper etale
> morphism to `A2` with coordinate bracket a nonzero constant?

A positive answer gives an exact characteristic-zero polynomial Keller
counterexample after composition with (6), with degree `3 delta`; a negative
answer closes every rational target modification of this focused model. No
claim about arbitrary Keller sources follows without a source adapter to this
specific intermediate surface.
