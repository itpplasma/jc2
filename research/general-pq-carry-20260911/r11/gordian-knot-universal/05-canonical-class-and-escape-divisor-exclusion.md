# R11-05: the canonical class at infinity, and the exclusion of monomial escape divisors

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.

Inputs: `01`-`04` of this lane. Notation of `03`: `Y -> P^2` resolves the pencil
`Q^m:P^n`, `Rt:Y -> P^1`, `Z=Phi^{-1}(0,0)` with `#Z=mu` after the free target
translation, `d_E=(E.F)`, `D_E` from `03` Lemma 1.1.

Throughout put
```
kap(E) := ord_E(dx ^ dy)  in  Z,     so  div(dx ^ dy)=K_Y=sum_E kap(E) E,
```
the sum being over the divisors contracted by `Y -> P^2` and the strict
transform of the line at infinity, because `dx ^ dy` is nowhere zero on `C^2`.
Since `dP ^ dQ = kappa dx ^ dy` with `kappa in C^*`,
```
kap(E)=ord_E(dP ^ dQ)  for every E.                                   (1)
```

**Definition.** A divisor `E` at infinity is an **escape divisor** if
`ord_E(P)>=0` and `ord_E(Q)>=0`. By `03` Corollary 2.2 and `04` Theorem 4.1,
`Phi` is an isomorphism iff no escape divisor exists, and the escape divisors
are exactly where `Diff(P,Q)` and the non-properness set `S_Phi` live.

## 1. The three canonical-class computations

**Theorem 1.1 (positivity at an escape divisor).** If `E` is an escape divisor
then
```
kap(E) >= 0.                                                          (2)
```
**Sharpening (see `08` Theorem 5.1).** At a dicritical escape divisor one has
exactly `kap(E)=ord_E(F_Gamma(P,Q))-1`, so (2) is EQUIVALENT to
`ord_E(F_Gamma(P,Q))>=1`, which is automatic. The force of (2) is therefore not
that it is an extra constraint, but that it converts into the chart inequality
`H>=R+1`, which is what Theorem 2.1 below consumes.

*Proof.* `P` and `Q` are regular at the generic point of `E`, hence so are `dP`
and `dQ` as sections of `Omega^1_Y(log)`-free part near that point; concretely,
in local coordinates `(zeta,eps)` with `E={eps=0}`, `P=pbar(zeta)+eps P_1+...`
and `Q=qbar(zeta)+eps Q_1+...` are regular, so
`dP ^ dQ=(P_zeta Q_eps-P_eps Q_zeta)dzeta ^ deps` has `ord_E>=0`. Now apply (1).
QED

**Theorem 1.2 (value at a base point).** For `zeta in Z` and the dicritical
`E_zeta` of `03` Lemma 1.2,
```
kap(E_zeta)=m+n-1.                                                    (3)
```
*Proof.* `(P,Q)` are local coordinates at `zeta` and `ord_{E_zeta}(P)=m`,
`ord_{E_zeta}(Q)=n` with `E_zeta` the monomial valuation of weights `(m,n)` in
those coordinates. For a monomial valuation with `ord(f)=a`, `ord(g)=b` in local
coordinates `(f,g)`, `ord(df ^ dg)=a+b-1`. Apply (1). QED

**Theorem 1.3 (value at a positive contact).** For a dicritical `E` at infinity
with `D_E>=1`,
```
kap(E) >= -((m+n) D_E+1),                                             (4)
```
with EQUALITY if and only if the contact bracket is nonzero, i.e. iff
`D_E(n h' k-m h k') != 0` for the angular leading pair `(h,k)` along `E`. In
particular the terminal positive-contact condition of `03` (T) says exactly
```
kap(E)=-((m+n)D_E+1) : the canonical class is as negative as possible.  (5)
```
*Proof.* `03` Theorem 3.2 computes
`dP ^ dQ=u^{-(m+n)D-1}(D(n h'k-m h k')+O(u))du ^ dz`; the order is
`-((m+n)D+1)` exactly when the bracket is nonzero and strictly larger
otherwise. Apply (1). QED

**Theorem 1.4 (adjunction identity).** Let `g_F` be the genus of the general
fibre of `Rt`. Then
```
mu (m+n-1) + sum_{E at infinity, dicritical} kap(E) d_E = 2 g_F - 2.  (6)
```
*Proof.* `F^2=0` for a fibre of a fibration over a curve, so adjunction gives
`K_Y . F=2g_F-2`. Expand `K_Y=sum_E kap(E)E`, use `(E.F)=d_E` for dicritical `E`
and `0` otherwise, and use (3) together with `d_{E_zeta}=1`. QED

**Control.** `P=x, Q=y`, `(m,n)=(2,3)`: `mu=1`, one dicritical at infinity with
`D=d=1`, `g_F=0`. (5) predicts `kap=-(5+1)=-6`; an explicit blow-up chain gives
`x=s^{-2}t^{-1}, y=s^{-3}t^{-1}` and `dx ^ dy=-s^{-6}t^{-3}ds ^ dt`, so
`kap=-6`. (6) reads `1*4+(-6)*1=-2=2*0-2`. Both PASS.

## 2. Monomial escape divisors are impossible

**Theorem 2.1 (monomial exclusion).** Let `E` be a divisor at infinity whose
valuation `ord_E` is MONOMIAL in some translated coordinates, i.e. there exist
`(a_0,b_0) in C^2` and integers `alpha,beta`, not both `>=0`, with
```
ord_E((x-a_0)^i (y-b_0)^j)=alpha i+beta j  for all i,j>=0.            (7)
```
Then `E` is NOT an escape divisor.

*Proof.* A monomial valuation satisfies `ord_E(f)=min` over the support of `f`
written in the coordinates `(x-a_0, y-b_0)`, with no cancellation: the terms
realizing the minimum span a nonzero initial form in the associated graded
polynomial ring. Suppose `E` is an escape divisor, so `ord_E(P)>=0` and
`ord_E(Q)>=0`, i.e. `alpha i+beta j>=0` for every monomial of `P` and of `Q`.

By Theorem 1.1, `kap(E)>=0`. For a monomial valuation,
`kap(E)=alpha+beta-1` (the computation of Theorem 1.2 applied to the
coordinates `(x-a_0,y-b_0)`), so
```
alpha+beta >= 1.                                                      (8)
```
`E` lies at infinity, so `min(alpha,beta)<0`; by (8) exactly one of them is
negative. Say `alpha<0<=beta` (the other case swaps `x` and `y`); then (8)
gives `beta >= 1-alpha >= 2`, in particular `beta>0`.

Now take any monomial `(x-a_0)^i(y-b_0)^0` of `P`: its value is `alpha i`, which
is `>=0` only for `i=0`. Hence `P` has no `(y-b_0)`-free term except the
constant, i.e.
```
P(x,b_0) is constant in x,  and likewise  Q(x,b_0) is constant in x.
```
Therefore `P_x(x,b_0)=Q_x(x,b_0)=0` identically, so
```
J(P,Q)(x,b_0)=P_x Q_y-P_y Q_x |_{y=b_0} = 0,
```
contradicting `J(P,Q)=kappa in C^*`. QED

**Corollary 2.2 (the enemy needs a key polynomial).** Every escape divisor of a
polynomial Keller pair is a NON-monomial divisorial valuation at infinity: its
description requires a nontrivial polynomial centre, i.e. in the radial adapter
form of R10-03,
```
x=A(t)+z t^R,   y=t^{-H},   with A nonconstant,
```
equivalently a nontrivial approximate root / MacLane key polynomial of `P` (or
`Q`) at that place. Equivalently again, `kap(E)=H-R-1>=0`, i.e. `H>=R+1`,
whereas a terminal positive contact has `R-H=(m+n)D>=m+n>0`.

*Proof.* Theorem 2.1 plus the identification `kap(E)=H-R-1` of `03` Theorem 3.2
(whose computation does not use the last equation of (T)), and Theorem 1.3 for
the contact case. QED

**Remark 2.3 (why this matters).** This is the first universal statement in the
programme that constrains the ESCAPE side rather than the contact side, and it
separates the two by a sharp numerical inequality on the same chart data:
```
escape divisor  :  H-R-1 >= 0,   i.e.  R <= H-1;
positive contact:  R-H = (m+n) D >= m+n,  i.e.  R >= H+m+n.
```
The two ranges are disjoint and are separated by a gap of width `m+n`. So the
radial routing of R10-03, which strictly decreases `E W` until it reaches a
positive contact (`R>H`), never reaches an escape divisor, and conversely. A
proof of JC2 through this lane must therefore produce a SECOND descent, on the
escape side (`R<H`), or prove that the two sides cannot coexist.

## First gap

Theorem 2.1 excludes only monomial escape valuations. The general escape
divisor has a nontrivial polynomial centre `A(t)` and is not excluded here. The
exact next obligation is:

> **(ESC)** Let `E` be an escape divisor with `x=A(t)+z t^R`, `y=t^{-H}`,
> `A` nonconstant, `H>=R+1`, `ord_E(P)>=0`, `ord_E(Q)>=0`. Derive a
> contradiction, or a strict descent in a well-founded measure, from the
> complete constant-Jacobian system.

This is the exact mirror of the H9 positive-contact problem, on the other side
of the gap, and by `04` Theorem 4.1 it is where `Diff(P,Q)` and the H10
residual source actually live.

## Controls

- `P=x,Q=y` and all automorphism fixtures: no escape divisor exists; Theorem 2.1
  is consistent and (6) holds numerically.
- The non-Keller control `F=(x, x y)`: the divisor with `ord(x)=1, ord(y)=-1` IS
  an escape divisor (`ord(P)=1>=0`, `ord(Q)=0>=0`) and is monomial with
  `alpha+beta-1=-1<0`; Theorem 2.1's conclusion fails exactly because
  `J(P,Q)=x` is not a unit. This shows the theorem genuinely uses
  `kappa in C^*` and is not vacuous.
- Abhyankar `C=x^2y(y+1)^3, D=xy(y+1)`, `J=C`: not a unit; excluded.
- R9-02 descended non-Keller control: `J` not a unit; excluded.

## Checker

`check_r11_canonical_class.py`: verifies `kap=alpha+beta-1` for monomial
valuations symbolically; verifies (3) and (5) on explicit blow-up charts;
verifies (6) for `P=x,Q=y` at several `(m,n)`; verifies Theorem 2.1's
contradiction step on symbolic supports; and verifies the `F=(x,xy)` control
behaves as stated.
