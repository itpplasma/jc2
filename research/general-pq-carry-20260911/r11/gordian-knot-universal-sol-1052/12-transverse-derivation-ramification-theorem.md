# The Bezout derivation is transverse to the canonical defect branch

2026-09-16. **AUTHOR PROOF; independent review pending.**

This note isolates a derivation for which the R12-04 auxiliary ramification is
maximally visible. It does not construct the missing stable lattice.

## 1. Two commuting Euler coordinates

Let `P0,Q0` be a translated Keller pair and let

    dP(P0)=1, dP(Q0)=0,
    dQ(P0)=0, dQ(Q0)=1,
    [dP,dQ]=0.

Fix coprime positive `1<m<n` and choose integers `a,b` with

    a*m+b*n=1.                                            (1)

Put

    V=m P0 dP+n Q0 dQ,
    W=-b P0 dP+a Q0 dQ,                                  (2)
    r=P0^a Q0^b,
    zeta=Q0^m/P0^n.                                      (3)

Negative `a` or `b` are allowed in the function field.

Directly,

    V(r)=r,       V(zeta)=0,
    W(r)=0,       W(zeta)=zeta.                          (4)

Moreover

    [V,W]=0.                                              (5)

Proof of (5). In the rational coordinate field `C(P0,Q0)`, the two fields are

    V=m P0 partial_P+n Q0 partial_Q,
    W=-b P0 partial_P+a Q0 partial_Q.

The two diagonal Euler summands commute pairwise. The same identity therefore
holds after their polynomial Keller-frame realization in `C(x,y)`. QED.

The exponent matrix from `(P0,Q0)` to `(r,zeta)` has determinant
`a*m+b*n=1`, so

    C(P0,Q0)=C(r,zeta),
    V=r partial_r,
    W=zeta partial_zeta                                 (6)

on the target function field. Thus V and W are the two exact logarithmic
coordinate derivations.

## 2. Exact transversality at the R12-04 binomial defect

Let

    Delta=Q0^m-Lambda P0^n,
    Lambda in C*.                                        (7)

Then

    V(Delta)=mn Delta,                                   (8)

so V is tangent to the defect divisor. In contrast,

    W(Delta)=a*m Q0^m+b*n Lambda P0^n.                   (9)

At the generic point of any source component of `Delta=0` on which `P0 Q0`
is a unit,

    W(Delta)=(a*m+b*n)Lambda P0^n
            =Lambda P0^n in O_D^*.                      (10)

Thus W is transverse to the reduced defect divisor. The unit condition is
automatic at its generic point: a positive-dimensional source component
cannot map identically to the target origin under the quasi-finite Keller
map, and on `Delta=0`, vanishing of one of `P0,Q0` forces the other to vanish.

This is the precise reason W, rather than V, is the useful derivation for a
stable-order attack.

## 3. Induced vector field on the terminal angular constant field

Use terminal leading data

    P0=tau^(-mD)(h(z)+O(tau)),
    Q0=tau^(-nD)(k(z)+O(tau)),
    c=H/D>0,

with constant contact Wronskian

    D*(n h' k-m h k')=-H*kappa.                         (11)

Put

    psi=k^m/h^n,
    R0=h^a k^b.                                         (12)

The terminal constant field of V is identified by residue with `C(z)`, while
`zeta` reduces to `psi`. Because `[V,W]=0`, W preserves V-constants and induces
a derivation `W0` of `C(z)`. From `W(zeta)=zeta`,

    W0(psi)=psi.                                         (13)

Every derivation of `C(z)` is `v(z)d/dz`. Equation (11) gives

    psi'/psi
      =m k'/k-n h'/h
      =c*kappa/(h k).                                    (14)

Therefore

    boxed: W0=(h k)/(c*kappa) * d/dz.                   (15)

In particular

    W0(R0)/R0=(a h' k+b h k')/(c*kappa).                (16)

This reconstructs, up to the normalization convention for c, the angular
logarithmic derivative appearing in the R12-04 globalization packet.

Equation (15) is a polynomial vector field on the affine z-line. It is regular
at the finite roots of h and k because its coefficient vanishes there. At
`z=infinity`, which maps to the finite mixed value `psi=Lambda`, it is
necessarily singular as a vector field on the normalization whenever the
mixed map is ramified. This is the field-theoretic shadow of (10).

## 4. Local ramification lemma

Let `A` be a characteristic-zero DVR with uniformizer `pi`, fraction field K,
and derivation `delta` preserving A with

    delta(pi) in A^*.                                    (17)

Let E/K be finite separable and let B be a DVR of the normalization above A,
with ramification index `e>1`. If `t` is a uniformizer of B, write

    pi=t^e u, u in B^*.                                  (18)

Then the unique extension of delta to E does NOT preserve B.

Proof. Differentiate (18):

    delta(pi)=e t^(e-1) u delta(t)+t^e delta(u).          (19)

If delta preserved B, then `delta(t),delta(u)` would both lie in B, and the
right side would belong to the maximal ideal `(t)` because e>1. But the left
side is a unit by (17), contradiction. QED.

Applied to `A=C(r)[zeta]_(zeta-Lambda)`, `delta=W`, equation (10) is exactly
condition (17). Hence every R12-04 constant-cover branch above the mixed value
with ramification index >1 forces a pole in the extended W-connection.

The mixed branch is genuinely ramified: R12-04/R12-08 give ramification
`rho/d_q`, where

    rho=(m+n)E-1,
    d_q<=n.

Since `rho>n` for `m>1,E>=1`, this index is >1.

## 5. Stable-order corollary at its exact premise

Suppose a finite full-rank `A`-lattice `M` in the auxiliary field extension is
W-stable. Its multiplicative stabilizer

    O(M)={x : x M subset M}

is a finite full-rank A-order. The identity

    W(x)m=W(xm)-x W(m)

shows that O(M) is W-stable. R12-01's differential-Fitting theorem then forces
the ramification/different support of such an order to be W-stable. Over the
DVR A every nonzero proper ideal is `(pi^q)` and cannot be W-stable when
`W(pi)` is a unit. Thus the extension would be unramified at pi, contradicting
the preceding mixed branch.

Therefore:

> **Any construction of a finite full-rank W-stable lattice over
> `C(r)[zeta]` (or its localization at `zeta=Lambda`) immediately excludes a
> terminal positive contact.**

This is a sharper H9 consumer than V-stability and does not require rational
descent of the eigenfunction.

## 6. Exact remaining producer

Nothing above proves that the literal H6/U1/H9/H10 source equations construct
such a W-stable lattice. The obvious angular ring `C[z]` is not a finite
`C[psi]`-module for the relevant affine base: it omits `z=infinity`, which lies
over the finite value Lambda. The integral normalization includes that point
and is precisely where W fails to be regular.

The next target is therefore not another ramification inequality. It is to
extract a finite W-stable lattice from the COMPLETE polynomial-descent marks,
or to identify the exact final H10 equation as the obstruction to W-stability.
