# P-S10-x-resultant: the x-resultant R(U,V;x) = Res_y(P-U, Q-V), its leading
# coefficient and its x-discriminant

Author route: executor for idea S10-x-resultant (Opus, 20 September 2026).
Repository `/home/ert/proj/jc2` used read-only.

**Status: PARTIAL.**  Four statements are PROVED-HERE (T1-T4 below), all of
them confirmed by EXACT-COMPUTATION on 20+ controls; one arithmetic
consequence is CONJECTURE; one naive form of T3 is REFUTED by an explicit
boundary control built for the purpose.

**What is new.**

1. `{R_0 = 0} = S_F` (CHAU04-C1) is re-proved here from scratch, in a
   *refined* form that the source statement does not contain: the **x-degree
   drop of `R` at a target point is exactly the missing weight**,
   `mu - deg_x R(b;.) = mu - |F^{-1}(b)|`, pointwise, for every `b`.  The
   Keller hypothesis enters twice and in named places (non-contraction; every
   local intersection multiplicity is 1).
2. `div(R_0) = sum_i P_i h_i` with `P_i = sum_{j over i} f_j p_j`, where
   `p_j = -v_{E_j}(x)` is the pole order of `x` along the missing divisor
   `E_j`.  So `R_0` reads the passport, with the pole orders as the new
   entries.
3. An exact valuation formula for `disc_x(R)` along a component of `S_F`, which
   splits into a *retained-collision* part and a *missing-sheet* part; in
   particular **`disc_x(R)` vanishes on `h_i` iff (`m_i >= 2` or `h_i` carries
   a retained x-collision)**, and the missing part is bounded below by
   `m_i(m_i-1)/max_j e_j`.
4. Chau's integer `M` of CHAU04-C1 is **identified and bounded**:
   `M = sum_i P_i m'_i` and `M <= gcd(deg P, deg Q) - 1`.  The unweighted
   shadow `sum_i m'_i <= K-1` reproduces exactly the Jelonek consequence; the
   weighted statement is strictly stronger, since `P_i >= 1` with equality
   only in the tamest passport.

**What this does NOT claim.**  No contradiction with the existence of a Keller
counterexample is derived.  `R_0` is a *detector* (`R_0` constant iff `F` is an
automorphism) and is treated as such: the content is in the multiplicities, not
in the vanishing.  The total degree of `disc_x R` is bounded here only by a
crude Sylvester count, which is far from the measured values (117 vs 25 on the
Briancon-shaped control), so the Bezout/Jelonek combination requested by the
task **does not** close on a passport constraint; the exact missing implication
is named in section 6.  No claim is made about `mu > 1` existing.

---

## 1. Setting and the genericity normalisation

`P,Q in B = C[x,y]`, `J(P,Q) = 1`.  `A = C[P,Q] ~ C[U,V]`, `K = Frac A`,
`L = Frac B`, `mu = [L:K]`.  `T = A^2 = Spec A`, `F = (P,Q): X = A^2 -> T`.
`Cbar` = integral closure of `A` in `L`, `Y = Spec Cbar`, `pi: Y -> T` finite,
`Spec B subset Y` open (Zariski), `Y \ Spec B = E_1 u ... u E_s`,
`h_j = pi(E_j)`, `e_j`, `f_j`, `S_F = u_i h_i`, `m_i = sum_{j: h_j = h_i} e_j f_j`,
`d_i = mu - m_i`, `Sigma = F^{-1}(S_F)`.  All as in `00-framework.md` section 1.

Let `sigma in GL_2(C)` act on the source, `(P,Q) |-> (P o sigma, Q o sigma)`.
This changes neither `A`, `K`, `L`, `mu`, `T`, `S_F`, `pi`, `e_j`, `f_j`, `m_i`
nor `h_i`; it changes `x` as an element of `L`, hence changes `R`.  Write
`n_P = deg_y P`, `n_Q = deg_y Q`.

**Definition.** `R(U,V;x) := Res_y(P(x,y) - U, Q(x,y) - V) in C[U,V][x]`,
`N := deg_x R`, `R_0(U,V) := coefficient of x^N`, `D := disc_x(R)`, taken with
respect to the formal degree `N`, i.e. `D = (-1)^{N(N-1)/2} Res_x(R, d_xR)/R_0`.

**Normalisation (G).**  Call `sigma` *admissible* when the new coordinates
satisfy

* (G1) `deg_y P = deg P` and `deg_y Q = deg Q`, with **constant** leading
  y-coefficients `a, b`;
* (G2) `x` is a primitive element of `L/K`;
* (G3) the line `{x = 0}` is not a component of `Sigma`;
* (G4) `p_j := -v_{E_j}(x) >= 1` for every missing divisor `E_j`.

**Lemma G (PROVED-HERE).** The admissible `sigma` form a nonempty Zariski-open
subset of `GL_2(C)`.

*Proof.* (G1) is the classical general-position condition, open and dense.
(G2): `L/K` is separable (char 0) and finite, so it has a primitive element,
which may be taken to be a linear form `alpha x + beta y` for `(alpha,beta)`
outside a proper closed subset (primitive-element theorem in the standard
linear form).  (G3): `Sigma` is a fixed curve and contains at most finitely
many lines, so a generic line is not one of them.  (G4): if both `x` and `y`
were regular along `E_j`, then `E_j subset Spec B`, contradicting
`E_j subset Y \ Spec B`; hence `min(v_{E_j}(x), v_{E_j}(y)) < 0` and a generic
linear combination has `v_{E_j} = min(v_{E_j}(x), v_{E_j}(y)) < 0`.  A finite
intersection of nonempty opens is a nonempty open.  QED

From now on (G) is in force.  Note that (G1) makes `Res_y` a *generic*
resultant: the leading y-coefficients of `P-U` and `Q-V` are the nonzero
constants `a, b`, independent of `x, U, V`, so no specialisation of `R` is
degenerate.  This is exactly Chau's frame (`deg = deg_y`, CHAU04-T1 hypotheses,
`docs/literature-statements.yaml:38-48`).

**Control that (G1) is not decoration.**  For `(P,Q) = (xy, x)` in the given
coordinates, `deg_y P = 1 < 2 = deg P` and one computes `R = x - V`, so
`R_0 = 1` while `S_F = {V = 0}` is nonempty.  After the admissible change
`sigma(x,y) = (x+2y, 3x+7y)` one gets `R_0 = -2V` and `{R_0=0} = S_F`.
(Section 5, run 1.)

---

## 2. T1: degree, leading coefficient, minimal polynomial

**Lemma M (multiplicity lemma; PROVED-HERE).** Assume (G1) and let `F` be
Keller.  For every `b = (U_0,V_0) in T` and every `x_0 in C`,

    ord_{x = x_0} R(b; x) = #{ y in C : (x_0,y) in F^{-1}(b) } .

*Proof.*  `P - U_0` and `Q - V_0` have no common component: a common component
`C` would satisfy `F(C) = {b}`, i.e. `F` contracts `C`; but if `g` is a
reduced equation of a contracted curve then `g | J(P,Q)` (framework section 1,
"no curve is contracted"), impossible for `J = 1`.  *(First named use of the
Keller hypothesis.)*  Hence `R(b;.) != 0`.  By (G1) the leading y-coefficients
are nonzero constants, so the classical elimination formula applies (Fulton,
*Algebraic Curves*, §1.9 / Res-multiplicity): for `f,g in C[x,y]` with no
common component and with `lc_y` nonvanishing at `x_0`,

    ord_{x=x_0} Res_y(f,g) = sum_{y_0} dim_C O_{A^2,(x_0,y_0)}/(f,g) ,

the sum over the common zeros with first coordinate `x_0`.  Since
`J(P,Q)(x_0,y_0) = 1 != 0`, the two curves meet transversally at each such
point and each local multiplicity is `1`.  *(Second named use of the Keller
hypothesis.)*  QED

**Lemma F (fibre count; classical, assembled here).** For every `b in T`,
`|F^{-1}(b)| = mu - m(b)` where `m(b) := sum_{y in pi^{-1}(b) cap (u_j E_j)}
length_y(Cbar/m_b Cbar)`; and `m(b) > 0` iff `b in S_F`.

*Proof.* `Cbar` is a normal 2-dimensional domain, hence Cohen-Macaulay; `A` is
regular; `pi` is finite; by miracle flatness `pi` is finite flat of degree
`mu`, so `sum_{y in pi^{-1}(b)} length_y (Cbar/m_b) = mu` for every `b`.
`F^{-1}(b) = pi^{-1}(b) cap Spec B`, and `F` is etale, so every point of
`F^{-1}(b)` has length `1`.  The remaining points of `pi^{-1}(b)` lie on
`u_j E_j`, and `pi` is finite hence closed, so `pi^{-1}(b)` meets `u_j E_j`
iff `b in pi(u_j E_j) = S_F`.  QED

**T1 (PROVED-HERE).** Under (G):

  (i)  `N = deg_x R = mu`;
  (ii) for every `b in T`, `deg_x R(b;.) = |F^{-1}(b)|`, hence
       `mu - deg_x R(b;.) = m(b)` is exactly the missing weight at `b`;
  (iii) `{R_0 = 0} = S_F` (set-theoretically);
  (iv) `R(P,Q;x) = 0` identically in `C[x,y]`, and `R/R_0 in K[x]` is the
       **minimal polynomial of `x` over `K`**; without (G2) one gets
       `R/R_0 = (minimal polynomial)^{mu/[K(x):K]}`.

*Proof.* (ii): the roots of `R(b;.)` in `x` are exactly the `x`-coordinates of
points of `F^{-1}(b)`, and Lemma M gives their multiplicities, so the number of
roots with multiplicity equals `|F^{-1}(b)|`; since `R(b;.) != 0` that number
is `deg_x R(b;.)`.  With Lemma F this is `mu - m(b)`.
(i): choose `b` with `R_0(b) != 0` and `b not in S_F` (both conditions are
generic and `R_0 != 0` because `R != 0`); then `N = deg_x R(b;.) = mu`.
(iii): `R_0(b) = 0` iff `deg_x R(b;.) < N = mu` iff `|F^{-1}(b)| < mu` iff
`m(b) > 0` iff `b in S_F`.
(iv): by the product formula `R = a^{n_Q} prod_{beta: P(x,beta) = U}
(Q(x,beta) - V)`; substituting `U = P(x,y)`, `V = Q(x,y)` the index `beta = y`
occurs and kills the product.  So `R(U,V;x)` is a degree-`mu` polynomial over
`K` annihilating `x in L`; by (G2) `[K(x):K] = mu`, and `R/R_0` is monic of
degree `mu`, hence is the minimal polynomial.  QED

**Remark (detector warning).** (iii) says `R_0` is constant iff `F` is an
automorphism.  That is a *detector*, not a mechanism; the framework's filter
4(a) rules out using (iii) by itself.  The usable content is (ii) and the
multiplicity statements below.

---

## 3. T2: the divisor of `R_0` is the passport with pole weights

Fix a component `h_i` of `S_F` and let `v = v_{h_i}` be the divisorial
valuation of `T` along `h_i`, normalised `v(t) = 1` for a local equation `t`.
Over the generic point of `h_i` the places of `L` are: the `E_j` with
`h_j = h_i` (with `e_j, f_j`), and the components of `Sigma` over `h_i`
(with `e = 1` since `F` is etale, and residue degrees summing to `d_i`).

Write `R = R_0 prod_{alpha}(x - alpha)`, `alpha` running over the `mu` roots in
`Kbar`, and set `u_alpha := -v(alpha)` (valuation extended to `Kbar`, still
normalised by `v(t)=1`).  The roots group by place: the place `E_j` gives
`e_j f_j` roots with `u = w_j := p_j/e_j`, the retained places give `d_i` roots
with `u = -v_w(x) <= 0`, and `= 0` under (G3).

**T2 (PROVED-HERE).** Under (G), for every component `h_i`,

    v_{h_i}(R_0) = sum_alpha u_alpha = P_i ,      P_i := sum_{j: h_j=h_i} f_j p_j ,

so that, as divisors on `T`,  `div(R_0) = sum_i P_i * h_i`, and

    deg R_0 = sum_i P_i * deg(h_i) .

*Proof.* `R_mu := R(U,V;0) = Res_y(P(0,y)-U, Q(0,y)-V)` vanishes at `b` iff
`b in F({x=0})`.  If `F({x=0})` contained some `h_i`, then the line `{x=0}`
would lie in `F^{-1}(S_F) = Sigma`, excluded by (G3); so `v_{h_i}(R_mu) = 0`.
From `R = R_0 prod(x-alpha)` we get `R_mu = R_0 prod(-alpha)`, hence
`v(R_0) = v(R_mu) - sum_alpha v(alpha) = sum_alpha u_alpha`.  Retained roots
contribute `u_alpha = -v_w(x) = 0`: `v_w(x) >= 0` because `x` is regular on
`Spec B`, and `v_w(x) > 0` would mean the corresponding component of `Sigma` is
contained in `{x=0}`, i.e. equals the line `{x=0}`, excluded by (G3).  Missing
roots contribute `sum_j (e_j f_j)(p_j/e_j) = sum_j f_j p_j = P_i`.  The divisor
statement follows from T1(iii) plus the fact that `{R_0=0} = S_F` has exactly
the `h_i` as components.  QED

---

## 4. T3: the x-discriminant

Define the **x-collision curve**

    Delta_x := closure{ b in T : exists p != p' in F^{-1}(b) with x(p) = x(p') } .

**T3a (zero set; PROVED-HERE).** Under (G),

    { disc_x(R) = 0 }  =  Delta_x  u  { h_i : m_i >= 2 } .

In particular `disc_x(R)` does **not** vanish along a component of `S_F` over
which exactly one unramified sheet is missing (`m_i = 1`, i.e. one `E_j` with
`e_j = f_j = 1`), unless that component also carries a retained collision.

**T3b (exact multiplicity; PROVED-HERE).** With `delta_{ab} := -v_{h_i}(a - b)`
for two roots `a != b`,

    v_{h_i}(disc_x R) = 2 * sum_{a<b} ( u_a + u_b - delta_{ab} )
                      = 2 * sum_{a<b retained} v_{h_i}(a-b)              (Delta_x part)
                      + 2 * sum_{a<b missing}  ( u_a + u_b - delta_{ab} ) (missing part),

every term being `>= 0`; the mixed retained/missing pairs contribute exactly
`0`.  Consequently

    v_{h_i}(disc_x R)  >=  2 * sum_{a<b missing} min(u_a, u_b)
                       >=  m_i (m_i - 1) * min_j (p_j/e_j)
                       >=  m_i (m_i - 1) / max_{j over i} e_j ,

with equality in the first line precisely when the missing roots are
*separated at leading order* (`delta_{ab} = max(u_a,u_b)` for all missing
pairs) and `h_i` carries no retained collision.

*Proof.* `disc_x R = R_0^{2 mu - 2} prod_{a<b}(a-b)^2` for a polynomial of
degree `mu` with leading coefficient `R_0`.  Taking `v = v_{h_i}` and using
T2 (`v(R_0) = sum_a u_a`) together with
`sum_{a<b}(u_a+u_b) = (mu-1) sum_a u_a`,

    v(disc) = (2mu-2) sum_a u_a + 2 sum_{a<b} v(a-b)
            = 2 sum_{a<b} ( u_a + u_b + v(a-b) )
            = 2 sum_{a<b} ( u_a + u_b - delta_{ab} ) .

Non-negativity of each term: `v(a-b) >= min(v(a),v(b))`, i.e.
`delta_{ab} <= max(u_a,u_b)`, so `u_a+u_b-delta_{ab} >= min(u_a,u_b) >= 0`
(all `u >= 0` under (G3)).  Mixed pairs: `u_a = 0 < u_b`, valuations differ
strictly, so `v(a-b) = min(v(a),v(b)) = -u_b` exactly and the term is `0`.
Retained pairs: `u_a = u_b = 0`, so the term is `2 v(a-b) >= 0`, and it is
positive iff the two retained branches have the same `x`-value at the generic
point of `h_i`, i.e. iff `h_i subset Delta_x`.  Missing pairs: the term is
`>= min(u_a,u_b) >= min_j w_j`; there are `C(m_i,2)` such pairs.  For T3a:
`v(disc) = 0` iff every term vanishes, i.e. no retained collision and no
missing pair, i.e. `h_i !subset Delta_x` and `m_i <= 1`.  Off `S_F`, `R_0` is a
unit and `disc` vanishes exactly where `R(b;.)` has a repeated root, which by
Lemma M means two distinct fibre points with equal `x`.  QED

**REFUTED (naive form of T3b).** The statement
"`v_{h_i}(disc_x R) = 2 sum_{a<b missing} min(u_a,u_b)` always"
is FALSE.  Explicit control (built for this purpose, section 5 run 3):
`P = x`, `Q = x^2 y^3 + 2 x y^2 + y`, for which the missing branches over
`h = {U=0}` satisfy `z(z+1)^2 = UV` with `z = xy`, giving ONE divisor with
`e = 2`, `f = 1`, `p = 2`, so `gcd(p,e) = 2` and the two missing roots share
their leading coefficient `-2/U`.  Then `delta = 1/2 < 1 = max(u)`, the naive
prediction is `2` and the true order is `3` — exactly what the exact formula
T3b predicts.  So only the **inequality** direction of T3b is unconditional.

**Passport reading.** T1(ii), T2, T3 give a purely computational route from
`(P,Q)` to passport entries, with no geometry at infinity needed:

* `m_i` = the number of leading x-coefficients `R_0,...,R_{m_i-1}` vanishing on
  `h_i` = `mu - deg_x R(b;.)` at a generic `b in h_i`;
* `P_i = sum_j f_j p_j` = `ord_{h_i}(R_0)`;
* `2 sum_{a<b missing}(u_a+u_b-delta_{ab})` = `ord_{h_i}(disc_x R)` once the
  retained collisions are removed;
* the multiset `{u_alpha}` = the negatives of the slopes of the Newton polygon
  of `R` in `x` over the local field at `h_i`, which is a finite exact
  computation from the coefficients of `R` (section 5 run 2).

---

## 5. Chau's `M`, and what Jelonek's bound does and does not give

**Bidegree lemma (PROVED-HERE).** Under (G1), `deg_U R = n_Q` and
`deg_V R = n_P`, and the coefficients of `U^{n_Q}` and of `V^{n_P}` in `R` are
the nonzero constants `(-1)^{n_Q} b^{n_P}` and `(-1)^{n_P} a^{n_Q}` — in
particular they are **free of `x`**.  Hence, whenever `mu >= 1`,

    deg_U R_0 <= n_Q - 1 = deg Q - 1 ,      deg_V R_0 <= n_P - 1 = deg P - 1 .

*Proof.* `R = b^{n_P} prod_{gamma: Q(x,gamma)=V} (P(x,gamma) - U)` has
`U`-degree `n_Q` with leading coefficient `(-1)^{n_Q} b^{n_P}`, and symmetrically
in `V`.  Those two pure top coefficients are constants, so they occur in the
`x^0`-coefficient of `R` and in no coefficient of a positive power of `x`; as
`N = mu >= 1`, the coefficient `R_0` of `x^{mu}` misses them.  QED

Now import CHAU04-C1 (`docs/literature-statements.yaml:49-56`, status
QUOTED-CHECKED, hypotheses `deg P = deg_y P`, `deg Q = deg_y Q` — exactly (G1)):
`R_0 = C (A^s U^s - B^r V^r)^M + sum_{ir+js < Mrs} c_{ij} U^i V^j`, with
`deg P = K r`, `deg Q = K s`, `gcd(r,s) = 1`, `r <= s`.

**T4 (PROVED-HERE, conditional on the imported CHAU04-C1 and CHAU04-T1).**

    deg_U R_0 = s M ,   deg_V R_0 = r M ,   deg R_0 = s M ,
    M = sum_i P_i m'_i ,
    M <= K - 1 = gcd(deg P, deg Q) - 1 ,
    hence   sum_i ( sum_{j over i} f_j p_j ) m'_i  <=  gcd(deg P, deg Q) - 1 .

*Proof.* The monomial `U^{sM}` occurs in `(A^sU^s - B^rV^r)^M` with coefficient
`C A^{sM} != 0`; any other monomial `U^iV^j` with `i >= sM` has weight
`ir + js >= Mrs`, with equality only for `(i,j) = (sM,0)`, so it is excluded
from the tail; hence `deg_U R_0 = sM` exactly, and symmetrically
`deg_V R_0 = rM`.  Maximising `i+j` subject to `ir+js <= Mrs` with `r <= s` is
attained at `j = 0`, so `deg R_0 = sM`.  By T2, `deg R_0 = sum_i P_i deg h_i`;
by CHAU04-T1 each `h_i` is properly parametrised by
`xi -> (a xi^{m'_i r} + ..., b xi^{m'_i s} + ...)`, so a generic line pulls
back to a polynomial of degree `max(m'_i r, m'_i s) = m'_i s`, i.e.
`deg h_i = m'_i s`.  Therefore `sM = s sum_i P_i m'_i`, giving
`M = sum_i P_i m'_i`.  Finally `sM = deg_U R_0 <= n_Q - 1 = Ks - 1` by the
bidegree lemma, so `M <= K - 1/s`, and `M` is an integer.  QED

**Comparison with Jelonek.**  JEL93-T15 (`docs/literature-statements.yaml`,
`research/literature/01-nonproper-value-set.md` §1) gives
`deg S_F <= (deg P deg Q - mu)/min(deg P,deg Q) = Ks - mu/(Kr)`, i.e.
`sum_i m'_i <= K - mu/(Krs) `, i.e. `sum_i m'_i <= K - 1` for `mu >= 1`.  T4
therefore *reproduces* Jelonek's consequence as its `P_i = 1` shadow, and is
strictly stronger whenever some `P_i >= 2`, i.e. whenever `x` has a pole of
order `>= 2` along a missing divisor or some `f_j >= 2`.  This settles item 4
of the programme in `research/literature/01-nonproper-value-set.md` §4
("bound `M` of CHAU04-C1 through JEL93-T15"): the bound is `M <= K-1`, and it
comes from the bidegree of `R`, not from Jelonek — Jelonek is the weaker
`sum_i m'_i <= K-1`.

**The Bezout attempt on `disc_x R` FAILS to close.**  The only unconditional
bound available here is the Sylvester one, `deg disc_x R <= (2mu-1)(deg P +
deg Q) - deg R_0`.  Combined with T3b and `deg h_i = m'_i s` it gives

    sum_i m_i (m_i - 1) m'_i s / max_j e_j  <=  (2mu-1)(deg P + deg Q) - sM .

The left side is at most `~ mu^2 s` and the right is `~ 2 mu K (r+s)`, so the
inequality is non-vacuous only in the regime `mu <~ 2K(r+s)/s`, and the
measured degrees show the Sylvester bound is loose by a large factor (run 6:
predicted `117`, actual `25`).  **CONJECTURE (not proved here):** the sharp
statement `deg disc_x R = deg Delta_x + sum_i v_i deg h_i` with an independent
bound on `deg Delta_x` would turn this into a genuine constraint.  I did not
obtain such a bound.

---

## 6. Controls run (EXACT-COMPUTATION)

sympy version check:

    $ python3 -c "import sympy; print(sympy.__version__)"
    1.14.0

All scripts live next to this packet.  `sigma(x,y) = (x+2y, 3x+7y)`, `det = 1`,
is the fixed admissible change used throughout; `(P,Q)` are replaced by
`(P o sigma, Q o sigma)`.

### Run 1 — `R`, `R_0`, `disc_x R` on the standing controls

    $ cd <packet dir> && python3 P-S10-x-resultant-1-controls.py

Full output is 150 lines; the following 40 lines are the decisive rows,
**truncated** (the omitted rows are the "GIVEN COORDINATES" halves of C1, C2,
C3, C7, C8, which are all degenerate because `deg_y P = 0` there).

    C1 identity            sigma:  N = 1   R_0 = -1            disc = 1
    C2 shear (x,y+x^3)     sigma:  N = 1   R_0 = 4             disc = 1
    C3 aut (x+y^2,...)     sigma:  N = 1   R_0 = 823543        disc = 1
    C4 (xy, x)             GIVEN:  N = 1   R_0 = 1             disc = 1     <-- WRONG, (G1) fails
    C4 (xy, x)             sigma:  N = 1   R_0 = -2*V          disc = 1     <-- {R_0=0} = S_F
    C5 F_2 (x, xy^2+y)     GIVEN:  N = 2   R_0 = 1             disc = 0     <-- WRONG, (G1),(G2) fail
    C5 F_2                 sigma:  N = 2   R_0 = -2*U          disc = 16*(4*U*V + 1)
    C6 F_3 (x, xy^3+y)     sigma:  N = 3   R_0 = -2*U          disc = -1024*U*(27*U*V**2 + 4)
    C7 (x, y^2)            sigma:  N = 2   R_0 = 1             disc = 16*V
    C8 (x, y^3+xy)         sigma:  N = 3   R_0 = 1             disc = -64*(4*U**3 + 27*V**2)

Readings.

* **Positive controls (Keller, `mu=1`).** C1, C2, C3: `N = 1 = mu`, `R_0` a
  nonzero constant, `S_F = empty`.  T1(i),(iii) hold.
* **T3a positive.** C5 `= F_2`: `S_F = {U=0}` with `m = 1` (`e=f=1`); T3a
  predicts `disc` does NOT vanish on `{U=0}` — and indeed
  `disc = 16(4UV+1)`, with no factor `U`.  Independent identification of
  `Delta_x`: the two fibre points of `F_2` over `(u,v)` are `(u,y_1),(u,y_2)`
  with `u y^2 + y - v = 0`; their new x-coordinates `7u - 2y_k` coincide iff
  `y_1 = y_2` iff `1 + 4uv = 0`.  This is exactly the factor found.
* **T3a positive, other side.** C6 `= F_3`: `m = 2` (`e=2, f=1`), T3a predicts
  `disc` DOES vanish on `{U=0}` — and `disc = -1024 U (27UV^2+4)`.
* **Negative controls for (G1).** C4 and C5 in the given coordinates: the
  conclusion `{R_0=0} = S_F` FAILS (`R_0 = 1` while `S_F != empty`) and the
  discriminant degenerates (`disc = 0` for C5, where `x` is not primitive,
  `R = (x-U)^2`).  So (G1) and (G2) are load-bearing, not cosmetic.
* **Proper non-Keller controls.** C7 `(x,y^2)` and C8 `(x,y^3+xy)` are finite
  maps: `R_0` constant, `S_F = empty` — consistent with T1(iii) even though
  `J` is not constant (T1(iii) needs only non-contraction plus Lemma F).
  Their discriminants are the classical branch loci `V` and `4U^3+27V^2`, i.e.
  `Delta_x` alone.  C8 exhibits the cusp of framework (TOP).

### Run 2 — Newton-polygon valuations vs the predicted orders

    $ python3 P-S10-x-resultant-2-valuations.py

Full output, 13 cases (`h = {U=0}` except for `(xy,x)` where `h = {V=0}`).
"pred R_0" = `sum_alpha u_alpha` (T2), "pred disc" = `2 sum min(u_a,u_b)`
(the clean form of T3b), "MUT" = the deliberate mutation with `max` in place of
`min`.

    case                     root valuations u_alpha        R_0 pred/act   disc pred/act   MUT
    F_2  (x, xy^2+y)         [0, 1]                          1 / 1  OK      0 / 0  OK      2  fails
    F_3  (x, xy^3+y)         [0, 1/2, 1/2]                   1 / 1  OK      1 / 1  OK      3  fails
    F_4  (x, xy^4+y)         [0, 1/3, 1/3, 1/3]              1 / 1  OK      2 / 2  OK      4  fails
    F_5  (x, xy^5+y)         [0, 1/4, 1/4, 1/4, 1/4]         1 / 1  OK      3 / 3  OK      5  fails
    (x, x^2y^3+y)            [0, 1, 1]                       2 / 2  OK      2 / 2  OK      6  fails
    (x, x^3y^2+y)            [0, 3]                          3 / 3  OK      0 / 0  OK      6  fails
    (x, x^2y^3+y^2)          [0, 0, 2]                       2 / 2  OK      0 / 0  OK      8  fails
    (x, x y^2)      [contr]  [1/2, 1/2]                      1 / 1  OK      1 / 1  OK      1  collides
    (x, x^2y^2+xy)  [contr]  [1, 1]                          2 / 2  OK      2 / 2  OK      2  collides
    (xy, x)         [contr]  [1]                             1 / 1  OK      0 / 0  OK      0  collides
    (x, y + x^4y^6)          [0, 4/5, 4/5, 4/5, 4/5, 4/5]    4 / 4  OK     16 / 16 OK
    F_6  (x, xy^6+y)         [0, 1/5, 1/5, 1/5, 1/5, 1/5]    1 / 1  OK      4 / 4  OK
    (x, x^3y^5+y)            [0, 3/4, 3/4, 3/4, 3/4]         3 / 3  OK      9 / 9  OK

Readings.  T2 holds in every case.  The clean form of T3b holds in every case
where the missing roots are separated at leading order — including the
Briancon-shaped `(x, y+x^4y^6)` where the prediction `2 * C(5,2) * 4/5 = 16`
matches `U^{16}` exactly.  The mutation control (`max` for `min`) fails in all
seven non-degenerate cases; it collides harmlessly in the three contracted
cases where all `u_alpha` are equal, which is why those are labelled
uninformative rather than passing.

### Run 3 — BOUNDARY control refuting the naive T3b equality

    $ python3 P-S10-x-resultant-3-boundary.py

    P = x    Q = x**2*y**3 + 2*x*y**2 + y    J = 3*x**2*y**2 + 4*x*y + 1
    N = deg_x R = 3
    R_0 = 4*U**2
    disc_x R = -16384*U**3*V*(27*U*V + 4)
    ord_{U=0} R_0  = 2
    ord_{U=0} disc = 3

    missing branches: z(z+1)^2 = U*V with z = x_old*y_old;  z -> -1 is a
    double root, so z+1 = +-sqrt(-U V)+..., i.e. ONE divisor with e=2, f=1.
    x_new = 7 x_old - 2 y_old = 7U - 2 z/U = -2/U -+ 2 sqrt(-V) U^{-1/2}+...
    => with v_E(U)=2:  v_E(x_new) = -2, p=2, e=2, gcd(p,e)=2, u = p/e = 1.
       the two roots share the leading term -2/U, so delta = 1/2 < max(u)=1.

    clean prediction 2*sum min(u) = 2
    exact formula 2*sum (u_a+u_b-delta_ab) = 3
    actual ord_{U=0} disc = 3

    Newton data (i, ord_t coeff of x^i): [(0, 0), (1, 0), (2, 1), (3, 2)]

This is the REFUTATION of the equality form and the confirmation of the exact
form.  Note `T2` still holds: `P_i = f p = 1*2 = 2 = ord(R_0)`.

### Run 4 — Lemma M, T1(i),(ii),(iv)

    $ python3 P-S10-x-resultant-4-lemmas.py

    (a) R(P,Q;x) == 0 identically, and (b) N vs mu (mu by solving a fibre)
      identity               N=1  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=1  distinct x: 1
      shear (x,y+x^3)        N=1  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=1  distinct x: 1
      aut (x+y^2, ...)       N=1  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=1  distinct x: 1
      F_2 (x, xy^2+y)        N=2  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=2  distinct x: 2
      F_3 (x, xy^3+y)        N=3  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=3  distinct x: 3
      (x, y^2)               N=2  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=2  distinct x: 2
      (x, y^3+xy)            N=3  R(P,Q;x)=0  |F^-1(5/3,-7/2)|=3  distinct x: 3

    (c) multiplicity lemma.  ord_{x=x0} R(b;x) vs #fibre points with that x.
      POS  (x,y^3+xy) generic b      b=(1,2)  deg_x R(b;.)=3  |F^-1(b)|=3
         factor multiplicities of R(b;x): [('x - 5', 1), ('x**2 - 16*x + 71', 1)]
         fibre points per x-value        : [1, 1, 1]    J at fibre points: [4, -7/2 - 3*sqrt(7)*I/2, -7/2 + 3*sqrt(7)*I/2]
      NEG  (x,y^2) at critical V=0   b=(3,0)  deg_x R(b;.)=2  |F^-1(b)|=1
         factor multiplicities of R(b;x): [('x - 21', 2)]
         fibre points per x-value        : [1]    J at fibre points: [0]
      NEG  (x,y^3+xy) at cusp value  b=(-3,2)  deg_x R(b;.)=3  |F^-1(b)|=2
         factor multiplicities of R(b;x): [('x + 25', 1), ('x + 19', 2)]
         fibre points per x-value        : [1, 1]    J at fibre points: [9, 0]
      POS  F_3 generic b             b=(1,2)  deg_x R(b;.)=3  |F^-1(b)|=3
         factor multiplicities of R(b;x): [('x - 5', 1), ('x**2 - 16*x + 71', 1)]
         fibre points per x-value        : [1, 1, 1]    J at fibre points: [4, -7/2 - 3*sqrt(7)*I/2, -7/2 + 3*sqrt(7)*I/2]

    (d) x-degree drop on S_F: F_3, b=(0,V0) in S_F={U=0}
       b=(0,1): deg_x R(b;.)=1  mu=3  |F^-1(b)|=1  drop=2  missing=2
       b=(0,5): deg_x R(b;.)=1  mu=3  |F^-1(b)|=1  drop=2  missing=2

    (e) x NOT primitive: F_2 in the GIVEN coordinates
       R = (-U + x)**2   disc_x R = 0   -> R/R_0 = (minpoly)^2, disc vanishes identically

Readings.  (a) confirms T1(iv) in all seven cases.  (b) `N = mu` in all cases.
(c) the two NEG rows are the **negative controls for Lemma M**: at a point
where `J` vanishes on the fibre, `ord_{x=x_0} R = 2` while only one fibre point
carries that `x`, so Lemma M genuinely needs the Keller hypothesis and is not a
formality.  (d) confirms T1(ii) at points *of* `S_F`, drop `= 2 = m_1`.
(e) confirms the `(minpoly)^{mu/[K(x):K]}` clause of T1(iv).

*(The two rows "POS (x,y^3+xy)" and "POS F_3" coincidentally print identical
factorisations at `b=(1,2)`; this was checked and is a numerical coincidence at
that point only — at `b=(2,3)` they are `-4(x-12)(x^2-30x+230)` and
`(x-12)(x^2-30x+236)`, and `R_{F_3} + 2U R_G != 0`.)*

### Run 5 — bidegrees

    $ python3 P-S10-x-resultant-5-degrees.py

    case (after sigma)          nP  nQ |   N dU R dV R |  dUR0  dVR0 degR0 | lead U^nQ, V^nP x-free?
    identity                     1   1 |   1   1   1 |     0     0     0 | True
    shear (x,y+x^3)              1   3 |   1   3   1 |     0     0     0 | True
    aut (x+y^2,...)              2   4 |   1   4   2 |     0     0     0 | True
    F_2                          1   3 |   2   3   1 |     1     0     1 | True
    F_3                          1   4 |   3   4   1 |     1     0     1 | True
    F_5                          1   6 |   5   6   1 |     1     0     1 | True
    (x, x^2y^3+y)                1   5 |   3   5   1 |     2     0     2 | True
    (x, x^3y^2+y)                1   5 |   2   5   1 |     3     0     3 | True
    (x, x^2y^3+2xy^2+y)          1   5 |   3   5   1 |     2     0     2 | True
    (x, y^3+xy)                  1   3 |   3   3   1 |     0     0     0 | True
    (x, y^2)                     1   2 |   2   2   1 |     0     0     0 | True
    (xy, x)                      2   1 |   1   1   2 |     0     1     1 | True
    Briancon-like (x,y+x^4y^6)   1  10 |   6  10   1 |     4     0     4 | True

(the second block of the output repeats the two inequalities
`deg_U R_0 <= nQ-1`, `deg_V R_0 <= nP-1` case by case, all `True`; omitted here
as redundant.)  `deg_U R = n_Q` and `deg_V R = n_P` hold in every row, with
x-free leading coefficients in every row.  `deg R_0 = sum_i P_i deg h_i`
(T2) is visible, e.g. `(x, x^3y^2+y)`: one missing divisor with `e=f=1`,
`p = 3`, `deg h = 1`, `deg R_0 = 3`.

### Run 6 — how loose the Sylvester bound is

    $ python3 P-S10-x-resultant-6-discdeg.py

    case                    nP  nQ   N |  degR0   degD  bound | factorization of disc_x R
    F_2                      1   3   2 |      1      2     11 | 16*(4*U*V + 1)
    F_3                      1   4   3 |      1      4     24 | -1024*U*(27*U*V**2 + 4)
    F_4                      1   5   4 |      1      6     41 | -262144*U**2*(256*U*V**3 + 27)
    F_5                      1   6   5 |      1      8     62 | 268435456*U**3*(3125*U*V**4 + 256)
    (x,x^2y^3+y)             1   5   3 |      2      6     28 | -16384*U**2*(27*U**2*V**2 + 4)
    (x,x^2y^3+2xy^2+y)       1   5   3 |      2      6     28 | -16384*U**3*V*(27*U*V + 4)
    (x,y^3+xy)               1   3   3 |      0      3     20 | -64*(4*U**3 + 27*V**2)
    (x,y^2)                  1   2   2 |      0      1      9 | 16*V
    (x,y+x^4y^6)             1  10   6 |      4     25    117 | 1180591620717411303424*U**16*(46656*U**4*V**5 + 3125)

The `U`-exponents `0,1,2,3` in the family `F_m` (`m=2,3,4,5`) are exactly
`m-2 = 2 * C(m-1,2) / (m-1)`, the clean T3b value for `e=m-1, f=1, p=1`.  The
Sylvester bound is loose by roughly a factor `5` throughout, which is why the
Bezout route does not close (section 5).

**Control inventory.** positive: C1,C2,C3 (Keller automorphisms), runs 2/4/5
"OK" rows.  negative: C4 and C5 in non-admissible coordinates (T1(iii) fails),
run 4(c) NEG rows (Lemma M fails without Keller), run 4(e) (T1(iv) degenerates
without (G2)).  mutation: run 2 `max`-for-`min` (fails in all seven
non-degenerate cases); run 3 (purpose-built degenerate `gcd(p,e)=2` example
refuting the naive equality).

---

## 7. First unsupported step, and what survives

The intended chain was

    T2 + T3b  (passport in the multiplicities of R_0 and disc_x R)
      -> Bezout bound on deg disc_x R
      -> with JEL93-T15 and CHAU04-T1, a numerical contradiction on the passport.

**First unsupported step.**  Passing from

    sum_i v_{h_i}(disc_x R) * deg h_i  <=  deg disc_x R

to a contradiction requires (a) a bound on `deg disc_x R` better than the
Sylvester count `(2mu-1)(deg P + deg Q) - deg R_0`, and (b) a **lower bound on
the pole orders `p_j` in terms of `(e_j, f_j)`**.  I have neither.  Concretely,
T4 gives `sum_i P_i m'_i <= K - 1` with `P_i = sum_{j over i} f_j p_j`; to
convert this into a statement about the passport entries `(e_j, f_j, m_i)` one
needs something like `p_j >= phi(e_j, f_j)`.  The controls show `p_j = 1` is
attained with `e_j` arbitrarily large (`F_m`: `e = m-1`, `f = 1`, `p = 1`), so
no bound of the form `p_j >= c e_j` can hold; whether `p_j >= 1` is the only
general lower bound for an actual *Keller* pair is open here.  Without it,
`sum_i P_i m'_i <= K-1` degenerates to Jelonek's `sum_i m'_i <= K-1`.

**Lemmas that survive independently of that failure.**

* T1 (all four parts), with the pointwise refinement `mu - deg_x R(b;.) = m(b)`.
  This is a *computable* passport extractor: `m_i` is obtained by a single
  resultant and a degree count, with no work at infinity.
* T2, `div(R_0) = sum_i P_i h_i`.  This gives operational meaning to the
  multiplicities of Chau's `R_0`, which CHAU04-C1 does not address.
* T3a and the exact formula T3b, together with the inequality
  `v_{h_i}(disc) >= m_i(m_i-1) / max_j e_j`.  T3a in particular is a cheap
  finite test: a component of `S_F` with `m_i = 1` is *invisible* in
  `disc_x R`, so any candidate passport with all `m_i = 1` cannot be detected
  or constrained by the discriminant at all.  That is a real limitation of the
  whole S10 mechanism and is worth recording as such.
* T4, `M = sum_i P_i m'_i` and `M <= gcd(deg P, deg Q) - 1`.

**Admissibility re-check against the framework filter (section 4).**
(a) The conclusions T2/T3b/T4 are not equivalent to JC2 for the pair — they are
numerical identities that hold for any pair with a nonempty `S_F`, Keller or
not (the non-Keller controls satisfy them).  T1(iii) alone *is* a detector and
is flagged as such.  (b) The Keller hypothesis is used in named places: no
contracted curve, and transversality of `P-U` with `Q-V` (Lemma M); étaleness
(Lemma F).  (c) Every statement has a finite decisive test, all run above.
(d) `grep -n -i "Res_y\|x-resultant\|disc_x\|minimal polynomial of x"
docs/route-ledger.md docs/proof-graph.yaml` returns nothing, and the
`resultant` hits in `docs/route-ledger.md` (lines 1024-1029, 1217-1223, 1317,
1424, 1468, 1614-1617, 1735-1759, 1972, 4562) are all *polar/projection*
resultants of the R29/R30 strata programme, a different object from
`Res_y(P-U,Q-V)`; none of them is this mechanism.  So S10 is not a retired
route.

---

## 8. Literature comparison

* **CHAU04-C1** (`docs/literature-statements.yaml:49-56`, QUOTED-CHECKED):
  `A_f = {R_0 = 0}` plus the weighted normal form of `R_0`.  T1(iii) is a
  *proof here* of the set-theoretic half, under Chau's own normalisation
  `deg = deg_y`; T2 adds the multiplicities, which the recorded statement does
  not contain.  I did not read Chau's proof, so T1(iii) is an independent
  re-derivation, not a check of his argument.  The weighted normal form itself
  is used, not reproved: T4 is conditional on it.  **Verify at theorem level
  before publication:** that CHAU04-C1 really asserts `deg_U R_0 = sM` only
  implicitly (I derive it from the recorded normal form), and that the
  parametrisation in CHAU04-T1 is *proper* (I use properness to get
  `deg h_i = m'_i s`).
* **CHAU04-T1** (QUOTED-CHECKED): used for `deg h_i = m'_i s`.  The caveat
  recorded in the registry ("stated in a frame with `deg = deg_y`") is
  satisfied here, since (G1) is exactly that frame.
* **CHAU04-C2** (one point at infinity, branch slope `r/s`): not used.  It is
  consistent with T4 (the weighted top form of `R_0` is a power of
  `A^sU^s - B^rV^r`), but I derived nothing new from it.
* **JEL93-T15**: used only for comparison.  T4's unweighted shadow reproduces
  it; T4 is strictly stronger when some `P_i >= 2`.
* **`research/literature/01-nonproper-value-set.md` §4 item 4** ("bound `M` of
  CHAU04-C1 through JEL93-T15"): answered, but not the way the note guessed.
  The bound `M <= K-1` comes from the elementary bidegree of `R` (the
  `U^{n_Q}`-coefficient is x-free), not from Jelonek; Jelonek gives the weaker
  `sum_i m'_i <= K-1`.
* **Classical background used without citation-level checking:** the resultant
  multiplicity formula (Fulton, *Algebraic Curves* §1.9-§3.3); miracle
  flatness (Matsumura, Thm 23.1); the primitive element theorem.  These are
  standard, but the resultant multiplicity formula should be quoted at
  statement level if this packet is ever promoted.
* **Framework identities.** Nothing here uses (E1), (FIB), (ESC) or (TOP), so
  the three unreviewed (F) items are untouched.  T1(ii) is however a second,
  independent route to the numbers `d_i = mu - m_i` that (E1) and (ESC) consume,
  and could be used to test them on any explicit non-Keller model.

---

## 9. Files

    P-S10-x-resultant.md                 this packet
    P-S10-x-resultant-lib.py             shared helpers (coords change, R, R_0, disc)
    P-S10-x-resultant-1-controls.py      run 1
    P-S10-x-resultant-2-valuations.py    run 2 (Newton polygon, T2/T3b, mutation)
    P-S10-x-resultant-3-boundary.py      run 3 (REFUTES naive T3b equality)
    P-S10-x-resultant-4-lemmas.py        run 4 (Lemma M, T1)
    P-S10-x-resultant-5-degrees.py       run 5 (bidegrees)
    P-S10-x-resultant-6-discdeg.py       run 6 (disc degrees vs Sylvester bound)

Nothing in `/home/ert/proj/jc2` was modified.
