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

**Corollary 2.3 CORRECTED — the monomial truncation does NOT propagate.**
An earlier draft of this file asserted that peeling the top term of `A` runs a
descent whose terminal state is the monomial one excluded by `05` Theorem 2.1.
**That inference is unsupported and is withdrawn.** Two exact reasons:

1. `A` is DETERMINED by `E`; removing its top term does not produce another
   escape divisor, it merely rewrites the same valuation. There is no
   "peeling" descent inside a fixed `E`.
2. The natural truncation is the MONOMIAL valuation `nu_1` with
   `nu_1(x)=-R*`, `nu_1(y)=H`. Cancellation only lowers `maxdeg_t`, hence
```
   nu(f) >= nu_1(f)   for every f in C[x,y],                          (6)
```
   so `nu(P)=nu(Q)=0` gives only `nu_1(P)<=0`, `nu_1(Q)<=0`. `nu_1` need NOT be
   an escape valuation, and in general is not: in the fixture
   `R*=2, R=1, H=2, A=a t^2`, `nu_1(P)>=0` would force
   `P,Q in C[y,xy]`, whence `J(P,Q)=-y J_{(y,xy)}(P,Q)` is divisible by `y` and
   cannot be a nonzero constant — so `nu_1` is excluded exactly as `05`
   Theorem 2.1 says, while `nu` itself is NOT excluded, because `nu(P)>=0`
   permits the cancellation that (5) describes. **The monomial exclusion does
   not propagate up the key-polynomial tower.** This is precisely why a genuine
   escape divisor needs a nontrivial polynomial centre.

## 3. What is still missing (the exact remaining obligation)

Theorem 2.1 produces, from the first cancellation, the polynomial relation (5)
on the leading coefficient `a_*` of the polynomial centre. By Corollary 2.3 the
induction must run along the KEY-POLYNOMIAL TOWER that builds `nu` from `nu_1`,
not by peeling `A`; and it must run UPWARD (adding approximate-root terms), with
the monomial exclusion available only at the bottom, where it does not apply to
`nu`. The exact next obligation is therefore:

> **(ESC-DESC)** For a dicritical escape divisor `E` with key-polynomial tower
> `nu_1 <= nu_2 <= ... <= nu_s = nu` (`nu_1` monomial), find an invariant of the
> tower that is forced to decrease, or an obstruction carried from `nu_1` to
> `nu`, strong enough to contradict `nu(P)=nu(Q)=0` together with
> `1 <= H-R <= mu-1` (`08` Corollary 5.2) and the sourced row `W_{H-R}=kappa H`
> (`07` Corollary 2.3).

Two asymmetries with the contact side are worth recording. (i) The contact side
has R10-03's measure `E W` and the inequality `R-H=(m+n)D>=m+n`; the escape side
has the FINITE window `1<=H-R<=mu-1`, which the contact side lacks. (ii) The
obstruction that closes the bottom of the tower, `J(P,Q)(x,b_0)=0`, is a
statement about the finite support of `P,Q` in the ORIGINAL coordinates; by (6)
it survives as `nu_1(P)<=0`, `nu_1(Q)<=0`, which is information about the
Newton polygons of `P` and `Q` for the weight `(-R*,H)` and has not yet been
combined with the sourced row.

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
