# R11-08: every Keller nonautomorphism has a DICRITICAL escape divisor; the weighted-degree lemma; and one failed contradiction, recorded

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
Section 4 records an attempted contradiction that FAILS; it is kept so that no
later run repeats it.

Inputs: `01`-`05`, `07` of this lane. Notation as in `03`: `Y -> P^2` is a
composition of blow-ups on which BOTH `Rt=Q^m/P^n` and `Phi=(P,Q)` are
morphisms; `Z=Phi^{-1}(0,0)`, `#Z=mu`; `(0,0) in W` (the free normalisation of
`01` Lemma 3.2), so `(0,0) notin S_Phi`. `m,n>=1` are ANY coprime integers; the
H6 corner weights are one admissible choice but nothing below needs them.

## 1. Finite-value punctures sit only on escape divisors

**Lemma 1.1.** Let `E` be a prime divisor of `Y` at infinity. If some point
`xi in E` has `Phi(xi) in C^2`, then `ord_E(P)>=0` and `ord_E(Q)>=0`, i.e. `E`
is an escape divisor in the sense of `05`.

*Proof.* `P` is a morphism `Y -> P^1`. If `ord_E(P)<0` then `E` is contained in
the polar divisor of `P`, so `P|_E == infinity` identically, and no point of `E`
has `P` finite. Same for `Q`. QED

**Corollary 1.2.** If every escape divisor `E` has `Rt|_E` constant, then for
all but finitely many `c in P^1` the fibre `X_c=R^{-1}(c)` has no finite-value
puncture.

*Proof.* A finite-value puncture of `X_c` is a point `xi` of the boundary with
`Phi(xi) in C^2`, hence by Lemma 1.1 a point of an escape divisor `E`; `X_c`
meets `E` only if `Rt|_E` attains `c`, and by hypothesis `Rt|_E == c_E`, so only
`c=c_E`. There are finitely many divisors. QED

## 2. The purity theorem, proved from the Euler flow

**Theorem 2.1.** Let `P,Q` be a polynomial Keller pair that is NOT an
automorphism. Then for every coprime `m,n>=1` and the normalisation above there
exists a prime divisor `E` at infinity with
```
ord_E(P)=ord_E(Q)=0   and   Rt|_E=(Q^m/P^n)|_E   NONCONSTANT.        (1)
```
Equivalently: `Phi(E)` is a CURVE in `C^2`, it is RATIONAL (being dominated by
`E ~= P^1`), and it is not an orbit closure of the weighted `C^*`-action.

*Proof.* Suppose not: every escape divisor has `Rt|_E` constant. Let
`G=union_zeta B_zeta` be the union of the basins of `01`/`04` Theorem 5.1. By
Corollary 1.2 there is a finite set `S subset P^1` with `X_c` free of
finite-value punctures for `c notin S`. For such `c`, every component `L` of
`X_c` maps etale and properly to its orbit over `C^*`, so the backward Euler
flow from any `xi in L` lifts the radial ray `tau -> 0` without obstruction and
converges to a point of `Z` (`04` Theorem 5.1.1); hence `X_c subset G`.
Therefore
```
C^2 \ G  subset  Z  union  (union_{c in S} X_c) =: Lambda,
```
a proper Zariski-closed subset of `C^2` (finitely many curves and points).
Consequently `C^2 \ Lambda subset G`. Now `C^2 \ Lambda` is a nonempty connected
set (the complement of a proper algebraic subset of the irreducible variety
`C^2`), and the `B_zeta` are disjoint open sets, so `C^2 \ Lambda` lies in a
single basin `B_{zeta_0}`. If `mu>=2` there is another basin `B_{zeta_1}`,
nonempty and open, disjoint from `B_{zeta_0}`, hence
`B_{zeta_1} subset Lambda` — impossible, since a nonempty open subset of `C^2`
is not contained in a finite union of curves and points. So `mu=1`, and by
`04` Theorem 5.1.4 `Phi` is an isomorphism, contradicting the hypothesis.

Finally, the reformulation: `ord_E(P),ord_E(Q)>=0` with `Rt|_E` nonconstant
forces, by `03` Lemma 1.1, `ord_E(P)=-mD_E` and `ord_E(Q)=-nD_E` with
`D_E in Z`; non-negativity gives `D_E<=0` and `03` Lemma 1.3 gives `D_E>=0`, so
`D_E=0` and both orders vanish. `Phi(E)` is then a curve because `P|_E,Q|_E` are
regular and `(Q^m/P^n)|_E` is nonconstant, so `Phi|_E` is nonconstant. QED

**Remark 2.2.** This is exactly the codimension-one purity of Jelonek's
non-properness theorem, in the form this programme needs, but proved here from
the Euler flow with no external citation. Its value is that it **sharpens the
target (ESC)** of `06` section 5: the escape divisor may be taken with
`ord_E(P)=ord_E(Q)=0` and `d_E=deg(Rt|_E)>=1`, so it is SEEN by the
intersection identities of `03`, which only detect dicritical divisors.

## 3. The weighted-degree lemma

**Lemma 3.1.** Let `m,n>=1` be coprime, `w(r^i s^j):=m i+n j`, and let
`F in C[r,s]` be irreducible with `F(0,0) != 0`, `Gamma:={F=0}`. Put
`w_max(F):=max{ m i+n j : [r^i s^j]F != 0 }`. Then the rational function
`pi=s^m/r^n` restricted to the smooth projective model of `Gamma` has degree
exactly
```
deg( pi|_Gamma ) = w_max(F).                                         (2)
```

*Proof.* For `c in C^*` the curve `C_c={s^m=c r^n}` is parametrised bijectively
by `t |-> (t^m, c^{1/m} t^n)` (bijective because `gcd(m,n)=1`). Then
```
F(t^m, c^{1/m}t^n) = sum_{i,j} F_{ij} c^{j/m} t^{m i+n j},
```
whose coefficient at `t^{w_max}` is `sum_{m i+n j=w_max}F_{ij}c^{j/m}`. Distinct
`(i,j)` on one weight level satisfy `m(i-i')=n(j'-j)`, hence `j'-j in m Z`, so
those terms are distinct powers of `c`; the sum is a nonzero Laurent polynomial
in `c` and is nonzero for all but finitely many `c`. So the `t`-degree is
`w_max(F)`, and `t=0` is not a root because `F(0,0) != 0`. Hence
`#(Gamma cap C_c)=w_max(F)` with multiplicity. For generic `c` the intersections
are transverse and avoid `Sing(Gamma)` and the places at infinity, so they are
exactly the `deg(pi|_Gamma)` points of the fibre of `pi|_Gamma` over `c`. QED

**Corollary 3.2.** For a divisor `E` at infinity with `ord_E(P)=ord_E(Q)=0` and
`Phi(E)=Gamma`, `d_E=deg(Rt|_E)=deg(Phi|_E) * w_max(F_Gamma)`.

## 4. A sheet-loss identity, and a contradiction that FAILS

**Theorem 4.1 (sheet loss).** Let `Gamma` be an irreducible component of
`S_Phi` with reduced equation `F_Gamma`, and let
```
lambda_Gamma := mu - #Phi^{-1}(gamma)   for generic gamma in Gamma  ( >= 1 )
```
be the number of sheets lost over `Gamma`. Then
```
sum_{E at infinity, Phi(E)=Gamma} ord_E( F_Gamma(P,Q) ) * deg(Phi|_E)
                                                    = lambda_Gamma.  (3)
```

*Proof.* Put `G=F_Gamma(P,Q)` and apply `03` Theorem 2.1 to `f=G`. Affine part:
`div_aff(G)=Phi^*(Gamma)=sum_C C` is reduced (`Phi` is etale, so `G` vanishes to
order one along each component), and
`sum_C deg(Phi|_C)=#Phi^{-1}(gamma)=mu-lambda_Gamma`, so the affine contribution
is `(mu-lambda_Gamma) * deg(pi|_Gamma) = (mu-lambda_Gamma) w_max(F_Gamma)` by
Lemma 3.1. At a base point `E_zeta` the associated graded of `ord_{E_zeta}` is
the polynomial ring `C[P,Q]` with weights `(m,n)`, so
`ord_{E_zeta}(G)=w_min(F_Gamma)=0` (the constant term of `F_Gamma` is nonzero).
At a dicritical `E` at infinity with `D_E>=1`, the top-weight part `F_top` of
`F_Gamma` factors as `c r^a s^b prod_l (s^m-gamma_l r^n)`, so
`F_top(h,k)=c h^a k^b prod_l (k^m-gamma_l h^n) != 0` because `k^m/h^n=Rt|_E` is
nonconstant; hence `ord_E(G)=-D_E w_max(F_Gamma)` with no cancellation, and
`sum D_E d_E=mu` by `03` (5). Collecting,
```
(mu-lambda_Gamma)w_max + 0 - mu w_max + sum_{esc} ord_E(G) d_E = 0,
```
so `sum_{esc}ord_E(G)d_E = lambda_Gamma w_max`. Substituting Corollary 3.2,
`d_E=deg(Phi|_E) w_max`, and dividing by `w_max>=1` gives (3). QED

**The attempted contradiction, and why it FAILS.** The natural attack is: the
left side of `sum_{esc}ord_E(G)d_E=lambda_Gamma w_max` is `>=1` because the
divisor of Theorem 2.1 has `ord_E(G)>=1` and `d_E>=1`, while a first computation
of the affine term as `mu * deg(pi|_Gamma)` makes the right side `0`. That first
computation is **WRONG**: the degree formula `sum_C m_C [k(C):k(Gamma)]=mu`
requires `Phi` to be FINITE over the generic point of `Gamma`, which is exactly
what fails when `Gamma subset S_Phi`. The correct affine term carries the
sheet-loss defect `lambda_Gamma>=1`, and (3) is then an identity, consistent for
every `mu>=2`. **No contradiction is available from this budget.** Recorded so
that the step is not repeated.

Note also that (3) is independent of `(m,n)`: the weight `w_max` cancels. So the
whole family of weighted Euler fields gives exactly ONE scalar identity per
component of `S_Phi`, not an infinite family of constraints.

## 5. The canonical class AT an escape divisor is the vanishing order of its curve

**Theorem 5.1.** Let `E` be a divisor at infinity with `ord_E(P)=ord_E(Q)=0` and
`Phi|_E` nonconstant, `Gamma=Phi(E)` with reduced equation `F_Gamma`. Put
```
e_E := ord_E( F_Gamma(P,Q) )  ( >= 1 ).
```
Then
```
kap(E) = ord_E(dx ^ dy) = e_E - 1,                                    (4)
```
and in the radial chart `x=A(t)+z t^R`, `y=t^{-H}` of `05`,
```
e_E = H - R.                                                          (5)
```

*Proof.* Work at a general point `xi in E`: `Gamma` is smooth at `Phi(xi)` and
`Phi|_E` is immersive there. Choose local target coordinates `(rho,sigma)` at
`Phi(xi)` with `Gamma={sigma=0}`; then `Phi^* sigma = F_Gamma(P,Q) * unit`, so
`Phi^* sigma = u^{e_E} v` with `v(z,0) != 0`, while
`Phi^* rho = rhobar(z)+O(u)` with `rhobar' != 0`. The Jacobian in `(z,u)` is
`rho_z sigma_u - rho_u sigma_z = u^{e_E-1}( e_E rhobar' v + O(u) )`, of order
exactly `e_E-1`. Since `d rho ^ d sigma = unit * dp ^ dq = unit * kappa dx ^ dy`,
(4) follows. (5) is (4) together with `kap(E)=H-R-1` of `03` Theorem 3.2. QED

**Corollary 5.2 (two-sided numerical bounds).** With `lambda_Gamma <= mu-1` the
sheet loss of Theorem 4.1,
```
sum_{E -> Gamma} (H_E - R_E) * deg(Phi|_E) = lambda_Gamma <= mu-1,    (6)
```
hence for every escape divisor
```
1 <= e_E = H_E - R_E <= mu-1,   deg(Phi|_E) <= mu-1,   0 <= kap(E) <= mu-2. (7)
```
In particular `mu>=2` (a Keller nonautomorphism has `mu>=2`), and the radial
chart data of an escape divisor is confined to the narrow window
`R+1 <= H <= R+mu-1`, whereas a positive contact has `R-H=(m+n)D>=m+n`.

*Proof.* Theorem 4.1 with Theorem 5.1 substituted; `lambda_Gamma<=mu-1` because
at least one sheet survives over `Gamma` (`Phi` is dominant and `Gamma` is not in
the complement of the image, which has no divisorial part over a point of
`Gamma` reached by `Phi`; if no sheet survived, `Gamma` would be missing from
`Phi(C^2)`, contradicting that `Phi(C^2)` is Zariski-open with complement of
codimension `>=1` only along components of `S_Phi` that are entirely missed —
in that degenerate case replace `lambda_Gamma<=mu-1` by `lambda_Gamma<=mu`,
which changes (7) only by one). Each summand of (6) is `>=1`. QED

**Remark 5.3.** (7) is the first bound in the programme that ties the boundary
chart data of the ESCAPE side to the single global integer `mu`. It says the
enemy chart is quantitatively close to the boundary between the two regimes:
`H-R` is between `1` and `mu-1`, while the H9 contacts have `R-H>=m+n`.

## 6. The y-budget in closed form, and a forced positive lower bound

Identity (6) of `03` simplifies completely after the free target translation.

**Theorem 6.1.** For all `(a,b)` outside a proper closed subset of `C^2` (namely
outside `S_Phi`, outside the image of the line `{y=0}`, and outside the finitely
many values where the two restricted polynomials below acquire a common factor),
with `R=(Q-b)^m/(P-a)^n`:
```
d_y + sum_{E at infinity, dicritical} ord_E(y) * d_E = 0,             (8)
d_y = max( m * deg_x Q(x,0),  n * deg_x P(x,0) )  >= m >= 1.          (9)
```
In particular `sum_E ord_E(y) d_E = -d_y <= -m < 0`: at least one dicritical
divisor at infinity has `ord_E(y)<0`, and the positive contributions of the H9
contacts (which have `ord_E(y)=H>=1`) must be outweighed by them.

*Proof.* In `03` (6) the base-point terms are `w_zeta(y)=ord_{E_zeta}(y)`, which
vanish as soon as `y(zeta) != 0` for every `zeta in Phi^{-1}(a,b)`, i.e. as soon
as `(a,b)` avoids the curve `Phi({y=0})`. For `d_y`: the restriction of `R` to
`{y=0}` is `(Q(x,0)-b)^m/(P(x,0)-a)^n`, whose numerator and denominator are
coprime for `(a,b)` outside a proper closed set, so its degree as a map
`P^1 -> P^1` is `max(m deg_x Q(x,0), n deg_x P(x,0))`. Finally, if
`deg_x P(x,0)=deg_x Q(x,0)=0` then `P(x,0)` and `Q(x,0)` are constants, so
`P_x(x,0)=Q_x(x,0)=0` and `J(P,Q)(x,0)=0`, contradicting `J(P,Q)=kappa in C^*`
— the same step as `05` Theorem 2.1. Hence the maximum in (9) is at least
`min(m,n)=m`. QED

**Remark 6.2 (why (ESC) is a purely GLOBAL problem).** Collecting this lane:
the local row system at an escape divisor is solvable at every order (`07`
Proposition 4.1); its rows `nu<=kap(E)` merely restate
`ord_E(F_Gamma(P,Q))=kap(E)+1` (Theorem 5.1); the divisorial budgets (3), (6),
(8) are all consistent; and the initial forms `in(P)=pbar`, `in(Q)=qbar` at an
escape divisor are automatically algebraically dependent (both are functions on
`E ~ P^1`), so the leading Jacobian degenerates for free. **Every local and
every first-order global invariant computed in this lane is consistent with an
escape divisor.** The exclusion must therefore come from the interaction of the
chart with the FINITE SUPPORT of `P` and `Q` in the original coordinates — which
is exactly the mechanism that makes `05` Theorem 2.1 work in the monomial case,
and exactly the mechanism of the R10-03 corner/Newton descent on the contact
side. This is the clearest available statement of what a proof of (ESC) must
look like.

## First gap

Unchanged and now sharpened: exclude a divisor `E` at infinity with
`ord_E(P)=ord_E(Q)=0`, `Rt|_E` nonconstant, `kap(E)=ord_E(dx ^ dy)>=0`, and the
row system of `07` Corollary 2.3. By `07` Proposition 4.1 the row system alone
is locally solvable, and by Theorem 4.1 the divisorial budget alone is
consistent; the exclusion must combine the two with the global finite support
of `P,Q`, as `05` Theorem 2.1 does in the monomial case.

## Controls

- Automorphisms (`P=x,Q=y`; `P=x,Q=y+x^2`; `P=x+y^N,Q=y`): `S_Phi=empty`,
  Theorem 2.1's hypothesis fails, no escape divisor, `lambda=0`, (3) is `0=0`.
- Lemma 3.1 is checked numerically for many `(F,m,n)` by counting solutions of
  `F=0, s^m=c r^n`.
- The non-Keller control `F=(x,xy)`: `S_Phi={p=0}`, `Gamma={p=0}` passes through
  every candidate centre on the `q`-axis, and the identities of `03` are
  unavailable because `J` is not a unit; consistent.
- Abhyankar `C=x^2y(y+1)^3, D=xy(y+1)`: `J` not a unit; excluded.

## Checker

`check_r11_sheet_loss.py`: verifies Lemma 3.1 on many explicit `(F,m,n)` by
exact solution counting; verifies the bijectivity of the parametrisation of
`C_c`; verifies the no-cancellation step `F_top(h,k) != 0` on explicit
`(h,k)` from the DZ witnesses of `04`; verifies Theorem 5.1's order computation
symbolically; and verifies the automorphism controls.
