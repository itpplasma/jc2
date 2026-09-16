# R11-03: the terminal contact is a dicritical divisor; exact global intersection identities

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
Nothing here proves H9, H10 or JC2.

Inputs: `01` and `02` of this lane; the terminal positive-contact interface of
R10-03/R10-08/R10-07 quoted verbatim as a HYPOTHESIS in section 3.

## 1. Setup

`P,Q in C[x,y]`, `J(P,Q)=kappa in C^*`, `1<m<n` coprime, `R:=Q^m/P^n`,
`Z:=Phi^{-1}(0,0)`. By `01` Convention 3.3 we translate the target so that
`(0,0)` lies in the open set `W` of Lemma 3.2, i.e. `Phi` is a finite etale
covering of degree `mu` over a neighbourhood of `(0,0)`; then
```
#Z = mu = [C(x,y):C(P,Q)].                                          (1)
```
Let `pi:Y -> P^2` be a composition of point blow-ups such that the pencil
spanned by the homogenizations of `P^n` and `Q^m` (two forms of the same degree)
becomes base-point free, so that `R` extends to a morphism
`Rt:Y -> P^1`. Call a prime divisor `E subset Y` contracted by `pi`, or the
strict transform of the line at infinity, an *exceptional divisor*; call it
**dicritical** (= horizontal) if `Rt|_E` is nonconstant, and set
`d_E:=deg(Rt|_E)=(E.F)` where `F` is a general fibre of `Rt`; for a vertical `E`,
`(E.F)=0`. For a rational function `f` on `Y`, `(div f . F)=0`.

**Lemma 1.1 (weights of a dicritical).** If `E` is dicritical then
`ord_E(R)=0`, hence `m ord_E(Q)=n ord_E(P)`, and since `gcd(m,n)=1` there is
`D_E in Z` with
```
ord_E(P)=-m D_E,   ord_E(Q)=-n D_E.                                 (2)
```
*Proof.* `Rt|_E` is nonconstant, so `R` is neither `0` nor `infinity` at the
generic point of `E`, i.e. `ord_E(R)=0`; and
`ord_E(R)=m ord_E(Q)-n ord_E(P)`. QED

**Lemma 1.2 (the dicritical over a base point).** For each `zeta in Z` the
resolution contains exactly one dicritical divisor `E_zeta` lying over `zeta`,
and
```
ord_{E_zeta}(P)=m,  ord_{E_zeta}(Q)=n,  d_{E_zeta}=1.               (3)
```
*Proof.* `(P,Q)` are local analytic coordinates at `zeta` (`01` Theorem 2.1) and
there the pencil is the local cusp pencil `Q^m=c P^n`. By Lemma 1.1 any
dicritical over `zeta` has `(ord(P),ord(Q))=k(m,n)`, `k>=1`; the minimal such
monomial valuation, `k=1`, is the one produced by the Hirzebruch-Jung/Euclidean
resolution of that pencil and is the unique dicritical there. For `d`: because
`gcd(m,n)=1` the germ of the fibre `{Q^m=cP^n}` at `zeta` is the single smooth
branch `(P,Q)=(tau^m, c^{1/m} tau^n)`, which meets `E_zeta` transversally in one
point, so `(E_zeta.F)=1`. QED

**Lemma 1.3 (sign of `D_E` at infinity).** For every dicritical `E` at infinity,
`D_E >= 0`. If `D_E<0` then `P,Q -> 0` along `E`, so `(0,0)` is an asymptotic
value of `Phi`, contradicting `(0,0) in W`.

## 2. The exact intersection identities

**Theorem 2.1 (universal source identities).** For every `f in C(x,y)^*` whose
affine divisor is `div_{aff}(f)=sum_i m_i C_i` (`C_i` irreducible affine curves),
```
sum_i m_i (Ct_i.F) + sum_{zeta in Z} ord_{E_zeta}(f)
          + sum_{E at infinity} ord_E(f) d_E = 0,                   (4)
```
where `Ct_i` is the strict transform of `C_i` and the last two sums run over
dicritical divisors only. In particular:

(a) taking `f=P` (whose affine zero divisor lies in the fibre `Rt=infinity`,
hence is vertical) and using (2),(3):
```
mu = #Z = sum_{E at infinity, dicritical} D_E * d_E.                (5)
```

(b) taking `f=y`:
```
d_y + sum_{zeta in Z} w_zeta(y) + sum_{E at infinity} ord_E(y) d_E = 0, (6)
```
where `d_y:=(Lt.F)` for `L={y=0}` (so `d_y=deg_x (Q(x,0)^m/P(x,0)^n)` if that
rational function is nonconstant, and `d_y=0` if `L` is a fibre component), and
```
w_zeta(y)=ord_{E_zeta}(y)=min{ lambda in S(m,n) : y_lambda != 0 }    (7)
```
is the INITIAL WEIGHT of the weight expansion of `y` at `zeta` (`02` Theorem
6.1). The same holds for `x` and for every polynomial.

*Proof.* `div(f)=sum_i m_i Ct_i + sum_E ord_E(f) E` over all exceptional
divisors `E` of `pi` (those over `Z`, those at infinity, and the strict
transform of the line at infinity). Intersect with the fibre class `F` and use
`(div f.F)=0` and `(E.F)=d_E` (zero for vertical `E`). For (a): `{P=0}` is
contained in `Rt^{-1}(infinity)`, so every component of its strict transform is
vertical; substitute (2),(3); every term carries a factor `m`, which cancels.
For (b): `ord_{E_zeta}(y)=min{i m+j n : c_{ij} != 0}` in the local expansion
`y=sum c_{ij}P^iQ^j` at `zeta`, because `ord_{E_zeta}(P^iQ^j)=im+jn` by (3) and
the minimum is attained by a single weight class; that minimum is (7). QED

**Corollary 2.2 (properness dichotomy).** `Phi` is an isomorphism iff every
exceptional divisor `E` at infinity has `min(ord_E(P),ord_E(Q))<0`. Among
dicriticals at infinity this says exactly `D_E>0` for all of them; the
non-properness set is
`S_Phi = union { Phi(E) : E at infinity, min(ord_E P, ord_E Q) >= 0 }`,
and a dicritical `E` at infinity with `D_E=0` contributes an entire curve to
`S_Phi`.

*Proof.* `Phi` proper over `C^2` iff no divisor at infinity of `Y` is mapped by
the extended rational map into the affine target, i.e. iff `P` or `Q` has a pole
along every such divisor; and a proper etale map onto the simply connected `C^2`
is an isomorphism. For a dicritical `E` with `D_E=0`, `P|_E` and `Q|_E` are
nonconstant regular functions on `E` (nonconstant because `R|_E` is), so
`Phi(E)` is a curve in `C^2`. QED

**Remark 2.3 (strategic reading; this re-orients the H9 lane).** By (5) a
dicritical with `D_E>0` must exist for EVERY Keller pair, automorphisms
included: these are the places where the fibres of the pencil escape to
infinity, and by Corollary 2.2 they are exactly the HARMLESS ones. Non-properness
is caused by the `D_E=0` dicriticals. Therefore "a positive contact exists" is
not by itself contradictory, and a proof of H9 cannot come from the mere
existence of a `D>0` dicritical: it must use the additional terminal marks,
above all `ord_{E_0}(y)=H>=1`, which for `P=x,Q=y` is `ord(y)=-n<0` and hence
is a genuinely restrictive mark. Identity (6) is the exact universal relation
that such a mark must satisfy: `H d_{E_0}` must be paid for by
`d_y + sum_zeta w_zeta(y)` and by the other dicriticals with `ord_E(y)<0`.

## 3. The terminal positive contact, read as a dicritical divisor

**Hypothesis (T) — quoted from R10-07 `012` (1)-(3), R10-03/R10-08 `007`.**
```
X=A(t)+z t^R,  Y=t^{-H},  R>H>=1,  R-H=(m+n)D,  D>=1,
F=P(X,Y)=h(z)t^{mD}+lower_t,  G=Q(X,Y)=k(z)t^{nD}+lower_t,
deg h=mE, deg k=nE,   D(n h' k-m h k')=-H kappa != 0.
```

**Theorem 3.1 (the contact chart is a dicritical place).** Assume (T). Put
`u=1/t` and `ord(f):=-maxdeg_t f(X,Y)`. Then `ord` is a divisorial valuation of
`C(x,y)` centred at infinity, with
```
ord(x)=-R*,  ord(y)=H>0,  ord(P)=-mD<0,  ord(Q)=-nD<0,  ord(R)=0,   (8)
```
(`R*` the top exponent of `X`), the corresponding divisor `E_0` is DICRITICAL,
and
```
Rt|_{E_0} = phi := k(z)^m/h(z)^n  (up to the chart's covering degree).  (9)
```
Moreover, writing `V_chart` for the pullback of `V`,
```
V_chart = (t/D) partial_t + N = u * ( alpha~(z) partial_z - (1/D) partial_u + O(u) ),
```
so `V` vanishes to order one along `E_0` and the reduced field is TRANSVERSE to
`E_0`: the foliation crosses `E_0`, confirming dicriticality.

*Proof.* (8): `maxdeg_t Y = -H`, `maxdeg_t P(X,Y)=mD` by (T), similarly for `Q`;
`ord(R)=m(-nD)-n(-mD)=0` wait, `ord(R)=m ord(Q)-n ord(P)=-mnD+mnD=0`. (9): the
top rows give `R=Q^m/P^n=(k^m/h^n)(1+O(u))`, so the limit along `E_0` is
`k(z)^m/h(z)^n`, a nonconstant rational function of `z` as soon as `h,k` are not
proportional powers, which follows from `n h'k-m h k' != 0`. The last display is
R10-07 `015` (9) rewritten in `u=1/t`: `beta = t/D+beta_<` with
`maxdeg_t beta_<<=0` becomes `-u/D+O(u^2)` for the `partial_u`-coefficient, and
`maxdeg_t alpha<=-1` becomes `O(u)` for the `partial_z`-coefficient. QED

**Theorem 3.2 (the contact condition = generic order of `dP^dQ`).** Assume the
chart of (T) but not the last equation. Then
```
ord_{E_0}(dP ^ dQ) = ord_{E_0}(P)+ord_{E_0}(Q)-1 = -((m+n)D+1)
```
if and only if `D(n h' k - m h k') != 0`; and in that case the constant equals
`-H kappa` because `dP^dQ=kappa dx^dy` and
`dx ^ dy = H u^{-((m+n)D+1)} dz ^ du` in the chart. Hence the numerical content
of the terminal contact condition is exactly: *`dP ^ dQ` has no extra vanishing
along the dicritical divisor `E_0`.*

*Proof.* Write `P=u^{-mD}(h(z)+O(u))`, `Q=u^{-nD}(k(z)+O(u))`. Then
`dP=u^{-mD-1}(-mD h+O(u))du+u^{-mD}(h'+O(u))dz` and similarly for `Q`, so
`dP^dQ=u^{-(m+n)D-1}( (-mD h)k' - h'(-nD k) + O(u)) du^dz
     = u^{-(m+n)D-1}( D(n h'k-m h k') + O(u)) du^dz`.
For `dx^dy`: `x=A(t)+z t^R`, `y=t^{-H}` give
`dx^dy=(X_z Y_t-X_t Y_z)dz^dt=-H t^{R-H-1}dz^dt = H u^{-(R-H+1)}dz^du` and
`R-H+1=(m+n)D+1`. QED

**Theorem 3.3 (angular rigidity: coprime, squarefree, Belyi).** Assume (T).
Then, with `W:=n h'k-m h k' = -H kappa/D in C^*`:

1. `h` and `k` are COPRIME.
2. `h` and `k` are both SQUAREFREE: `h` has exactly `mE` distinct roots, `k`
   exactly `nE` distinct roots, all simple.
3. `phi=k^m/h^n : P^1 -> P^1` has degree `mnE`, its only critical values are
   `0`, `infinity` and `c_infinity:=(lead k)^m/(lead h)^n in C^*`, with passport
```
   over 0        : m^{nE}                 (the nE simple roots of k)
   over infinity : n^{mE}                 (the mE simple roots of h)
   over c_infty  : ((m+n)E-1), 1^{EK+1},  K=mn-m-n,
```
   and this passport satisfies Riemann-Hurwitz with equality. So every terminal
   positive contact is a *near-Davenport-Zannier* triple, and for the longest
   branch `(m+n)E-1` maximal the classical DZ minimum is attained.

*Proof.* 1. A common root `z_0` of `h,k` gives `W(z_0)=0`, contradicting
`W in C^*`. 2. Let `alpha` be a root of `h` of multiplicity `nu>=1`,
`h=(z-alpha)^nu h_1`, `h_1(alpha) != 0`. Then
`n h'k - m h k' = (z-alpha)^{nu-1}[ nu n h_1 k + (z-alpha)(n h_1' k - m h_1 k') ]`,
whose order at `alpha` is `nu-1` because `nu n h_1(alpha)k(alpha) != 0` by 1.
`W` is a nonzero constant, so `nu=1`. Exchanging the roles of `h,k` (and of
`m,n`) gives the same for `k`. 3. `h^n` and `k^m` are coprime of the same degree
`mnE`, so `deg phi=mnE`. From `phi'/phi=m k'/k-n h'/h=-W/(hk)` we get
`phi'=-W k^{m-1}/h^{n+1}`, so the critical points in `C` are exactly the roots of
`k` (each of multiplicity `m-1`, consistent with `phi` vanishing to order `m`
there since the roots are simple) and the poles of `phi` are the roots of `h`,
each of order `n`. At `z=infinity`, `phi -> c_infty in C^*` and
`ord_infty(phi')=(m+n)E` in the local parameter `1/z`, whence
`e_infty=(m+n)E-1`. Counting: over `0` the fibre is the `nE` simple roots of `k`
each with `e=m` (total `mnE`); over `infinity` the `mE` roots of `h` each with
`e=n` (total `mnE`); over `c_infty` one point with `e=(m+n)E-1` and
`mnE-((m+n)E-1)=EK+1` further points, all unramified since `phi'` has no other
zeros. Riemann-Hurwitz:
`(mnE-nE)+(mnE-mE)+((m+n)E-2)=2mnE-2` ✓. QED

**Corollary 3.4.** `E >= 1` and `(m+n)E-1 >= 1`; the contact carries at least
`mE >= 2` distinct roots of `h` and `nE >= 3` distinct roots of `k`. In
particular the H9 terminal state can never have `h` or `k` a pure power, which
removes the "leading coefficient is a perfect power" family from the terminal
interface (and is consistent with the Abhyankar weight-(1,0) control, which has
no constant Wronskian).

## 4. What the identities give for the H9 frontier

Combining (5), (6) and Theorem 3.3 for the terminal contact `E_0`
(`d_{E_0}=mnE` divided by the covering degree of the chart of (T), see the
caveat below) yields two universal budget constraints for any hypothetical
terminal state:
```
mu = D_{E_0} d_{E_0} + sum_{other dicriticals at infinity} D_E d_E,   (10)
H d_{E_0} + sum_{other E at infinity} ord_E(y) d_E
                          = -d_y - sum_{zeta in Z} w_zeta(y) <= 0.    (11)
```
Both sums on the left of (11) must therefore be dominated by dicriticals with
`ord_E(y)<0`. This is the first exact global accounting the lane has for the
mark `H>=1`.

**Caveat (chart covering degree).** The chart `x=A(t)+z t^R, y=t^{-H}` is
`H`-to-one over `(x,y)` when `H>1` (the inverse needs `t=y^{-1/H}`), so `E_0` as
a divisor of the honest resolution `Y` is the quotient of the `z`-line by the
deck group of that cover, and `d_{E_0}` equals `deg phi` divided by the degree of
`E_0^{chart} -> E_0`. Theorems 3.1-3.3 are statements about the chart and are
unaffected; only the numerical value of `d_{E_0}` in (10),(11) carries this
factor. Fixing it exactly requires the deck-character bookkeeping of H6/U1 and
is left OPEN here; the inequalities `d_{E_0} >= 1`, `D_{E_0} >= 1` are
unconditional.

## First gap

Sections 1-3 are complete. In section 4 the exact value of `d_{E_0}` depends on
the deck degree of the terminal chart (OPEN here). No H9/H10/JC2 statement is
proved.

## Controls

- `P=x,Q=y`, `(m,n)=(2,3)`: `Z={(0,0)}`, `mu=1`; the unique dicritical at
  infinity has `ord(x)=-2, ord(y)=-3, D=1, d=1`; (5) reads `1=1*1`; (6) reads
  `0+3+(-3)(1)=0`. Both PASS (checker, by explicit blow-up sequences).
- `(m,n,E)=(2,3,1)` contact data: `h=z^2+a`, `k=z^3+(3a/2)z` give
  `W=n h'k-m h k'=-3a^2`, a nonzero constant iff `a != 0`, and then `h,k` are
  coprime and squarefree, exactly as Theorem 3.3 predicts. The degenerate value
  `a=0` makes `W=0` and simultaneously makes both `h,k` non-squarefree: the two
  conditions coincide, as the theorem requires.
- Abhyankar `C=x^2y(y+1)^3, D=xy(y+1)`: `J(C,D)=C` is not a unit, so (T) cannot
  hold; the perfect-power leading form is not excluded by Theorem 3.3 in that
  case, and no contradiction arises. The theorem visibly uses
  `J=-h kappa w`-type constancy through `W in C^*`.
- R9-02 descended non-Keller control: `J(P,Q)=-beta e x y^4`, not a unit, so
  (T) fails; consistent.

## Checker

`check_r11_dicritical.py`: (i) reproves Lemma 1.2 by running explicit blow-up
sequences for several `(m,n)` and reading off `ord(P),ord(Q),d`; (ii) verifies
identities (5),(6) on explicit parametrized generic fibres for automorphism
fixtures; (iii) verifies Theorem 3.3 symbolically: solves the constant-Wronskian
system for small `(m,n,E)`, and checks coprimality, squarefreeness, the degree
of `phi`, the passport and Riemann-Hurwitz; (iv) verifies Theorem 3.2's
order computation symbolically in the chart.

## 5. Prediction vs. result (evidence discipline)

The frozen prediction P4 of `check_r11_dicritical.py` was: *the one-parameter
ansatz `h=z^{mE}+a` always admits a mate `k` with `W=n h'k-m h k'` a nonzero
constant.* **This prediction FAILED** for `(m,n,E)=(3,5,1)` and `(2,3,2)`; the
linear system for `k` is inconsistent there. It is not a failure of Theorem 3.3,
which is a one-way implication, but it records a real fact:

> the terminal angular data `(h,k)` is arithmetically rigid, not a free family.

After enlarging the search to monic `h` of degree `mE` with the `z^{mE-1}` term
removed and at most two further small integer coefficients, constant-Wronskian
pairs were found for `(2,3,1)`, `(2,5,1)`, `(3,4,1)`, `(2,3,2)`, `(2,7,1)` with
`W=-12, 30, -16, -9, -70`; none was found for `(3,5,1)` inside that grid. **No
non-existence is claimed for `(3,5,1)`**: the grid is bounded and the search is
not a proof. Every pair that WAS found satisfies all conclusions of Theorem 3.3
(coprime, squarefree, degrees `mE`/`nE`, `deg phi=mnE`,
`phi'=-W k^{m-1}/h^{n+1}`, passport and Riemann-Hurwitz with equality).

The open arithmetic question this exposes, and which the H9 lane should now ask
explicitly, is:

> **(NEAR-DZ EXISTENCE)** For which coprime `1<m<n` and `E>=1` does a pair
> `(h,k)` with `deg h=mE`, `deg k=nE` and `n h'k-m h k' in C^*` exist at all?

By Theorem 3.3 this is exactly the existence of a Belyi map of degree `mnE` with
passport `(m^{nE}; n^{mE}; ((m+n)E-1),1^{EK+1})`, `K=mn-m-n`. A proof that this
passport is UNREALIZABLE for the `(m,n,E)` forced by the H6/GGV corner machine
would close H9 outright without any source-row computation. This is a concrete,
finite, classical question (dessins d'enfants / Davenport-Zannier theory) and is
the single most promising new target this lane has produced.
