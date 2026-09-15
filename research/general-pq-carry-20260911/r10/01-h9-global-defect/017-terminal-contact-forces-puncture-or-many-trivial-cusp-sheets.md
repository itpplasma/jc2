# Terminal contact: finite puncture or many degree-one cusp sheets

Status: AUTHOR PROOF, unreviewed. Decision: FOLLOW THROUGH on normalization
fallback D after Theorem 16.1. This gives a genuine global consequence of a
positive terminal contact but not yet its exclusion.

## 1. Compactification lemma

Let `X` be a connected component of the normalized global defect curve from
`016-global-defect-normalization-as-etale-cusp-pullback.md`. Let

    pi:X -> A^1_s                                        (1)

be its étale cusp-parameter map. Let `Xbar` be the smooth projective curve
with function field `C(X)`, and extend pi to the finite map

    pibar:Xbar -> P^1_s                                  (2)

of degree `d`.

**Lemma 17.1.** If `pi(X)=A^1`, then `d=1`, `Xbar=P^1`, and `X=A^1` with pi
an isomorphism. Equivalently, every component with degree `d>1`, more than
one point over infinity, or a ramification index greater than one over
infinity necessarily omits at least one FINITE cusp parameter value.

Proof. Because pi is étale, if its image is all A^1 then (2) has no finite
ramification. Let the points over infinity have indices `e_1,...,e_r`, so
`sum e_i=d`. The entire ramification contribution is then

    R=sum_i(e_i-1)=d-r.                                  (3)

Riemann--Hurwitz gives

    2g(Xbar)-2=-2d+R=-d-r.                               (4)

The left side is at least `-2`, while `d>=1,r>=1`; hence `d+r<=2` and
therefore `d=r=1`, `g=0`. Thus (2) is a degree-one map P^1->P^1 and is an
isomorphism. Since X contains the full inverse image of A^1 by the
surjectivity assumption, X=A^1. QED.

The same proof needs only that there are no finite omitted values: by Theorem
16.1 every finite branch point of the compactification would have to be a
boundary point, so absence of omitted finite values means absence of finite
branch values.

## 2. Every simple terminal defect root is an actual point over infinity

Use the radial terminal contact notation on the SAME complete global defect:

    F=h(z)t^(mD)+lower,
    G=k(z)t^(nD)+lower,
    Delta=t^(mnD)(B(z)+lower powers of t^-1),             (5)

with

    B=k^m-Lambda*h^n,
    deg B=(mn-m-n)E+1=:I,
    (B,B')=(1).                                          (6)

Because the actual radial pullback is finite Laurent, put `tau=t^-1` and
multiply by the fixed top power. Near `tau=0` the defect equation is

    B(z)+tau*C_1(z)+...+tau^N*C_N(z)=0.                  (7)

For every root `alpha` of B, `B'(alpha)!=0`; the formal implicit-function
recursion therefore gives a UNIQUE branch

    z=alpha+O(tau).                                      (8)

It is a branch of the normalization of the ORIGINAL global curve, not only of
the contact initial form.

On this branch `h(alpha)` and `k(alpha)` are nonzero. If h(alpha)=0 then
B(alpha)=0 gives k(alpha)=0, contradicting the contact Bezout identity between
h and k. Let s be the global cusp-normalization parameter of Theorem 16.1,
so on the normalized curve

    F=s^m,       G=mu*s^n,       mu^m=Lambda.            (9)

From (5),(8) and h(alpha)!=0,

    ord_tau(s)=-D.                                      (10)

Thus every one of the I distinct roots of B gives an actual boundary point
above `s=infinity`, with ramification index exactly D for the compactified
map (2).

## 3. Global dichotomy forced by every terminal contact

**Theorem 17.2.** For any actual positive terminal contact of a polynomial
Keller pair, at least one of the following holds:

1. some connected component of the normalized global defect curve omits a
   finite cusp value `a in C`; equivalently `s-a` is a nonconstant unit on
   that component;
2. `D=1`, and the I distinct terminal B-roots lie on I distinct connected
   components, each component maps isomorphically to `A^1_s` and contains
   exactly one of these infinity points.

Proof. If a component containing a terminal B-root has no finite omitted cusp
value, Lemma 17.1 makes it degree one with one infinity point and ramification
index one. Equation (10) therefore forces D=1, and such a component cannot
contain a second B-root. Apply this to all I roots. If any component fails the
no-puncture condition, alternative 1 holds; otherwise all I components are
distinct degree-one A^1 sheets, giving alternative 2. QED.

Since `I=(mn-m-n)E+1>=2`, alternative 2 always requires at least two disjoint
global components of the normalization.

## 4. Exact remaining obstruction

This theorem converts the local positive-contact problem into a global
finite-puncture/connectedness problem:

- exclude nonconstant normalization units `s-a` using the literal H6/U1
  source-image marks; and
- exclude the residual D=1 possibility in which at least I separate degree-one
  cusp sheets occur.

Either exclusion would close the corresponding branch of positive contact.
Neither follows from étaleness alone. In particular this note does NOT assert
that the global defect is irreducible or that a Keller map is surjective;
either statement may be smuggled in as a replacement for the two alternatives.
