# R11-09: the exact first descent step on the ESCAPE side

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove H9, H10, (ESC) or JC2.

Inputs: `05`, `07`, `08` of this lane. The programme has a routing/descent on the
CONTACT side (R10-03/R10-08, measure `E W`). It has none on the ESCAPE side,
which by `04` Theorem 4.1 is where `Diff(P,Q)` and the H10 residual source
actually live. This file writes down the exact first step.

## 1. Setting

Let `E` be a dicritical escape divisor (`08` Theorem 2.1) in the radial chart
```
x = A(t) + z t^R,   y = t^{-H},   A nonconstant with all nonconstant
exponents > R,   R* := deg A > R >= 1,   a_* := [t^{R*}] A != 0,       (1)
```
so `nu:=ord_E` satisfies `nu(x)=-R*`, `nu(y)=H`, and by `05` and `08`
```
1 <= H-R <= mu-1,   kap(E)=H-R-1 = ord_E(F_Gamma(P,Q))-1 >= 0.        (2)
```
`A` is nonconstant by `05` Theorem 2.1. Write, for `f in C[x,y]`,
```
f = sum_{j>=0} y^j f_j(x),   f_j in C[x],                             (3)
```
and let `d_j(f):=deg f_j` (with `deg 0 = -infinity`), `d_0=d_0(f)`.

Put `g:=gcd(R*,H)`, `R*=g r'`, `H=g h'`, `gcd(r',h')=1`.

## 2. The first descent step

**Theorem 2.1 (escape-side Newton step).** Let `f in C[x,y]` with `nu(f)>=0`
and `f_0 != 0`, i.e. `d_0>=0`. Then:

1. **Index arithmetic.** The maximal `t`-degree of `y^j f_j(x)` along (1) is
   `R* d_j - H j`. If `d_0>=1`, the term `j=0` has strictly positive
   `t`-degree `R* d_0`, so it must be cancelled, and every partner index `j>=1`
   satisfies
```
   r' | j,   and writing j = r' k (k>=1),   d_{r'k} = d_0 + h' k.      (4)
```
2. **Range.** Consequently `k <= (deg_x f - d_0)/h'` and `r' k <= deg_y f`, so
   the number of partners is finite and bounded by
   `min( (deg_x f - d_0)/h', deg_y f / r' )`.
3. **Leading equation.** Let `c_k` be the leading coefficient of `f_{r' k}` in
   `x` (so `c_0 != 0`). Then the coefficient of `t^{R* d_0}` in `f` along (1) is
   `a_*^{d_0} sum_{k>=0} c_k (a_*^{h'})^k`, so `nu(f)>=0` forces
```
   sum_{k>=0} c_k W^k = 0    at    W = a_*^{h'}.                       (5)
```
   In particular `w:=a_*^{h'}` is a root of the nonzero polynomial
   `C_f(W):=sum_k c_k W^k`, whose degree is at most `deg_y f / r'` and whose
   constant term `c_0` is nonzero, so `w != 0` (which is automatic) and
   `C_f` has at least one nonzero term besides `c_0`: **`f` must have a
   monomial with `j = r' k >= r'` and `deg f_{r'k} = d_0 + h' k`.**

*Proof.* Along (1), `x = a_* t^{R*}(1+O(t^{R-R*}))` and `y=t^{-H}`, so
`y^j f_j(x) = t^{-Hj}( (lc f_j) a_*^{d_j} t^{R* d_j} + lower )`, giving the
`t`-degree `R* d_j - H j`. Two indices contribute to the same `t`-degree
`R* d_0` iff `R* d_j - H j = R* d_0`, i.e. `R*(d_j-d_0)=Hj`, i.e.
`r'(d_j-d_0)=h'j`; as `gcd(r',h')=1` this forces `r'|j` and, with `j=r'k`,
`d_{r'k}-d_0=h'k`. That is (4). Part 2 is `d_{r'k}<=deg_x f` and `r'k<=deg_y f`.
Part 3 collects the leading coefficients of the contributing terms; the total
must vanish because `nu(f)>=0` means no positive `t`-degree survives. QED

**Corollary 2.2 (applies to BOTH `P` and `Q`).** At a dicritical escape divisor,
`nu(P)=nu(Q)=0`, so Theorem 2.1 applies to `f=P` and to `f=Q`. By `08`
Theorem 6.1, `max(deg_x P(x,0), deg_x Q(x,0))>=1`, so at least one of them has
`d_0>=1` and therefore satisfies the nontrivial conclusion (5): it possesses a
monomial with `y`-degree a positive multiple of `r'` and the prescribed
`x`-degree `d_0+h'k`.

**Corollary 2.3 (the monomial case is exactly `A` constant).** If `A` is
constant then `R*` is not defined by (1); the valuation is monomial and `05`
Theorem 2.1 gives the contradiction `J(P,Q)(x,b_0)=0`. So Theorem 2.1 is the
first step of a descent whose terminal state is the excluded monomial one.

## 3. What is still missing (the exact remaining obligation)

Theorem 2.1 produces, from the first cancellation, the polynomial relation (5)
on the leading coefficient `a_*` of the polynomial centre. The descent continues
by replacing `A` by `A` minus its top term and `R*` by the next exponent, i.e.
by peeling the approximate root. The missing ingredient, and the exact next
obligation of this lane, is:

> **(ESC-DESC)** a well-founded measure on escape charts that strictly decreases
> at each peeling step while the defining inequality `H>=R+1` is preserved (or
> is shown to fail, which also closes the case), so that the descent terminates
> at `A` constant and `05` Theorem 2.1 applies.

On the contact side the corresponding measure is R10-03's `E W`. The escape side
differs in one essential way: the chart inequality is `H-R>=1` rather than
`R-H>=m+n`, and `08` Corollary 5.2 bounds `H-R<=mu-1`, so the admissible window
is finite once `mu` is fixed. That finiteness is the most promising handle on
(ESC-DESC) and is unavailable on the contact side.

## First gap

(ESC-DESC) above. Nothing else in this file is open.

## Controls

- `A` constant: Theorem 2.1's hypothesis (1) fails; `05` Theorem 2.1 applies
  and gives the contradiction. Consistent.
- `f` with `d_0=0` (i.e. `f(x,0)` constant): (5) is vacuous, matching the fact
  that such `f` needs no cancellation at `t`-degree `R* d_0=0`.
- Automorphism `P=x, Q=y`: there is no escape divisor at all (`S_Phi=empty`), so
  the theorem is vacuous; its arithmetic is nonetheless checked on formal data.
- Non-Keller `F=(x,xy)`: has an escape divisor but a monomial one with
  `kap(E)=-1<0`, so (2) fails and Theorem 2.1's setting does not arise.

## Checker

`check_r11_escape_descent.py`: verifies the index arithmetic (4) and the
leading equation (5) by exact Laurent expansion of `f` along (1) for many
`(R,H,R*,A,f)`, comparing the computed top `t`-degree and its coefficient with
the predicted `R* d_0` and `a_*^{d_0} sum_k c_k (a_*^{h'})^k`.
