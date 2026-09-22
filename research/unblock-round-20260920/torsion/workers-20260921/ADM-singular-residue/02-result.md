# Result: admission theorems for higher residue degree, singular normalizers and several primes

22 September 2026. Fable/Claude worker (Opus 5). **AUTHOR level; not
independently reviewed; no promotion.** Base `712cac15`. Scripts:
`check_controls.py` (sympy), `local_admission.py` (Sage library); runs in
`receipt.txt`. Companion: `01-target-and-bridge.md`.

Status in one line: no Keller source is excluded here. The output is an exact
list of necessary conditions for the three RED complements of the reviewed
smooth/residue-one/one-prime closures, each with a proof from reviewed inputs
or a short new argument, the Keller input of each condition located by an
explicit non-Keller control, and the smallest numerical instances that survive.

## 0. Notation and standing hypotheses

`F=(P,Q):X=A^2_C->T=A^2_C` polynomial Keller, `mu>1`; `pi:Y->T` the finite
normalization; `X=Y\M`, `M=M_1 u...u M_k`; `D=pi(M)=C_1 u...u C_l` complete;
`C_{i(j)}=pi(M_j)`; `alpha_j` = ramification index of `v_{M_j}` over
`O_{T,C_{i(j)}}`; `f_j=[C(M_j):C(C_{i(j)})]`; `Y_j=X u M_j`. Reviewed facts
used without further comment (C/201--202, C/126, BGV Cor 11.4(1)):
`M_j = A^1` (as a variety), the `M_j` are pairwise disjoint, `C_i^nu = A^1_t`
(image of `A^1` with one place at infinity), and `h_j:M_j=A^1_s -> C_{i(j)}^nu`
is a finite polynomial map of degree `f_j`. For a finite point `y in D`, the
analytic branches `beta` of `D` at `y` have multiplicities `m_beta`; a missing
point `z in M_j` over `y` has a distinguished branch `beta(z)` (C/126), a
local orbit `O_z` (the sheets converging to `z`), `f_z` := local degree of
`h_j` at `z`, `r_z` := retained sheets in `O_z`, and (source-index review §3)

    j_z = ind(meridian of beta(z) on O_z),   b_z := m_beta j_z - |O_z| + 1 >= 0.

`e_i = mu - d_i = sum_{j in J_i} alpha_j f_j`, `J_i = sum_{j in J_i}(alpha_j-1) f_j`,
`c_i = sum_{j in J_i} f_j`, `k_i = |J_i|`, `I_i = sum_{beta subset C_i}(m_beta-1)`.

**Lemma 0.1 (local identification; reconstructed, local).** For every missing
point `z in M_j`: the missing part of `O_z` has size `alpha_j f_z`, and
`j_z = (alpha_j - 1) f_z`. *Proof.* Over a point of `beta(z)` near `y`, the
sheets of `O_z` that lie in `M` are exactly the points of `M_j` near `z`
over that point; there are `f_z` of them (local degree of `h_j`), and the
meridian of `beta(z)` permutes the `alpha_j` sheets over each of them as one
`alpha_j`-cycle (codimension-one ramification of `M_j`); the `r_z` other sheets
are retained and fixed. Hence `|O_z| = alpha_j f_z + r_z` and
`j_z = f_z(alpha_j - 1)`. (This is the H_B gate's Section 2 statement, reviewed
for irreducible `D`; the argument is local and uses nothing about `D`.)

**Identity (L) (reviewed via source-index review (D) + Lemma 0.1).**

    r_z = (m_beta - 1)(alpha_j - 1) f_z - (f_z - 1) - b_z,       b_z >= 0.   (L)

## 1. Reviewed inputs restated at their exact scope

* (K) [C/291 §§1--2, C/292, C/299]: if `beta(z)` is a smooth branch, then `Y`
  is smooth at `z`, the germ of `pi` at `z` is `(u,v) -> (u^{alpha_j}, v)`,
  `f_z = 1`, `r_z = 0`. C/299 verbatim: "For an immersed component, local
  smoothness and factorization through its normalization A1 make the residue
  map finite etale and hence degree one."
* (G) [H_B gate, irreducible `D`]: `mu-1=(I+1)J+k-B`, `B=sum_z b_z>=0`;
  pointwise (P): `n_y+(b_y-1-I_out)J+(b_y-1)c+R_out+B_out=1`; at a point with
  `b_y>=2`, `I_out<=b_y-1` the source is impossible unless `b_y=2, I_out=1`,
  in which case `k=1, f_1=1, n_y=0, R_out=B_out=0`.
* [source-index review, reducible `D` allowed]:
  `mu-1=sum_i(e_i+I_iJ_i)-sum_{(y,beta)}L_{(y,beta)}`, `L>=0`, with
  `sum_{z: beta(z)=beta} r_z=(m_beta-1)J_i-L_{(y,beta)}` and
  `L_{(y,beta)}=(c_i-t_{(y,beta)})+sum_z b_z`, `t` = number of missing points
  assigned to `beta`.
* BGV (dossier, theorem level; Thm 11.2 and pp. 52--54 re-read): Lemma 11.1;
  Thm 11.2 (1),(2),(3.a),(3.c),(5),(6),(7),(9); Cor 11.4(1),(2); Cor 11.8
  (5),(6),(7); Crit 10.7(2).
* Chart A.1--A.5 for smooth `Y_j` (reviewed PASS-WITH-SCOPE), and its review's
  reconstruction of the stabiliser/valuation criterion.
* Orevkov 1987, Domrina 2000: `mu` is not 2, 3, 4. Chau 1999 Thm 1.1 (registry
  AUDIT-CHAU99-VIT-T11) / Chau 2003 Cor 3 (route ledger): the complete
  nonproper set of a Keller non-automorphism is not simply connected.

## 2. Theorem A: residue-degree admission

**Theorem A.** Let `M_j` be a missing prime, `C=C_{i(j)}`, `h_j` as above.

(A1) If `z in M_j` lies over a smooth branch of `C` then `f_z=1`, `r_z=0`,
`Y` is smooth at `z`. If `alpha_j=1` then `f_z=1` for every `z`, so `f_j=1`.
In particular `f_j=1` whenever `C` is immersed (all branches smooth).

(A2) `sum_z (f_z-1) = f_j-1`, the sum running over the points of `M_j` lying
over SINGULAR branches of `C`. Hence: `f_j>=2` forces `alpha_j>=2` and a
singular branch on `C`; every branch point of `h_j` lies under a singular
branch; and if `C` has exactly one singular branch `beta_0`, over `t_0 in A^1_t`,
then `h_j^{-1}(t_0)` is one point `z_0`, `f_{z_0}=f_j`, and
`h_j(s)=t_0+kappa (s-s_0)^{f_j}` (pure power), every other point of `M_j`
being unramified.

(A3) At a branch point `z` (`f_z>=2`) with `m=m_{beta(z)}>=2`:
`r_z=(m-1)(alpha_j-1)f_z-(f_z-1)-b_z>=0` and
`|O_z|=alpha_j f_z+r_z<=m(alpha_j-1)f_z+1`.

*Proof.* (A1): first sentence is (K). If `alpha_j=1`, Lemma 0.1 gives `j_z=0`,
so `b_z=-|O_z|+1>=0` forces `|O_z|=1>=f_z`. (A2): `h_j` is a polynomial of
degree `f_j`, so its finite ramification is `deg h_j'=f_j-1`; the point
`t_0=h_j(z)` is a branch of `C` at `pi(z)` (the normalization separates
branches), and (A1) kills ramification over smooth branches. If `beta_0` is
the only singular branch, all `f_j-1` units of ramification sit over `t_0`:
with `h_j^{-1}(t_0)={z_1,..,z_p}`, `sum f_{z_i}=f_j` and
`sum (f_{z_i}-1)=f_j-1` give `p=1`; a polynomial with a single finite critical
value at which it is totally ramified is `t_0+kappa(s-s_0)^{f_j}` (its
derivative has a single root). (A3) is (L) with `r_z>=0`. QED

*Remark.* (A1)--(A2) use only reviewed inputs and Riemann--Hurwitz. (A3) adds
nothing beyond (L); the real local content is in Theorem D below.

## 3. Theorem B: singular `Y_j` in chart data

Fix `j`, write `alpha=alpha_j`, `e:=alpha`, and choose a polynomial coordinate
`x` (member of a coordinate system `(x,y)` of `A^2`) with `v_{M_j}(x)=-q<0`
(exists by Lemma 11.1; `y` need NOT have a pole, see (B4)). `Y_j` is affine
(Cor 11.4(2)) and sphere-like; `x:Y_j->P^1` is an `A^1`-fibration as in
Thm 11.2(1) with `x^{-1}(infinity)=q M_j`.

**B0 (chart without smoothness).** Let `Y~` be the normalization of
`Y_j x_{P^1_x, x=w^q} P^1_w`, `G=mu_q` acting by `w -> zeta w`. Then:
`Y~ -> Y_j` is finite, etale over `{x != 0}` and at the generic point of `M_j`;
`Y~` contains `A^2_{w,y}` with complement `s` disjoint lines `L_0,...,L_{s-1}`
permuted transitively by `G`, `s | q`; `Y~_0 := A^2_{w,y} u L_0` is affine and a
Zariski-locally trivial `A^1`-bundle over `P^1_w`; hence there is a chart
`(c,u)`, `u=1/w`, on `Y~_0` near `L_0={u=0}` with

    x = u^{-q},   y = u^n (c - beta(1/u)),   beta(w) = sum_{k>=1} b_k w^k in wC[w],

`beta` defined modulo `w^n C[w^q]` (`y -> ay+p(x)`, `c -> c+gamma(u)`), some
`b_k != 0` with `1<=k<=n-1`, and `n = q + e`.

*Proof.* Etaleness at the generic point of `M_j`: in `O_{Y_j,M_j}` (a DVR
with uniformizer `pi`), `1/x = pi^q v` with `v` a unit, so `rho := 1/(w pi)`
satisfies `rho^q = v`; adjoining a `q`-th root of a unit is etale in
characteristic zero. The rest is BGV's proof of Thm 11.2(3.a),(3.c),(5)--(7),
p. 53--54, read for `Sigma=x`, `c: w -> w^q`: the fibre of `Y~ -> P^1_w` over
`infinity` is reduced with `s` components `Y_i`, `s|q`, each `X_i := Y~ \
(union of the other components)` is affine (Nagata) and "an `A^1`-line bundle
over `C`" ([KM] Thm 1, [BCW1] Thm 4.4 as cited there), and `Y~ = union X_i`.
The affine part of `Y~` is the normalization of `A^2 x_{A^1} A^1 = Spec
C[w,y]`, already normal, so `X_0 = A^2_{w,y} u L_0 = Y~_0`. An `A^1`-bundle
over `P^1_w` trivial over `A^1_w` (with fibre coordinate `y`) and over
`A^1_u` (fibre coordinate `c`) has transition `y = a(u)c+b(u)` with `a in
C[u,u^{-1}]^*`, `b in C[u,u^{-1}]` (automorphisms of `A^1` over a domain are
affine); rescaling `c` gives `a=u^n`, and `c -> c+gamma(u)` removes the
terms `u^m`, `m>=n`, of `b`, leaving `y = u^n c - sum_{k>=1} b_k u^{n-k}`. The
freedom `y -> ay+p(x)` changes `beta` by elements of `w^n C[w^q]`. Nontrivial
torsor (some `b_k != 0`, `1<=k<=n-1`) is the affineness of `Y~_0` exactly as in
the reviewed A.2 (the trivial torsor is the total space of `O(-n)`, which
contains the zero section). Finally `n=q+e`: `dx ^ dy = -q u^{n-q-1} du ^ dc`
(A.3, an identity of Laurent polynomials), `Y~_0 -> Y_j` is etale at the
generic point of `L_0`, so `ord_{M_j}(dx ^ dy)=n-q-1`; `dP ^ dQ = kappa dx ^
dy` and the tame codimension-one different give `ord_{M_j}(dP ^ dQ)=e-1`.
None of this uses smoothness of `Y_j` or `f_j=1`. QED

**B1 (stabiliser and primitivity).** Put `g := gcd(q, {n-k : b_k != 0})`.
The stabiliser `G_0` of `L_0` in `G` is the subgroup of order `g`, generated
by `sigma := (w -> eta w)`, `eta := zeta^{q/g}`; it acts on the chart by

    sigma: (c,u) -> (eta^n c, eta^{-1} u),                                   (S)

and `s = q/g`. The data are primitive: `gcd(q, n, {k : b_k != 0}) = 1`,
equivalently `gcd(g,n)=1`.

*Proof.* `c = w^n y + beta(w)`, so `sigma_i^*(c) = zeta^{in} c + sum_k b_k
(zeta^{ik}-zeta^{in}) w^k` (checked symbolically, `check_controls.py` Part 1).
The chart `i` has central-line valuation `v_{beta^{(i)}}`, `beta^{(i)}_k =
zeta^{i(n-k)} b_k`, and `b -> v_b` is injective (chart review, Section 1);
so `sigma_i` fixes `L_0` iff `q | i(n-k)` for all `k` with `b_k != 0`, i.e. iff
`(q/g) | i`. On such `i` the correction term vanishes and (S) follows with
`i=q/g`. If `d := gcd(g,n) > 1`, then `sigma^{g/d}` acts on `L_0` by
`c -> eta^{ng/d} c = c`: it fixes `L_0` pointwise, so `Y~ -> Y_j` would be
ramified along `L_0`, contradicting B0. Hence `gcd(g,n)=1`; and
`gcd(g,n)=gcd(q,n,{n-k})=gcd(q,n,{k})`. QED

**B2 (the singular point).** `Y_j` is smooth along `M_j` iff `g=1`. If
`g>=2`, `Sing(Y_j)` is the single point `z_s` = image of `(c,u)=(0,0)`, and

    (Y_j, M_j, z_s) = (C^2_{c,u}, {u=0}, 0) / (Z/g),   generator (u,c) -> (eps u, eps^{-e} c),

`eps` a primitive `g`-th root of unity: a cyclic quotient singularity of type
`1/g(1, -e mod g)`, with no pseudo-reflection in the group, and with the
reduced preimage of `M_j` the smooth curve `{u=0}`.

*Proof.* BGV p. 54: `Sing(X) subset {Sigma_1(P_i)}` where `P_i` is the unique
point of `Y_i` with nontrivial stabiliser, the stabiliser being `G_i` of order
`q/s`; points of `L_0` with trivial stabiliser have local rings identified
with those of `Y~`, hence smooth. By (S) and `gcd(g,n)=1` the action of `G_0`
on `L_0=A^1_c` is `c -> eta^{n i'} c`, faithful, with the single fixed point
`c=0`. On the chart the generator is `diag(eta^n, eta^{-1})` in `(c,u)`;
writing `eps=eta^{-1}` and using `eta^n = eta^{q+e} = eta^e` (`g|q`) gives the
stated form; both eigenvalues of every nontrivial element differ from `1`
(`gcd(g,n)=1`), so the quotient is a genuine cyclic quotient singularity and
`Y_j` is singular iff `g>=2`. QED

**B3 (Keller arithmetic).** With `g>=2`:
(i) `g | q`; (ii) `g | (e-k)` for every `k` with `b_k != 0` (all exponents of
`beta` are congruent to `e` mod `g`); (iii) `gcd(g,e)=1`; (iv) `g <= e-1`.
Hence `2 <= g <= e-1`, and in particular `alpha_j=2` forces `Y_j` smooth.

*Proof.* (i),(ii): `g | q` and `g | n-k = q+e-k`. (iii): `gcd(g,e) =
gcd(g,n-q) = gcd(g,n) = 1` by B1. (iv): `Pi := F o theta in C[c,u]^2`
(`P,Q in O(Y_j)` and (A.2.1), as in the reviewed A.4) is `G_0`-invariant, and
`Jac_{(u,c)}(Pi) = kappa (-q) u^{e-1}` (chain rule with B0). The monomial
`u^{e-1} c^0` of `Jac(Pi)` receives contributions only from pairs
`(u^r, u^{r'} c)` of monomials of `(P,Q)` with `r+r'=e`, `r>=1` (a constant
has zero derivative). `G_0`-invariance of a monomial `u^r c^s` means
`g | (ns - r)`: so `g | r`, hence `r>=g`, and `r' == n == e (mod g)`; `r'=0`
would need `g | n`, impossible, so `r'>=1` and `e = r+r' >= g+1`. QED

**B4 (pole orders).** `g` divides `-v_{M_j}(u')` for EVERY polynomial
coordinate `u'` with a pole along `M_j`. Not every coordinate has a pole: in
the chart, `v_{M_j}(y) = n - k_max` where `k_max = max{k : b_k != 0}`; if
`k_max < n` then `y` is regular on `Y_j` and vanishes along `M_j` (this happens
in the classical control `(x, xy^2-y)`, where `x|_M = 0`, and in the `F_e`
family, where `y` is regular along `M`).

*Proof.* Thm 11.2(3) is stated for any `A^1`-fibration as in (1), and the
proof of (1) (p. 53) produces one from every coordinate `u'` with
`u'|_{M_j}=infinity`, with `q(u') = -v_{M_j}(u')` (fibre over infinity =
polar divisor). The proof of (7) shows the singular point is the quotient of a
smooth germ by `G_i` of order `q(u')/s(u')`, acting freely off the point, so
`q(u')/s(u')` is the order of the local fundamental group of the link of
`z_s`, an intrinsic invariant, equal to `g`. Consistency in the chart: if
`k_max > n` then `y` has pole order `k_max - n` and `g | n-k_max` by (ii). QED

**B5 (position and the singular-point germ).** `z_s` lies over a singular
branch of `C_{i(j)}` (`m>=2`): by (K), `Y` is smooth at every point over a
smooth branch. In the one-bad sector `z_s` lies over the bad branch. The map
`Pi(c,0) = nu o h_j o (c -> c^g)`, where `nu:A^1_t -> C_{i(j)}` is the
normalization: the chart parametrizes the branch under `z_s` with local
degree `g f_{z_s}`, and `Jac(Pi) = -kappa q u^{e-1}` exactly; so Theorem D
(smooth-point admission) applies to `Pi` at `(0,0)` with `alpha=e` and
parametrization degree `g f_{z_s}`, subject additionally to `G_0`-invariance.

**B6 (smallest singular chart).** `(q,e,beta)=(2,3,w)`: `n=5`, `g=gcd(2,4)=2`,
primitive, `k=1 == 3 (mod 2)`, affine (`1<=1<=4`), type `1/2(1,1)` (an `A_1`
point), `Y_j = Y(2,5,w)/(Z/2)` with `Y~=Y~_0` (`s=1`). This is the unique
type allowed at `e=3` (`2<=g<=2`), in agreement with Theorem QS's list (QS2).
Theorem QS's congruence `q_QS == -e (mod n_QS)` is B2's `1/g(1,-e mod g)`;
QS's `n<e`, `gcd(n,e)=1` are B3(iii),(iv), here derived in the chart.

## 4. Theorem D: smooth-point local admission (index 2 and 3 exact)

Setting. `z in M_j` a smooth point of `Y` (or `(0,0)` on the cover chart of
B5 at a singular point), `alpha=alpha_j`, local coordinates `(u,c)` on `Y`
at `z` with `M_j={u=0}`, local coordinates on `T` at `y=pi(z)` adapted to the
branch `beta=beta(z)` of `D` (tangent line `{second coordinate = 0}`). Then
`pi=(P,Q)` with `gamma(c):=pi(0,c)=(gamma_1,gamma_2)`; after reparametrizing
`c` we may take `gamma_1=c^a`, `a=m f` (`m=m_beta`, `f=f_z`; `a=g f_{z_s}m`
in the B5 situation) and `gamma_2 = g_b c^b + g_{b+1} c^{b+1} + ...` with `b`
the least exponent with `g_b != 0` and `a` not dividing `b` (terms `c^{la}`
are removed by `y -> y - const x^l`); then `b = n_1 f` with `n_1` the first
characteristic exponent of `beta`. Keller gives `det D(P,Q) = u^{alpha-1}
times unit` at `z` (the divisor of `dP ^ dQ` near `z` is `(alpha-1)M_j`).
Write `P=sum_k u^k P_k(c)`, `Q=sum_k u^k Q_k(c)`, and

    E_k := sum_{i+j=k} ( i P_i Q_j' - j P_i' Q_j ),   det D(P,Q) = sum_k u^{k-1} E_k.

**D0 (recursion).** The Keller condition at `z` is `E_k == 0` for `k<alpha` and
`E_alpha(0) != 0`. With `ghat_2 := gamma_2'/c^{a-1}` and
`S_k := sum_{i+j=k, i,j>=1}(i P_i Q_j' - j P_i' Q_j)`, the equation `E_k==0`
reads `c^{a-1}(P_k ghat_2 - a Q_k) = -S_k/k` and is solvable iff
`c^{a-1} | S_k`, with general solution

    P_k = a lambda_k,   Q_k = lambda_k ghat_2 - T_k/a,   T_k := -S_k/(k c^{a-1}),

`lambda_k` an arbitrary power series. In particular `(P_1,Q_1) = lambda_1
(a, ghat_2)` is parallel to `gamma'`. For `a>=2` (singular `gamma`),
`E_alpha(0) = sum_{i+j=alpha, i,j>=1}(i P_i Q_j' - j P_i' Q_j)(0)`, which
depends only on finitely many jets of `lambda_1,...,lambda_{alpha-1}`;
existence of the germ is therefore decidable by a radical-membership test
(`local_admission.py`, exact over `Q`).

**D1 (index 2).** For `alpha=2` and `a>=2` a germ exists iff `b=a+1`. Hence at
every smooth point `z` of `Y` with `alpha_j=2` over a singular branch:
`f_z=1` and `n_1=m+1`, i.e. the branch is equisingular to `y^m=x^{m+1}`
(`(2,3)` for `m=2`, `(3,4)` for `m=3`, ...). Combined with B3(iv): an
index-two prime has `Y_j` smooth, `f_j=1`, and every singular branch of
`C_{i(j)}` is of type `(m,m+1)`.

*Proof.* `S_1=0`, so `(P_1,Q_1)=lambda(a,ghat_2)`, and `E_2(0) = (P_1Q_1' -
P_1'Q_1)(0)` (the terms `2P_2Q_0'`, `-2P_0'Q_2` vanish at `0` as `gamma'(0)=0`)
`= (a lambda (lambda ghat_2)' - a lambda' lambda ghat_2)(0) = a lambda(0)^2 ghat_2'(0)` with
`ghat_2 = b g_b c^{b-a} + ...`, so `ghat_2'(0) = b g_b [b-a=1]`. QED

**D2 (index 3).** For `alpha=3` and `a>=2` a germ exists iff

    (a,b) in { (3,4) } u { (a, 2a+1) : a>=2 } u { (a, 2a-2) : a>=4 }.

Consequently `f_z in {1,2}`; `f_z=2` iff `(m,n_1)=(m,2m-1)` (`(2,3)`, `(3,5)`,
`(4,7)`, ...); `f_z=1` iff `(m,n_1) in {(3,4)} u {(m,2m+1)} u {(m,2m-2): m>=4}`.
At a singular point with `e=3` (so `g=2` by B3): `g f_{z_s} m = a` even and
`b=2 n_1 f_{z_s}` even force `(a,b)=(a,2a-2)`, hence `f_{z_s}=1` and the branch
under `z_s` is `(m,2m-1)`, `m>=2`.

*Proof.* `S_2 = P_1Q_1'-P_1'Q_1 = a lambda_1^2 ghat_2'`, so
`T_2 = -(a/2) lambda_1^2 ghat_2'/c^{a-1}` needs `c^{a-1} | lambda_1^2 ghat_2'`.
Write `lambda_1 = c^s mu` (`mu(0) != 0`), `ghat_2' = c^{b-a-1} nu`
(`nu(0)=b(b-a)g_b != 0`), `T_2 = K c^t`, `K=-(a/2)mu^2 nu`, `t=2s+b-2a>=0`.
Since `gamma'(0)=0` and `ghat_2(0)=0`,
`E_3(0) = 3a lambda_1(0)lambda_2(0)ghat_2'(0) + (-lambda_1 T_2' + 2 lambda_1' T_2)(0)`.
Case `b>=a+2` (`ghat_2'(0)=0`): the first term vanishes; `lambda_1T_2'` and
`2lambda_1'T_2` have order `s+t-1` (if `s,t>=1`), so `E_3(0)!=0` needs
`s+t<=1`: `(s,t)=(1,0)` gives `b=2a-2` and `E_3(0)=2mu(0)K(0)!=0`; `(s,t)=(0,1)`
gives `b=2a+1` and `E_3(0)=-mu(0)K(0)!=0`; `(0,0)` would need `b=2a`, excluded
by `a` not dividing `b`. Case `b=a+1` (`ghat_2'` a unit): `2s>=a-1>=1` forces
`s>=1` (as `a>=2`), the first term vanishes, and `E_3(0)!=0` needs `t=0`, `s=1`,
i.e. `a=3`. Realizing germs (exact Jacobians in `local_admission.py`):
`(2,5)`: `(c^2+2u, c^5+5uc^3+15/2 u^2c)`, `J=15u^2`; `(3,4)`:
`(c^3+3uc, c^4+4uc^2+2u^2)`, `J=-12u^2`; `(4,6)`=`(2,3)` with `f=2`:
`(c^4+uc, c^6+3/2 uc^3+3/8 u^2)`, `J=-3/4 u^2`, which is also invariant under
`(c,u)->(-c,-u)`, i.e. a valid B5 germ for `(q,e,beta)=(2,3,w)`. The
divisibility claims `f_z | a, b` with `(a,b)` in the list give the `f_z` cases. QED

**D3 (evidence, `alpha=4,5`).** The oracle (`receipt.txt`) gives, for the
adapted pairs tested: `alpha=4`: admissible `(a,a+1)` for all `a<=8`,
`(a,3a+1)` and `(a,3a-3)`; `alpha=5`: `(5,6)`, `(a,4a+1)`, `(6,20)`, `(6,10)`,
and NOT `(2,3),(3,4),(4,5),(6,7),(2,7),(3,7),(4,6),(6,9),(8,12)`. Rows with
`a | b` in the table are non-adapted and carry no information; the row
`(7,8,5)` hit the jet truncation (`max jet = L`) and is undecided. No general
formula is claimed for `alpha>=4`. The alpha-3 list of D2 is reproduced by the
oracle on all tested rows.

**D4 (local degree; evidence).** For the realizing germs the local degree
`N_z=|O_z|=dim C{u,c}/(P,Q)` is `3` (`(2,3)`, `alpha=2`), `5` (`(2,5)`, `alpha=3`),
`6` (`(3,4)`, `alpha=3`), `8` (`(4,6)`, `alpha=3`); by (L) these have
`b_z = 0, 0, 1, 1` respectively. Other germs of the same type may have other
`N_z`; the germ is not unique.

## 5. Theorem C: several primes and reducible `D`

**C1 (per-prime admission).** The `M_j` are pairwise disjoint (Cor 11.4(1),
C/126); each `Y_j` is an affine sphere-like surface, so Theorems A, B, D
apply to each `j` separately with its own `(q_j, n_j, beta_j, g_j)`;
`|Sing(Y)| = #{j : g_j>=2} <= #{j : alpha_j>=3}` (Cor 11.8(5),(6) and B3).

**C2 (global ledger, reducible `D`; author, from reviewed inputs).**

    mu - 1 = sum_i [ (I_i+1) J_i + k_i ] - B,    B = sum_z b_z >= 0.        (G')

*Proof.* In the reviewed identity `mu-1=sum_i(e_i+I_iJ_i)-sum L_{(y,beta)}`,
`L_{(y,beta)} = (c_i - t_{(y,beta)}) + sum_z b_z` and `c_i - t_{(y,beta)} =
sum_{z over beta}(f_z-1)` (Lemma 0.1: each assigned `z` accounts for `f_z` of
the `c_i` missing cycles). Summing over the branches of `C_i` and using
Theorem A2 for each `j in J_i`: `sum_beta (c_i - t_beta) = sum_{j in J_i}
(f_j-1) = c_i - k_i`. Substitute `e_i = J_i + c_i`. QED

**C3 (pointwise, reducible `D`).** For a finite point `y`, with `b_{y,i}` the
number of branches of `C_i` at `y`, `I_{i,out}=I_i - (contribution at y)`,

    n_y + sum_{i: y in C_i} [ (b_{y,i}-1) e_i - I_{i,out} J_i ] + R_out + B_out
        = 1 + sum_{i: y not in C_i} ( e_i + I_i J_i ).                       (P')

For irreducible `D` this is the reviewed (P). *Proof.* `n_y = mu - sum_{beta
at y} e_{i(beta)} - Delta_y` (C/126, C/287) and `mu-1 = sum_i e_i + Delta_y +
sum_{z != y} Delta_z` with `sum_{z != y} Delta_z = sum_i I_{i,out} J_i - R_out
- B_out`. QED

**C4 (consequences for irreducible `D`; reviewed gate + Chau).**
(i) If `D` is irreducible then `D` has a multibranch point: otherwise the
normalization `A^1 -> D` is a continuous proper bijection, hence a
homeomorphism, `D` is homeomorphic to `C`, and Chau 1999 Thm 1.1 (the map is
a covering over `T \ D`) makes `F` bijective, contradicting `mu>1`.
(ii) Hence, by (P): EITHER the boundary type `k=1`, `f_1=1`, `b_{y_0}=2`,
`I_out(y_0)=1`, `n_{y_0}=0`, `R_out=B_out=0` at some multibranch point `y_0`
(exactly one multiplicity-two branch away from `y_0`, all other branches
away from `y_0` smooth: the one-bad type, with `Y` possibly singular over the
bad branch), OR every multibranch point `y` satisfies `I_out(y) >= b_y >= 2`.
(iii) In particular, for irreducible `D`, `f_j>=2` or `k>=2` forces every
multibranch point to carry `I_out>=b_y>=2`: at least two singular branches
away from it, or one of multiplicity `>=3`.
(iv) At a node-type point (`b_y=2`, `I_y=0`, so `R_out=c-k`): (P) reads
`n_y + c + R_out + B_out = 1 + (I_out-1)J`, hence `2c - k <= 1 + (I_out-1)J`;
with `f_j>=2` for some `j` this needs `I_out>=2`, consistent with (iii).

**C5 (reducible `D`).** The extra term on the right of (P') is positive, and
no pointwise `k` or `f` constraint follows without further input; the
per-prime Theorems A, B, D and (G') remain. Chau 2003 Cor 3 still applies:
`D` is not simply connected, so some component has a multibranch point, or
two components meet in at least two points, or the incidence graph of
components has a cycle. All reviewed one-prime and two-prime closures assume
irreducible `D`; none applies to a reducible `D` with all components immersed
(where C/291--292 give `f_j=1`, `Y` smooth, `sum_j alpha_j = mu-1`).

## 6. Controls: where the Keller hypothesis enters (all exact, `check_controls.py`)

Non-Keller polynomial maps `A^2 -> A^2` with one missing prime `M=A^1`,
built from the chart of B0 with `Pi=F o theta` polynomial; each has finite
normalization `Y_1 = Y(q,n,beta)/G_0` and complete nonproper set exactly the
stated curve (both resultant leading coefficients computed).

| Control | `F=(P,Q)` (`H=x^2y+1`, `g_1=x^3y+x`) | chart `(q,n,beta)`, `g` | `mu` | `alpha` | `f` | curve, point under `(0,0)` |
|---|---|---|---|---|---|---|
| A | `(g_1^2+y, g_1^6)` | `(1,3,w)`, `g=1`, `Y` smooth | 18 | 2 | **2** | `V=U^3` smooth; `h` ramified over a SMOOTH branch |
| B | `(xH^2+y, x^3H^6)` | `(2,5,w)`, `g=2` (`A_1`) | 15 | 4 | 1 | `V=U^3` smooth; singular point of `Y` over a SMOOTH branch; `gcd(g,alpha)=2` |
| C | `(x^2H^4+y, x^3H^6+H^3)` | `(2,5,w)`, `g=2` (`A_1`) | 15 | 3 | 1 | `V^2=U^3`; `z_s` over the cusp; every B1--B5 condition satisfied |
| D | `(x^2H^4+y, x^3H^6+H^2)` | `(2,5,w)`, `g=2` (`A_1`) | 15 | 2 | 1 | `V^2=U^3`; `g=alpha`: violates B3(iv) and (iii) |
| E | `F_2=(g_1^2+y, g_1^3)` (R1-embedding C.2) | `(1,3,w)`, `g=1` | 9 | 2 | 1 | `V^2=U^3`; calibration, matches the reviewed values |

Jacobians: all nonconstant (printed in the receipt), i.e. only the constant
Jacobian is violated; every other structural hypothesis (finite normal `Y`,
`M=A^1`, one prime, `D` irreducible with `A^1` normalization) holds.
`ord_M(Jac F) = alpha + q - n` is `0,1,0,-1,0` for A--E: the Keller identity
`n=q+e` fails exactly when the Jacobian has a zero or pole along `M`.

What each control breaks:
* A breaks A1/A2 (`f=2` over an immersed curve, ramification over a smooth
  branch). Keller enters through (K): unramified cover of the branch
  complement; a non-Keller map has interior ramification, so the local cover
  at `z` is branched along the discriminant as well.
* B breaks B5 (singular point over a smooth branch) and B3(iii) (`gcd(g,alpha)
  = 2`). Keller enters through (K) and through `n=q+e` (B3(iii) needs
  `e=n-q`).
* C satisfies every necessary condition of Theorem B and of D2 (`(a,b)=(4,6)`
  at `alpha=3`): the conditions are realizable without Keller, so they are
  admission statements, not exclusions.
* D breaks B3(iv) (`g=2=alpha`) and B3(iii). Keller enters through the exact
  monomial Jacobian `Jac(Pi)=-kappa q u^{e-1}`.
* Char `p` (BGV Thm 2.4(2),(3), Ex. 20.3, dossier §7): regular normalizations
  with one ramified missing line and smooth irreducible `D=A^1` exist; every
  statement above that uses (K) (simple connectivity of the punctured branch
  complement) or Chau's covering theorem is characteristic-zero.

Keller-side checks: the deck-action identity, `g=|Stab|`, `faithful <=>
primitive` on 14 chart data including non-primitive `(4,6,w^2)` (which is the
pole-order-2 chart `(2,3,w)` in disguise), and the vanishing of the `u^k c^0`
coefficients of `Jac` for `k<g` on random invariant pairs for five `(g,n)`.

## 7. The RED admission list

Notation: `[k; alpha_j; f_j; g_j; D]`. Excluded means excluded by a reviewed
closure or by Theorems A--D above; "survives" means no reviewed statement and
nothing in this packet excludes it.

**S1: one prime, `f>=2`, `Y` smooth.** Necessary: `alpha>=3` (D1); `D`
irreducible with a multibranch point `y_0` having `I_out(y_0)>=b_{y_0}>=2`
(C4); the branch points of `h` (`f-1` of them, counted with multiplicity)
under singular branches admissible by Theorem D at index `alpha`; over the
other singular branches `f_z=1` admissible; `mu-1=(I+1)(alpha-1)f+1-B`.
Smallest survivor: `[1; 3; 2; 1; D = one node y_0 + one (2,3) branch (the
branch point, f_z=2) + one (2,5) branch (f_z=1)]`, `I=2`, `J=4`,
`mu = 14 - B`, and (P) at the node gives `n_{y_0}+B_out=2`, so `12<=mu<=14`.
(Two `(2,3)` branches are not possible: `(2,3)` with `f_z=1` is not admissible
at index 3.)

**S2: one prime, `Y` singular.** Necessary: `alpha>=3`, `2<=g<=alpha-1`,
`gcd(g,alpha)=1`, `g | q` and all pole orders, all exponents of `beta`
congruent to `alpha` mod `g` (B3, B4); `z_s` under a singular branch (B5);
the cover germ admissible (D) with parametrization degree `g f_{z_s}`; (C4).
Smallest survivor: `[1; 3; 1; 2; D = one node y_0 + one (2,3) branch]` (the
one-bad boundary type of C4, `k=1`, `f=1`, `n_{y_0}=0`, `R_out=B_out=0`), with
`z_s` an `A_1` point over the `(2,3)` branch, chart data with `q` even and all
exponents of `beta` odd (smallest `(q,e,beta)=(2,3,w)`, B6), `(G)`: `mu-1=2*2+1-0=5`, so `mu=6`, `|O_{z_s}|=5`,
`r_{z_s}=2`, `b_{z_s}=0`. Orevkov/Domrina do not reach `mu=6`; the reviewed
one-bad reduction (`v=1`, cusp `(2,2e-1)`) and both Stein-trace closures
assume `Y` smooth over the bad point and do not apply. The D2 germ `(c^4+uc,
c^6+3/2uc^3+3/8u^2)` has `|O|=4` (`b=1`), so the `b_{z_s}=0` local model
required here is not the one exhibited; its existence is open.

**S3: several primes.** (a) `D` irreducible: closed only for `k=2`, both
smooth residue-one primes, smooth `Y`, coprime frame (two-prime Stein trace).
Necessary otherwise: (C4)(iii) every multibranch point has `I_out>=b_y>=2`,
so `I>=2`; per-prime A, B, D; `(G)`. Smallest survivor: `k=3`, all
`alpha_j=2` (`f_j=1`, `Y` smooth by B3, all singular branches of type
`(m,m+1)` by D1), `J=3`, `mu = 3I + 7 - B` with `I>=2`.
(b) `D` reducible: nothing reviewed applies. Smallest survivor: `D=C_1 u C_2`
two smooth polynomial curves meeting in two points (e.g. `V=1` and `V=U^2`),
one prime over each, `f_j=1`, `Y` smooth, `alpha_1+alpha_2=mu-1`, `n_y=1` at
both intersection points (P'); `mu=5` with `(alpha_1,alpha_2)=(2,2)` or
`(3,1)` (`mu<=4` excluded by Orevkov/Domrina).

**Sectors closed by this packet alone (no Keller source excluded, but
parameter subsectors emptied):** `alpha_j=2` with `f_j>=2`; `alpha_j=2` with
`Y_j` singular; `alpha_j=3` with `f_z>=3` at a smooth point, or `g!=2`, or
`f_{z_s}>=2`; any `f_j>=2` over an immersed component; any singular point
over a smooth branch; irreducible `D` with `f_j>=2` or `k>=2` and a
multibranch point with `I_out<=b_y-1`; irreducible `D` without a multibranch
point.

## SCOPE

Theorems A, B, C, D are necessary conditions valid for EVERY polynomial
Keller map with `mu>1` (complete nonproper divisor, all primes, reducible `D`
allowed except where stated), at the evidence level of their inputs:
A1, (L), C2--C3 and D rest on C/126, C/201--202, C/291--292/299 and the
source-index review (all INDEPENDENT-PASS at their scopes) plus Lemma 0.1
(local, reconstructed); B rests on BGV Thm 11.2 (quoted, unregistered) and
the reviewed A.2--A.4 mechanism extended to singular `Y_j` (B0, author);
C4 rests on the reviewed H_B gate (irreducible `D`) and the registered Chau
theorem. Quantifier coverage: no Keller source is excluded. Parameter
subsectors emptied: listed at the end of Section 7 (index-two primes with
`f>=2` or singular `Y_j`; index-three primes with `f_z>=3`, `g!=2`,
`f_{z_s}>=2`; singular points or branch points over smooth branches;
irreducible `D` with `f>=2` or `k>=2` and a low-`I_out` multibranch point;
irreducible unibranch `D`).

## CONSUMER

(i) P0-CV / final assembly: the residual table of PLAN §2 ("residue degree
>1, singular Y, multiple primes") is replaced by the three explicit sectors
S1--S3 of Section 7 with their necessary conditions and smallest survivors.
(ii) P2-SQ: the singular-normalizer residual is now the chart family
`Y(q, q+e, beta)/(Z/g)` with B1--B5; a Floer/Stein replacement must start
from the cyclic quotient `1/g(1,-e mod g)`, `2<=g<=e-1`, `gcd(g,e)=1`, with
the smooth curve `{u=0}` as the preimage of `M_j`; the cover `Y~_0` is the
natural smooth model (its `Z/g`-quotient, not a rational blowdown).
(iii) H_A/H_B nodes: (G') and (P') extend `C_20260921_HB_RESIDUE_BRANCH_GATE`
to reducible `D`; C4 composes the reviewed gate with the registered Chau
theorem into "irreducible `D` needs a multibranch point with `I_out>=b_y`
unless one-bad"; D1--D2 feed the H_B local-core construction with the exact
branch types allowed at index 2 and 3.
(iv) The one-bad reduction (review-global-line) receives its singular
analogue (B5 + D2): at `e=3` the singular point sits over a `(m,2m-1)`
branch with `f_{z_s}=1`.

## MUTATION CONTROLS

1. Drop Keller: controls A (breaks A1/A2), B (breaks B5, B3(iii)), D (breaks
   B3(iv)); C shows the B/D conditions are realizable without Keller.
2. Drop primitivity: `(4,6,w^2)` has `gcd(g,n)=2`; it is not a chart of pole
   order 4 (the deck element `(c,u)->(c,-u)` fixes `L_0`), it is `(2,3,w)`.
3. Drop `a` not dividing `b` in D: `(a,2a)` rows are non-adapted; with
   `gamma_2=c^{2a}+c^{2a+1}` the `alpha=3` analysis would give a different
   verdict, which is why the exponent `b` is defined as the first one not
   divisible by `a`.
4. Drop irreducibility in C4: the two-component control of S3(b) has a cycle
   in `D` but no multibranch point; Chau's theorem is satisfied by the cycle,
   and (P') gives `n_y=1`, not a contradiction.
5. Replace the branch by a smooth one in D: `(a,b)=(1,n)` is excluded from
   the analysis (`gamma'(0)!=0`); (K) covers it and gives `f_z=1`.
6. Char `p`: BGV Thm 2.4(3) realizes a regular normalization with one
   ramified missing line over a smooth `D`; A1 and B5 fail there, as they
   must, since (K) uses `pi_1` of the punctured branch complement.

## RESIDUAL

Exactly S1, S2, S3 of Section 7:
`S1 = {[1; alpha>=3; f>=2; 1; irreducible D with a multibranch point y, I_out(y)>=b_y, branch points of h under D-admissible singular branches]}`,
smallest `[1;3;2;1; node+(2,3)+(2,5)]`, `12<=mu<=14`;
`S2 = {[1; alpha>=3; f; 2<=g<=alpha-1, gcd(g,alpha)=1, g | all pole orders; z_s under a singular branch with the cover germ D-admissible]}`,
smallest `[1;3;1;2; node+(2,3)]`, `mu=6`, `|O_{z_s}|=5` (local model with `b_{z_s}=0` not exhibited);
`S3 = {k>=2}` minus the reviewed two-prime class, smallest irreducible
`k=3`, `alpha=(2,2,2)`, `mu=3I+7-B`, `I>=2`; smallest reducible
`D = two smooth curves meeting twice`, `alpha=(2,2)` or `(3,1)`, `mu=5`.

## NON-CLAIMS

* No exclusion of any Keller source; no statement that S1, S2 or S3 is
  empty; no bound on `k`, `f_j`, `alpha_j` or `g_j` beyond those proved.
* D3 (`alpha>=4`) is evidence, not a theorem; no formula for the admissible
  `(a,b)` at `alpha>=4`.
* B0's chart for singular `Y_j` reuses BGV's "line bundle over C" and the
  reviewed A.2 mechanism; the primary sources [KM] Thm 1 and [BCW1] Thm 4.4
  were not read (same caveat as the chart review).
* Lemma 0.1 and (G'),(P') for reducible `D` are reconstructed, not reviewed.
* The `b_{z_s}=0` local model of the S2 survivor is not constructed; the
  T123 orbit/permutation realization of any survivor is not attempted.
* Theorem QS is cited for comparison only; nothing here depends on it.
* Chau 1999/2003 are used at the registry's quoted scope (the map is a
  covering over the complement of the complete nonproper set).

## Explicit imports (paths; blob ids in README.md)

C/126, C/201--202, C/287--288 (through the source-index review), C/291,
C/292, C/299; `review-source-index-663c97d4/review.md`;
`hb-universal-87a96fd9-astra/proof.md` and `review-hb-residue-c4eafdcd`;
`R1-embedding-E-in-Y/02-result.md` and `review-fable-chart-normal-form-20260921.md`;
`review-global-line-51b82ecf/review.md`; `bgv-2026-endomorphisms-dossier.md`;
`docs/literature-statements.yaml` (AUDIT-OREV87-T11, AUDIT-DOM00-T1,
AUDIT-CHAU99-VIT-T11); `docs/ramification-controls-normalization-singularities.md`.
