# P-S08 — Structure of the components of Sigma = F^{-1}(S_F)

**Author route.** Opus executor for idea S08-sigma-components, round of
20 September 2026. Framework: `00-framework.md` (same directory), whose
notation (mu, k, m_i, d_i, m'_i, Sp, b_{i,p}, beta_i, n_p, (E1), (E2),
(FIB), (ESC)) is used without restating it.

**Status.** Mixed, per statement:

| # | statement | status |
|---|---|---|
| A1 | `Sigma = V(a(P,Q))` as schemes, and this scheme is reduced | PROVED-HERE |
| A2 | `(Sigma,z) ~ (S_F,F(z))` as analytic germs; singularities of `Sigma_l` are unions of branches of copies of singularities of `S_F` | PROVED-HERE |
| B1 | `deg Sigma <= D_w(a) <= deg(a)*max(deg P,deg Q)`, with an exact equality criterion | PROVED-HERE |
| B2 | ("Lambda' lemma") the `(r,s)`-weighted leading form of each `a_i` vanishes at the leading coefficients `(a,b)` of its Chau parametrization | PROVED-HERE (Chau imported) |
| B3 | `deg Sigma < D_w(a)` strictly for a Keller counterexample | PARTIAL — proved only under an extra hypothesis, see §7 |
| C1 | `chi(Sigma_l^nu) = d_l*chi(h_i^nu) - E_l`, `E_l = sum of e_z` over the finite-point punctures | PROVED-HERE |
| C2 | `E_l >= d_l - 1`, with equality iff `Sigma_l^nu = A^1` | PROVED-HERE |
| C3 | plane-genus coupling `g_l = (D_l-1)(D_l-2)/2 - delta_aff - delta_inf`, `n_l <= D_l`, `2g_l + n_l = E_l - d_l + 2` | PROVED-HERE |
| D1 | total escape `sum_l E_l = sum_i d_i beta_i - Btot`; with etaleness `Btot = sum_p n_p b_p` | PROVED-HERE |
| D2 | summing C1 over all `l` reproduces (E1) exactly; for smooth `S_F` it reproduces `sum_i m_i <= mu - 1`, i.e. the (E2) budget | PROVED-HERE (given (E1)) |
| E1x | `k=1`, `S_F` irreducible with a single node and no other special point: forces `m_1 = 1`, `d_1 = mu-1`, `n_p = 0`, `sum_l E_l = 2(mu-1)`, and every component of `Sigma` has plane degree `>= 3`, so `deg Sigma >= 3*Lambda` | PROVED-HERE (given (E1)) |
| — | controls 1–5 and A–C, mutation controls M1–M3 | EXACT-COMPUTATION |

**What is new.** Relative to the repository's retained-companion packets
(`188-retained-companion-hurwitz`, `189` smooth retained companion
rigidity, route ledger 20 September 2026), which run the same
Hurwitz bookkeeping on the *closure inside the finite normalizer*, this
packet works entirely on the **affine plane curve** `Sigma` in the source
`A^2`. That buys three things those packets do not have:

1. the *defining equation* `a(P,Q)` of `Sigma`, hence a plane degree and
   the weighted-degree law B1/B2 linking `deg Sigma` to `deg P`, `deg Q`
   and the Keller top-form data `P_top = alpha H^r, Q_top = beta H^s`;
2. the *plane-curve genus formula* C3, which the abstract companion has no
   access to, and which converts the Hurwitz identity into a Diophantine
   constraint on `(D_l, d_l, E_l, g_l)`;
3. an exact re-derivation of (E1) from the per-component identities,
   including the identification of the single place where etaleness is
   used (`Btot = sum_p n_p b_p`), which is falsified by an explicit
   non-Keller control (control C below).

**What it does NOT claim.** No JC2 consequence. No contradiction for any
Keller pair. No bound on `mu`, `k`, `m_i` beyond what (E1)/(E2) already
give. B3 (the strict degree drop) is *not* proved in general. The
single-node analysis in §6 is a numerology of one passport cell, not an
exclusion: it ends consistent. Nothing here is a detector-free mechanism;
`Sigma` empty iff `F` is an automorphism is a restatement, not progress.

## 1. Reducedness and local analytic type (A1, A2)

**Setting.** `P,Q in C[x,y]`, `J(P,Q) = 1`, `F = (P,Q): X = A^2 -> T = A^2`,
`S_F` the nonproper set, assumed nonempty (otherwise `F` is an
automorphism). `a in C[u,v]` a reduced equation of `S_F`, i.e.
`a = a_1...a_k` with `a_i` the irreducible reduced equation of the
component `h_i`. `Sigma := F^{-1}(S_F)`, taken with its scheme structure
`V(a(P,Q))` unless said otherwise.

**A1 (PROVED-HERE).** *`Sigma = V(a(P,Q))` and `a(P,Q)` is squarefree; the
components of `Sigma` are the reduced irreducible factors of `a(P,Q)`, and
each is a reduced affine plane curve.*

*Proof.* `Sigma = X x_T S_F` by definition of the scheme-theoretic
preimage, and `S_F = Spec C[u,v]/(a)` is reduced. `J = 1` means `F` is
etale (flat of relative dimension 0 with `Omega_{X/T} = 0`), so the base
change `Sigma -> S_F` is etale. A scheme etale over a reduced noetherian
scheme is reduced: etale implies smooth of relative dimension 0, and a
smooth morphism over a reduced base has reduced source (EGA IV 17.5.7, or
directly: the completed local rings of `Sigma` are those of `S_F`, see A2,
and those are reduced). Hence `C[x,y]/(a(P,Q))` is reduced, i.e. `a(P,Q)`
is squarefree; it is nonconstant because `S_F` is a curve and `F` is
dominant. No component of `Sigma` is a point because `V(a(P,Q))` is a
hypersurface in `A^2`, and no component is contracted by `F` (framework
§1: if `g = 0` maps to a point then `g | J`, impossible for `J = 1`), so
every component `Sigma_l` dominates some `h_i`. QED

Etaleness is used exactly once, and it is used essentially: control 2
below has `F_2 = (x, xy^2 + y)`, discriminant `a = 4uv + 1` reduced and
smooth, and `a(P,Q) = (2xy + 1)^2`. Control 1 has `F = (x, y^3 + xy)`,
`a = 4u^3 + 27v^2` reduced, and `a(P,Q) = (x + 3y^2)^2 (4x + 3y^2)`.

**A2 (PROVED-HERE).** *For every `z in Sigma`, with `p = F(z)`, the map `F`
induces an isomorphism of analytic (equivalently formal) germs
`(Sigma, z) -> (S_F, p)`. Consequently:*

* *`Sigma` is smooth at `z` iff `S_F` is smooth at `p`; the branches of
  `Sigma` at `z` correspond bijectively to the branches of `S_F` at `p`,
  with isomorphic branch germs;*
* *`mult_z Sigma = mult_p S_F`, `mu_z(Sigma) = mu_p(S_F)`,
  `delta_z(Sigma) = delta_p(S_F)`, and the analytic type of `(Sigma,z)` is
  that of `(S_F,p)`;*
* *the germ `(Sigma_l, z)` of a single component is the union of those
  branches of the copy of `(S_F,p)` that belong to `Sigma_l`; hence every
  singularity of a component of `Sigma` is a sub-union of branches of a
  copy of a singularity of `S_F`, and `Sigma` is smooth over every smooth
  point of `S_F`.*

*Proof.* `F` etale at `z` gives `\hat O_{T,p} -> \hat O_{X,z}` an
isomorphism of complete local rings, and analytically `F` is a biholomorphic
germ `(X,z) -> (T,p)` (inverse function theorem, `J(z) = 1 != 0`). That
germ carries `F^{-1}(S_F)` to `S_F`, so it carries the germ of `Sigma` at
`z` isomorphically to the germ of `S_F` at `p`. Branches, multiplicity,
Milnor and delta invariants are analytic invariants of the germ. The
component statement is the observation that an analytic branch of `Sigma`
at `z` lies on exactly one component `Sigma_l` (components are the closures
of the connected components of the smooth locus). QED

Two warnings, both realized in the controls.

* This is a *local analytic* isomorphism, never a Zariski-local one and
  never global: `Sigma_l -> h_i` can be `d_l`-to-one with `d_l > 1`, and
  `Sigma -> S_F` can miss points of `S_F` entirely (that is precisely the
  non-properness, and §6 shows a passport where it must miss the node).
* It is *false* without etaleness, and not merely for reducedness reasons:
  in control 1, `(S_F,0)` is a cusp `(mult, milnor) = (2,2)` while
  `(Sigma_red, 0)` is a tacnode `(2,3)`; in control 5 a cusp `(2,2)`
  pulls back to `(2,5)`. So the statement genuinely uses `J != 0` at `z`
  and not only the reducedness of `a`.

## 2. Degree of Sigma (B1, B2, B3)

Write `a = sum a_{ij} u^i v^j`, `d = deg a`, `p = deg P = Kr`,
`q = deg Q = Ks` (framework §1; `gcd(r,s) = 1`). Define the
**weighted degree** and **weighted leading form**

    D_w(a) := max{ i*p + j*q : a_{ij} != 0 },
    a_w    := sum over the monomials attaining that maximum.

Since `J(P,Q)` is a nonzero constant, the top forms satisfy
`P_top = alpha H^r`, `Q_top = beta H^s` for one form `H` of degree `K` and
`alpha, beta in C^*` (classical; framework §1 states the degree relation,
and the top-form relation is the standard consequence of
`J(P_top, Q_top) = 0`). Note `D_w(a)/K = w := max{ ri + sj : a_{ij} != 0 }`
is the `(r,s)`-weighted degree, and `a_w` is `(r,s)`-quasihomogeneous.

**B1 (PROVED-HERE).** *`deg a(P,Q) <= D_w(a) <= d * max(p,q)`, and*

    deg Sigma = deg a(P,Q) = D_w(a)   <=>   Lambda := sum_{ri+sj = w} a_{ij} alpha^i beta^j != 0.

*Proof.* Each monomial contributes `deg(P^i Q^j) <= i p + j q`, giving the
first inequality, and `i p + j q <= (i+j) max(p,q) <= d max(p,q)` the
second. The degree-`D_w` homogeneous part of `a(P,Q)` is
`a_w(P_top, Q_top) = sum_{ri+sj=w} a_{ij} alpha^i beta^j H^{ri+sj}
= Lambda * H^w`, since every monomial of `a_w` has the same value
`ri + sj = w`. As `H != 0`, this part is nonzero iff `Lambda != 0`. QED

`deg Sigma` is the degree of the polynomial `a(P,Q)` because that
polynomial is squarefree (A1), so it is the plane degree of the reduced
curve. Verified in `P-S08-sigma-components-degree.py` §(D1), including the
mutation `Lambda = 0` in which the degree drops from 12 to 10.

*Remark (the "general position" phrasing of the task).* The clean criterion
is `Lambda != 0`, not a position statement about the individual leading
forms: `Lambda` is a single scalar, the value of the `(r,s)`-weighted
leading form of `a` at the point `(alpha,beta)`. The bound
`D_w(a) = d max(p,q)` is itself equality iff `a` has a monomial of total
degree `d` that is pure in the variable of larger weight.

**B2, "Lambda' lemma" (PROVED-HERE, Chau imported).** *Let `h_i` be a
component of `S_F` with Chau parametrization
`xi -> (a xi^{m'_i r} + lower, b xi^{m'_i s} + lower)` (framework §1,
[CHAU04-T1]) and `a_i` its reduced equation. Then the `(r,s)`-weighted
leading form of `a_i` vanishes at `(a,b)`:*

    Lambda'_i := (a_i)_w (a, b) = 0.

*Proof.* Substitute the parametrization into `a_i`; the result is
identically zero. The monomial `u^i v^j` becomes
`a^i b^j xi^{m'(ri+sj)} + (lower order in xi)`, so the coefficient of
`xi^{m' w_i}`, `w_i` the `(r,s)`-weighted degree of `a_i`, is exactly
`Lambda'_i`. It must vanish. QED

Verified in `P-S08-sigma-components-degree.py` §(D2) for
`(r,s,m') = (2,3,1), (2,3,2), (3,4,1), (1,1,3)`, each with a mutation
control evaluating the same weighted leading form at `(a+1,b)` (nonzero in
all four cases). In all four the weighted degree came out `w_i = m'_i r s`.

**B3 (PARTIAL).** *If some place of `Sigma` over `xi = infinity` lies in a
direction `[x_0:y_0]` of the line at infinity of the source with
`H(x_0,y_0) != 0`, then `[alpha:beta]` and `(a,b)` satisfy
`alpha^s / beta^r = a^s / b^r`, hence `Lambda = 0` and
`deg Sigma < D_w(a)` strictly.*

*Proof of the conditional statement.* Let `z` be such a place of
`Sigma_l^nu` lying over `xi = infinity` of `h_i^nu`, `tau` a local
parameter, `n` the pole order of the coordinates. If `H(x_0,y_0) != 0`
then `H ~ h tau^{-Kn}` with `h != 0`, so `P ~ alpha h^r tau^{-Krn}` and
`Q ~ beta h^s tau^{-Ksn}`; along the same place `P ~ a zeta^r`,
`Q ~ b zeta^s` with `zeta := xi^{m'_i}`. Comparing,
`zeta = lambda h tau^{-Kn}` with `a lambda^r = alpha`, `b lambda^s = beta`,
whence `alpha^s/beta^r = a^s/b^r`. Then
`Lambda = sum a_{ij} alpha^i beta^j = lambda^w sum a_{ij} a^i b^j
= lambda^w Lambda'` for the factor `a_i`, which vanishes by B2; the
weighted leading form of a product is the product of the weighted leading
forms, so `Lambda = 0`. Conclude by B1. QED

**First unsupported step for B3.** Nothing here excludes that *every*
place of `Sigma` over `xi = infinity` goes to a direction with
`H(x_0,y_0) = 0` (there are `K >= 16` such directions counted with
multiplicity). In that case `P` and `Q` are not controlled by their top
forms along the place and the comparison above breaks down. Making B3
unconditional needs a valuation-theoretic statement at the `H = 0`
directions; this is the one gap in §2. Note that B3 is a *degree drop*,
not an exclusion: no contradiction follows from it by itself.

## 3. Riemann-Hurwitz on the components (C1, C2, C3)

Fix a component `Sigma_l` of `Sigma`, let `h_i` be the component of `S_F`
it dominates (A1), and let `psi_l: Sigma_l^nu -> h_i^nu` be the induced map
of normalizations. In the Keller case `h_i^nu = A^1` (Jelonek
[JEL93-T15], framework §1). Let `d_l := deg psi_l`, let
`bar psi_l: bar Sigma_l -> bar h_i^nu` be the extension to the smooth
projective models, `g_l` the genus of `bar Sigma_l`.

**Definitions.** `Pi_l` := the points of `bar Sigma_l \ Sigma_l^nu` that
`bar psi_l` sends to a *finite* point of `h_i^nu` (the **punctures**: the
places where `Sigma_l -> h_i` fails to be proper over a finite point);
`E_l := sum_{z in Pi_l} e_z` its total ramification weight
(**escape multiplicity** of the component). `n_l` := total number of points
of `bar Sigma_l \ Sigma_l^nu`, i.e. of places at infinity of the affine
plane curve `Sigma_l`; `D_l := deg Sigma_l`.

**C0 (PROVED-HERE).** *`psi_l` is unramified at every point of
`Sigma_l^nu`, and every puncture lies over a point of `h_i^nu` above `Sp`.*

*Proof.* A point of `Sigma_l^nu` is a branch of `Sigma_l` at some `z`; by
A2 `F` maps it isomorphically onto a branch of `S_F` at `p = F(z)`, which
is a point of `h_i^nu`; the induced map of branch normalizations is an
isomorphism of germs, hence `e = 1`. If a puncture lay over a point `p`
with `p` outside `Sp`, the number of points of `Sigma_l` over `p` would be
`< d_l`, hence `n_p < d_i`, so `p in Sp` by the definition of `Sp`
(framework §2). QED

**C1 (PROVED-HERE).** `chi(Sigma_l^nu) = d_l * chi(h_i^nu) - E_l`; in the
Keller case `chi(Sigma_l^nu) = d_l - E_l`.

*Proof.* Let `N` be the number of points of `bar h_i^nu \ h_i^nu` and
`c_inf` the number of points of `bar Sigma_l` over those. Riemann-Hurwitz
for `bar psi_l` (characteristic zero, so tame) and C0 give

    2 - 2g_l = d_l (2 - 2g_{h_i}) - sum_{z in Pi_l} (e_z - 1) - (d_l N - c_inf),

because over the `N` base points at infinity the fibres have total
multiplicity `d_l N` spread over `c_inf` points, while over finite base
points only the punctures ramify. Subtract the number
`|Pi_l| + c_inf` of removed points:

    chi(Sigma_l^nu) = 2 - 2g_l - |Pi_l| - c_inf
                    = d_l (2 - 2 g_{h_i} - N) - sum_{z in Pi_l} e_z
                    = d_l chi(h_i^nu) - E_l.   QED

**C2 (PROVED-HERE).** `E_l >= d_l - 1`, with equality iff
`Sigma_l^nu = A^1`; and `E_l = 0` iff `d_l = 1` and `Sigma_l -> h_i` is
proper (finite).

*Proof.* `Sigma_l^nu` is a smooth affine curve, so
`chi = 2 - 2g_l - n_l <= 1` with equality iff `g_l = 0, n_l = 1`, i.e.
`Sigma_l^nu = A^1`. Combine with C1 (Keller case). If `E_l = 0` there are
no punctures, so `psi_l` is proper, finite and unramified over `A^1`;
`A^1` is simply connected and `Sigma_l^nu` is connected, so `d_l = 1`. QED

**C3, plane coupling (PROVED-HERE).** *With `p_a(D) = (D-1)(D-2)/2`:*

    2 g_l + n_l = E_l - d_l + 2,                              (C3a)
    g_l = p_a(D_l) - delta_aff(Sigma_l) - delta_inf(Sigma_l),  (C3b)
    n_l <= D_l,                                               (C3c)
    delta_aff(Sigma_l) = sum over z in Sigma_l above Sp of delta_z(Sigma_l),
        each delta_z being the delta invariant of a sub-union of branches
        of a copy of the singularity (S_F, F(z))               (C3d)

*Proof.* (C3a) is `chi(Sigma_l^nu) = 2 - 2g_l - n_l` together with C1.
(C3b) is the genus formula for the projective plane curve
`bar Sigma_l subset P^2` of degree `D_l`, whose delta invariant splits into
affine and at-infinity parts; `Sigma_l` is singular only above `Sp` by A2
and C0. (C3c): the places of `bar Sigma_l` over the line at infinity have
intersection multiplicities with that line summing to `D_l`, each at least
`1`. (C3d) is A2. QED

C3 is the part that the abstract companion picture of repository packet
188 cannot see: it ties the Hurwitz data `(d_l, E_l, g_l)` of a component
to its *plane degree* `D_l`, and hence, through B1, to `deg a`, `deg P`,
`deg Q`. An immediate corollary used in §6: if `2g_l + n_l >= 3` then
`D_l >= 3`, because `n_l <= 2` forces `g_l >= 1` hence
`p_a(D_l) >= 1` hence `D_l >= 3`, while `n_l >= 3` forces `D_l >= 3` by
(C3c).

## 4. Summation: consistency with (E1) and the escape identity (D1, D2)

Group the components of `Sigma` by the component of `S_F` they dominate,
`l in L_i`. Write `Lambda_#` for the total number of components of
`Sigma`, `Ntot := sum_{p in Sp} n_p` (points of `Sigma` over `Sp`) and
`Btot :=` total number of branches of `Sigma` at points over `Sp`
(equivalently, number of points of the disjoint union of the
`Sigma_l^nu` lying over `Sp`).

**Input from the framework (not reproved here).**
`sum_{l in L_i} d_l = d_i = mu - m_i` (retained degree; framework §1 and
repository `B7`), and `(E1)`:
`sum_{p in Sp} (mu - n_p) = (mu-1) + sum_i m_i (beta_i - 1)`, which is the
`h_i^nu = A^1` case of the hypothesis-free form
`sum_p (mu - n_p) = (mu-1) - sum_i m_i (chi(h_i^nu) - beta_i)`.

**D1 (PROVED-HERE).** *Stratifying `Sigma` over `S_F \ Sp` and over `Sp`,*

    chi(Sigma)     = sum_i d_i (chi(h_i^nu) - beta_i) + Ntot,        (St)
    chi(Sigma)     = sum_l chi(Sigma_l^nu) - (Btot - Ntot),          (G)
    sum_l E_l      = sum_i d_i beta_i - Btot.                        (Esc)

*and, using A2 (etaleness),* `Btot = sum_{p in Sp} n_p b_p`, *where
`b_p = sum_i b_{i,p}` is the number of branches of `S_F` at `p`.*

*Proof.* (St): over `h_i \ Sp` the map is an unramified `d_i`-sheeted
cover of a curve with Euler characteristic `chi(h_i^nu) - beta_i`
(remove the `beta_i` branch points of `h_i^nu` over `Sp`), and the fibre
over `p in Sp` is `n_p` points. (G): normalizing `Sigma` replaces each
point over `Sp` by its branches, and `Sigma` is smooth elsewhere (A2), so
`chi` changes by `-(Btot - Ntot)`. (Esc): substitute C1 into (G) and
compare with (St):
`sum_l E_l = sum_i d_i chi(h_i^nu) - sum_l chi(Sigma_l^nu)
= sum_i d_i chi(h_i^nu) - chi(Sigma) - Btot + Ntot
= sum_i d_i beta_i - Btot`. The last claim is A2: each of the `n_p` points
of `Sigma` over `p` carries a germ isomorphic to `(S_F,p)`, hence exactly
`b_p` branches. QED

**D2 (PROVED-HERE, given (E1)).** *Summing C1 over all `l` reproduces
(E1). Explicitly, `sum_l chi(Sigma_l^nu) = 1 - mu(1 - chi(S_F)) +
sum_{p in Sp} n_p (b_p - 1)`, and if `S_F` is smooth (all `b_p = 1`) and
its components are pairwise disjoint, then*

    sum_l E_l = (mu - 1) - sum_i m_i,   hence   sum_i m_i <= mu - 1,

*which is exactly the (E2) budget, now obtained as the statement that
escape multiplicities are nonnegative.*

*Proof.* By (G) and `chi(X \ Sigma) = mu chi(T \ S_F)` (the etale covering
of framework (E1)), `chi(Sigma) = 1 - mu(1 - chi(S_F))`, and D1 gives the
displayed sum. For smooth `S_F` with disjoint components,
`b_p = 1`, `Btot = Ntot`, `sum_i beta_i = |Sp|`, so by (Esc)
`sum_l E_l = mu |Sp| - sum_i m_i beta_i - Ntot`, and (E1) in the form
`Ntot = mu|Sp| - (mu-1) - sum_i m_i(beta_i - 1)` gives
`sum_l E_l = (mu-1) + sum_i m_i(beta_i - 1) - sum_i m_i beta_i
= (mu-1) - sum_i m_i`. Nonnegativity of each `E_l` is the (E2) budget.
Using C2 instead of `E_l >= 0` sharpens it to
`sum_i m_i <= mu - 1 - sum_l (d_l - 1) = mu - 1 - (sum_i d_i) + Lambda_#`,
i.e. `Lambda_# >= (k-1) mu + 1` in the smooth case. QED

The sharpening is *not* new information: it is equivalent to
`sum_i m_i <= mu-1` again, because `Lambda_# <= sum_i d_i` always. It is
recorded because the *componentwise* version
`1 - chi(Sigma_l^nu) = E_l - d_l + 1 >= 0` is strictly finer than its sum,
and (C3) turns it into a degree statement.

**Where etaleness enters.** Only through `Btot = sum_p n_p b_p`. The
identities (St), (G), (Esc), (C1) and (E1) itself hold for any dominant
polynomial map that is a finite unramified covering over the complement of
`S'` (framework §3, general version). Control C below is a non-Keller map
for which everything passes except `Btot = sum_p n_p b_p`, which fails
`2 != 1`; that is the exact place where the local-isomorphism theorem A2
is consumed.

## 5. The k = 1, single-node example in full

**Passport.** `k = 1`; `S_F = h_1` irreducible with `h_1^nu = A^1`
(Jelonek) and exactly one singular point `p`, an ordinary node
(`b_{1,p} = 2`, `delta_p = 1`, two points `t_1, t_2` of `h_1^nu` over `p`);
no other special point, i.e. `Sp = {p}` and `beta_1 = 2`. Write
`m := m_1 >= 1`, `d_1 = mu - m`.

**Step 1 — (E1) determines everything.** `(E1)` reads
`mu - n_p = (mu-1) + m(2-1)`, i.e. `n_p = 1 - m`. Since `n_p >= 0` and
`m >= 1`:

    m_1 = 1,   d_1 = mu - 1,   n_p = 0,   chi(S_F) = 0,   chi(Sigma) = -(mu-1).

So in this passport the node **has no preimage at all**: `p` is a point of
`S_F` outside `F(X)`. (That is possible in principle — for `(x,xy)` the
nonproper line meets the image only at the origin — but here it is forced
for *every* `mu`.) In particular `Sigma` is smooth, `Btot = Ntot = 0`, and
by D1

    sum_l E_l = d_1 beta_1 - Btot = 2(mu - 1).

The (E2) budget `m_1 <= mu - 1` is satisfied with room to spare for
`mu >= 3`; the constraint that bites is `n_p >= 0`, which is (E1) alone.

**Step 2 — component data.** `sum_l d_l = d_1 = mu - 1`. Since no point of
`Sigma` lies over `p`, the whole fibre of `bar psi_l` over `t_1` and over
`t_2` consists of punctures, so `E_l = 2 d_l` for every `l`, and C1 gives

    chi(Sigma_l^nu) = d_l - 2 d_l = -d_l,     2 g_l + n_l = d_l + 2.

Each `Sigma_l` is a *smooth* affine plane curve (A2 plus `n_p = 0`), so
`delta_aff = 0` and (C3b) reads `g_l = p_a(D_l) - delta_inf(Sigma_l)`.
Because `2 g_l + n_l = d_l + 2 >= 3`, the corollary to C3 gives
`D_l >= 3` for every component, hence

    deg Sigma = sum_l D_l >= 3 * Lambda_#,    and with all d_l = 1:
    deg Sigma >= 3 (mu - 1).

**Step 3 — the minimal component shape is realizable.** For `d_l = 1`:
`psi_l` is an isomorphism `Sigma_l^nu -> A^1 \ {t_1,t_2}`, so
`(g_l, n_l) = (0,3)` and `p_a(D_l) = delta_inf(Sigma_l)`. Degrees 1 and 2
are excluded (`n_l <= D_l` and `g_l = 0` give `2g_l + n_l <= 2`), and
degree 3 occurs: the smooth affine cubic

    C : z (y^2 - 1) = 1,

is smooth in `A^2` (Groebner basis of `(f,f_y,f_z)` is `(1)`),
rational with parametrization `T -> (T, 1/(T^2-1))`, and its projective
closure `Y^2 Z - X^2 Z - X^3` meets the line at infinity `X = 0` in
`[0:0:1]` with multiplicity 2 and `[0:1:0]` with multiplicity 1; at
`[0:0:1]` the local equation is `Y^2 - X^2 - X^3`, an ordinary node, so
`delta_inf = 1 = p_a(3)` and `g_l = 0` with `n_l = 3` places at infinity.
Its two punctures `T = +-1` would have to be sent by `F` to the node `p`,
and the third place `T = infinity` to `xi = infinity` of `h_1`.

**Step 4 — where it stops.** Nothing above is contradictory, so the
single-node cell is **not excluded**. What it produces is a rigid
numerology: `m_1 = 1`, the node not in the image, `mu - 1` retained
sheets whose total escape is exactly `2(mu-1)`, and
`deg a(P,Q) >= 3(mu-1)` when all `d_l = 1`. Combined with §2
(`deg a(P,Q) <= D_w(a) = K * w`, and `w = m'_1 r s` in all computed
examples) this gives the *consistency* requirement
`3(mu-1) <= K m'_1 r s`, which is implied by the (ESC) bound
`mu - 1 <= r W = r m'_1` whenever `K s >= 3` — always true, since
`K >= 16` for a counterexample (Heitmann). So no contradiction is
available here, and I do not claim one.

**Honest note on the `n_p = 0` conclusion.** It depends on the passport
assumption `Sp = {p}` (no other special point). If `S_F` has a further
special point `q` with `n_q < d_1` the right-hand side of (E1) is shared
and `n_p` need not vanish. The forced statement is therefore: *a nodal
`S_F` with `k = 1` and no other special point forces `m_1 = 1` and an
empty fibre over the node.*

## 6. Controls run (EXACT-COMPUTATION)

All scripts are in this directory; `python3 -c "import sympy; print(sympy.__version__)"`
gives `1.14.0`. Working directory for every command:
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock`.

### 6.1 Local analytic type and reducedness

Invariants: `mult` (order of the lowest homogeneous part) and `milnor`
(`dim C{x,y}/(f_x,f_y)`, computed as the intersection multiplicity
`I_0(f_x,f_y)` by Fulton's algorithm, *Algebraic Curves* 3.3). Both are
analytic invariants of the germ, so A2 forces them to agree on the two
sides. Sanity values of the implementation (node 1, cusp 2, tacnode 3,
`E_6` 6, `D_4` 4) were checked before use.

Command:

    PYTHONDONTWRITEBYTECODE=1 python3 P-S08-sigma-components-localiso.py

Full output:

```
====================================================================
CONTROL 1 (NEGATIVE, non-Keller): F=(x, y^3+xy), a = discriminant
====================================================================
  check a vanishes on the critical-value parametrization t->(-3t^2,-2t^3):
    0
  a(P,Q) = 4*x**3 + 27*x**2*y**2 + 54*x*y**4 + 27*y**6
  factor : (x + 3*y**2)**2*(4*x + 3*y**2)
  [target] germ of S at the cusp point (0,0):
  S=cusp: at (0, 0)  mult=2  milnor=2  reduced=True
  [source] germ of Sigma = V(a(P,Q))_red at its preimage (0,0):
    reduced equation: 4*x**2 + 15*x*y**2 + 9*y**4
  Sigma_red: at (0, 0)  mult=2  milnor=3  reduced=True
  Sigma_scheme: at (0, 0)  mult=3  milnor=oo  reduced=False
====================================================================
CONTROL 2 (NEGATIVE, non-Keller quasi-finite): F_2=(x, x y^2+y)
====================================================================
  J = 2*x*y + 1
  critical set 1+2xy=0 -> image: P=x, Q = -1/(4*x)
  a = 4uv+1 (reduced, smooth);  a(P,Q) = 4*x**2*y**2 + 4*x*y + 1  = (2*x*y + 1)**2
  -> scheme preimage of a REDUCED curve is NON-reduced (etaleness fails)
  nonproper component a = u :  a(P,Q) = x   reduced=True
====================================================================
CONTROL 3 (POSITIVE): same F_2, cusp based at an ETALE target point
====================================================================
  a(P,Q) factors: 4*x**3 + 27*x**2*y**4 - 12*x**2 + 54*x*y**3 + 12*x + 27*y**2 - 4
  squarefree: True
  preimages of (1,0): [{x: 1, y: -1}, {x: 1, y: 0}]
  S=cusp   : at (1, 0)  mult=2  milnor=2  reduced=True
    J at (1, 0) = 1
  Sigma    : at (1, 0)  mult=2  milnor=2  reduced=True
    J at (1, -1) = -1
  Sigma    : at (1, -1)  mult=2  milnor=2  reduced=True
====================================================================
CONTROL 4 (POSITIVE, Keller): automorphism phi=(x+y^2, y)
====================================================================
  J = 1
  a(P,Q) = 4*x**3 + 12*x**2*y**2 + 12*x*y**4 + 4*y**6 + 27*y**2  squarefree: True
  S=cusp   : at (0, 0)  mult=2  milnor=2  reduced=True
  Sigma    : at (0, 0)  mult=2  milnor=2  reduced=True
====================================================================
CONTROL 5 (MUTATION): same F_2, same cusp, but based ON a critical value
====================================================================
  F_2(1,-1/2) = (1, -1/4)
  J at (1,-1/2) = 0
  a(P,Q) squarefree: True
  S=cusp   : at (1, -1/4)  mult=2  milnor=2  reduced=True
  Sigma    : at (1, -1/2)  mult=2  milnor=5  reduced=True
  (preimages of the cusp point on P=1: y with y(y+1)... )
  solve: [{x: 1, y: -1/2}]
```

Reading: **control 1** and **control 2** are negative controls (non-Keller,
`J` vanishing somewhere on the preimage) and both break A1 *and* A2:
a cusp `(2,2)` becomes a tacnode `(2,3)`, and a smooth reduced
discriminant pulls back to a double line. **Controls 3 and 4** are
positive: at points where `J != 0` the pair `(mult, milnor)` is preserved
exactly, both for a genuine Keller map (an automorphism) and for the
etale locus of a non-Keller map. **Control 5** is the mutation of control
3: the same cusp, translated so that its centre is a critical *value*;
the preimage germ jumps to `(2,5)` and the fibre count drops from 2 to 1.
So the statement really uses etaleness at the point, not global Keller.

### 6.2 Degree law

Command:

    PYTHONDONTWRITEBYTECODE=1 python3 P-S08-sigma-components-degree.py

Full output:

```
====================================================================
(D1) degree law for a(P,Q), Keller-shaped top forms
====================================================================
  H = x**2 + x*y - y**2  r,s = 2 3  alpha,beta = 3 5
  deg P = 4  deg Q = 6
  generic a:
    a = u**3 + u*v + v**2 + 1
    D_w = 12   deg(a)*max(degP,degQ) = 18
    (r,s)-weighted top form = u**3 + v**2, Lambda = 52
    deg a(P,Q) = 12   ->  equality with D_w: True
  one top monomial:
    a = u**4 + v + 1
    D_w = 16   deg(a)*max(degP,degQ) = 24
    (r,s)-weighted top form = u**4, Lambda = 81
    deg a(P,Q) = 16   ->  equality with D_w: True
  MUTATION Lambda=0:
    a = 25*u**3 + u*v - 27*v**2 + 1
    D_w = 12   deg(a)*max(degP,degQ) = 18
    (r,s)-weighted top form = 25*u**3 - 27*v**2, Lambda = 0
    deg a(P,Q) = 10   ->  equality with D_w: False
====================================================================
(D2) Lambda' lemma: weighted leading form of a_h vanishes at (a,b)
====================================================================
  r,s,m = 2,3,1:  param leading (a,b) = (3,5)
    a_h has bidegree 3, (r,s)-w-degree 6
    weighted top form: 25*u**3 - 27*v**2
    Lambda' = a_w(a,b)     = 0
    MUTATION a_w(a+1,b)    = 925
  r,s,m = 2,3,2:  param leading (a,b) = (2,7)
    a_h has bidegree 6, (r,s)-w-degree 12
    weighted top form: 2401*u**6 - 784*u**3*v**2 + 64*v**4
    Lambda' = a_w(a,b)     = 0
    MUTATION a_w(a+1,b)    = 866761
  r,s,m = 3,4,1:  param leading (a,b) = (1,-2)
    a_h has bidegree 4, (r,s)-w-degree 12
    weighted top form: 8*u**4 + v**3
    Lambda' = a_w(a,b)     = 0
    MUTATION a_w(a+1,b)    = 120
  r,s,m = 1,1,3:  param leading (a,b) = (5,2)
    a_h has bidegree 3, (r,s)-w-degree 3
    weighted top form: 8*u**3 - 60*u**2*v + 150*u*v**2 - 125*v**3
    Lambda' = a_w(a,b)     = 0
    MUTATION a_w(a+1,b)    = 8
```

Reading: §(D1) confirms B1 including the designed mutation
(`Lambda = 0` makes `deg a(P,Q)` drop from the predicted 12 to 10), and
shows the gap between `D_w(a)` and the coarse bound `deg(a) max(p,q)`
(12 vs 18, 16 vs 24). §(D2) confirms B2 in four cases, each with a
mutation control at `(a+1,b)` that is nonzero.

### 6.3 Euler / escape identities

The checker takes a passport `(mu; per-component d_i, m_i, beta_i,
chi(h_i^nu); Sp with n_p, b_p; per-source-component d_l, E_l, chi;
chi(Sigma); Btot)` and tests (H) = C1, `deg` = `sum_{l in L_i} d_l = d_i`,
(G), (St), (Esc) and (Et) = `Btot = sum n_p b_p` and (E1).

Command:

    PYTHONDONTWRITEBYTECODE=1 python3 P-S08-sigma-components-euler.py

Output (107 lines; **truncated**: raw lines 47-81 are omitted here. They
contain the symbolic `(E1)` solve `n_p = 1 - m` for the node passport --
reproduced in full in 6.4 below -- and the four node-passport instances
(`mu = 2, 5, 17` with all `d_l = 1`, and `mu = 5` with one component of
degree 4), each of which prints `PASS` on all seven checks):

```
====================================================================
CONTROL A (non-Keller, proper): F=(x,y^2), S = discriminant {v=0}
====================================================================
  Sigma = V(Q)_red = {y=0} -> {v=0}, (x,0)->(x,0), iso
  passport A
    H   : PASS
    deg : PASS
    G   : PASS
    St  : PASS
    E   : PASS
    Et  : PASS
    E1  : PASS
====================================================================
CONTROL B (non-Keller, quasi-finite): F_2=(x, x y^2+y)
====================================================================
  S = {u=0} u {4uv+1=0};  pullbacks: x    and (2*x*y + 1)**2
  Sigma_1={x=0}~A^1 -> h_1={u=0}~A^1 iso;  Sigma_2={2xy+1=0}~C* -> h_2~C* iso
  passport B
    H   : PASS
    deg : PASS
    G   : PASS
    St  : PASS
    E   : PASS
    Et  : PASS
    E1  : PASS
  independent check chi(X-Sigma) = mu*chi(T-S): 0 = 0
====================================================================
CONTROL C (non-Keller, NOT etale over S): F=(x, y^3+xy), S = cusp
====================================================================
  a(P,Q) = (x + 3*y**2)**2*(4*x + 3*y**2)   (non-reduced)
  Sigma_red = {x+3y^2=0} u {4x+3y^2=0}: two smooth parabolas,
  both mapping isomorphically onto the cusp normalization A^1,
  meeting only at the origin (tacnode), which lies over the cusp point.
  passport C
    H   : PASS
    deg : PASS
    G   : PASS
    St  : PASS
    E   : PASS
    Et  : FAIL  (expected: F is not etale here)
    E1  : PASS
  -> (Et) fails exactly as it must: Sigma has 2 branches over the cusp
     point while n_p*b_p = 1. F is not etale at the origin (J=3y^2+x).
====================================================================
HYPOTHETICAL KELLER PASSPORT: k=1, S irreducible with a single node
====================================================================
  [... raw lines 47-81 omitted: the symbolic solve n_p = 1 - m, then the
   node passports mu=2,5,17 (all d_l=1) and mu=5 (one component of
   degree 4); all seven checks PASS in each ...]
====================================================================
MUTATION CONTROLS (each must FAIL the identity it breaks)
====================================================================
  M1: n_p = 1 instead of 0  (breaks E1, and G/St)
    H   : PASS
    deg : PASS
    G   : FAIL
    St  : FAIL
    E   : FAIL
    Et  : PASS
    E1  : FAIL
  M2: E_l off by one        (breaks H and E)
    H   : FAIL
    deg : PASS
    G   : PASS
    St  : PASS
    E   : FAIL
    Et  : PASS
    E1  : PASS
  M3: d_l = 2 instead of 4  (breaks deg and H)
    H   : FAIL
    deg : FAIL
    G   : PASS
    St  : PASS
    E   : PASS
    Et  : PASS
    E1  : PASS
```

Reading: controls **A** (`(x,y^2)`, proper, ramified) and **B**
(`(x,xy^2+y)`, nonproper *and* ramified, with a target component whose
normalization is `C^*` rather than `A^1`) pass every identity, which is the
positive control for the general (non-Keller) form of C1/D1/(E1);
control **B** also verifies `chi(X - Sigma) = mu chi(T - S)` independently
(`0 = 0`). Control **C** (`(x,y^3+xy)`, cuspidal `S`) passes every
identity *except* (Et): `Sigma` has two branches over the cusp point while
`n_p b_p = 1`. This is the designed negative control for the one step of
§4 that consumes etaleness; note that (E1), (St), (G) and (Esc) survive it,
so those are not the place where Keller enters. The three mutations
M1 (`n_p` shifted by 1), M2 (`E_l` shifted by 1) and M3 (`d_l` wrong)
each fail exactly the identities they break and no others.

### 6.4 The node passport and its minimal component

Command:

    PYTHONDONTWRITEBYTECODE=1 python3 P-S08-sigma-components-node.py

Full output:

```
====================================================================
(i) (E1) for k=1, S_F irreducible with one node p, Sp={p}, beta_1=2
====================================================================
    Eq(mu - n_p, m + mu - 1)   =>  n_p = 1 - m
    n_p >= 0 and m >= 1  =>  m = 1, n_p = 0, d_1 = mu - 1
    escape: sum_l E_l = d_1*beta_1 - Btot = 2*mu - 2
    C3a for a component: 2g_l + n_l = E_l - d_l + 2 = d_l + 2   (E_l = 2 d_l since Btot=0)
====================================================================
(ii) d_l = 1 forces (g_l,n_l) = (0,3); plane degree D_l >= 3
====================================================================
    D_l = 1: a line has n=1, g=0 -> 2g+n = 1 != 3   EXCLUDED
    D_l = 2: a conic has n<=2 and g=0 -> 2g+n <= 2 != 3   EXCLUDED
    D_l = 3: realizable.  Candidate C: z*(y^2-1) - 1 = 0
    f = y**2*z - z - 1    total degree 3
    Groebner basis of (f, f_y, f_z) = [1]  -> affine curve is SMOOTH
    rational parametrization  T -> (y,z) = (T, 1/(T^2-1)):
      f at the parametrization = 0
    places at infinity: normalization is P^1 minus {T=1,T=-1,T=oo}
      -> g = 0, n = 3, chi = -1 = d_l - E_l = 1 - 2   CONSISTENT
    homogenization (chart X): -X**3 - X**2*Z + Y**2*Z
    intersection with the line at infinity X=0: Y**2*Z
      Y^2*Z = 0 -> [0:0:1] with multiplicity 2, [0:1:0] with
      multiplicity 1; total 3 = D_l, as Bezout requires.
    chart Z=1 near [0:0:1]: F = -X**3 - X**2 + Y**2   lowest form: -(X - Y)*(X + Y)
      -> an ordinary NODE at infinity: delta_inf = 1, two places there,
      plus one place at [0:1:0]; so n_l = 3 places and
      g_l = p_a(3) - delta_aff - delta_inf = 1 - 0 - 1 = 0.  CONSISTENT
====================================================================
(iii) MUTATION: the same test for a conic z*(y^2-1)-1 -> z*y-1 (degree 2)
    g = y*z - 1  degree 2  parametrization T -> (T,1/T): normalization P^1 minus 2 points,
    2g+n = 2 != 3  -> cannot be a d_l=1 component of the node passport
```

Reading: `n_p = 1 - m` is an exact solve, not an estimate; the cubic
`z(y^2-1) = 1` is an exact positive control that the forced
`(d_l, g_l, n_l) = (1,0,3)` shape exists as a plane curve (so the
numerology of §5 is not vacuous), and the conic is the mutation showing
that degrees below 3 cannot carry that shape.

## 7. First unsupported step, and what survives

**First unsupported step.** In B3: the passage from "`Lambda'_i = 0` at the
Chau leading pair `(a,b)`" to "`Lambda = 0` at the Keller top-form pair
`(alpha,beta)`" needs the identification `alpha^s/beta^r = a^s/b^r`, and
the proof of that identification given above assumes that *some* place of
`Sigma` over `xi = infinity` lies in a direction `[x_0:y_0]` of the source
line at infinity with `H(x_0,y_0) != 0`. There are `K >= 16` directions
where `H` vanishes, and nothing here excludes that all such places sit
there. Everything in §1, §3, §4, §5 is independent of B3.

**Lemmas that survive regardless of B3** (all proved above, all
independent of each other):

* A1 (`a(P,Q)` squarefree, `Sigma` its reduced zero set),
* A2 (germ isomorphism, with the two explicit warnings),
* B1 (weighted-degree law with the exact `Lambda != 0` criterion),
* B2 (the `Lambda'` lemma, a statement about `a_i` alone),
* C1, C2, C3 (Hurwitz, `E_l >= d_l - 1`, plane-genus coupling),
* D1, D2 ((Esc) and the (E1)/(E2) consistency, with the etale step isolated),
* §5 (the forced numerology of the single-node cell).

**A second, smaller gap.** In §5 Step 4 I used `w = m'_1 r s` for the
`(r,s)`-weighted degree of the component equation. That held in all four
computed cases of §(D2), but it is stated here as **CONJECTURE**, not
proved; the consistency remark of Step 4 is therefore conditional (and it
is a consistency remark, not a constraint, so nothing depends on it).

## 8. Literature comparison

* **Jelonek 1993** (`10.4064/ap-58-3-259-266`) and **Chau 2004**
  (`10.4064/ap84-3-2`) are imported at the level the framework states them
  (`h_i^nu = A^1`, one place at infinity, parametrization degrees
  `(m'_i r, m'_i s)`). I did **not** read either paper in this round:
  memory-based, *verify at theorem level*. They are used in C1 (only to
  put `chi(h_i^nu) = 1`; C1 itself is stated for general `chi(h_i^nu)`)
  and in B2 (essentially).
* **A2 is a proof of an assertion the framework already makes** (§1,
  "`Sigma -> S_F` is a local isomorphism onto its image"). Its content
  here is the precise form (formal/analytic, not Zariski), the component
  refinement, and the demonstration by control that it is not free.
* **Repository overlap.** Route-ledger entries of 20 September 2026,
  `research/r30-general-polar-rules/frontier-survivor-gluing-20260919/188-retained-companion-hurwitz/`
  (AUTHOR-PROOF + Luna review, PASS WITH SCOPE) and the `189` smooth
  retained-companion rigidity, already run the Riemann-Hurwitz argument for
  the retained companion `C_i = F^{-1}(D_i)` after base change to `A^1_{t_i}`
  and closure in the finite normalizer, with generic degree `mu - m_i`.
  C1 and C2 of this packet are the same mathematics carried out instead on
  the affine plane curve, where the punctures stay punctures rather than
  becoming ramification of a closure; my `E_l >= d_l - 1` with equality iff
  `Sigma_l^nu = A^1` is the affine counterpart of 189's `n = 1` conclusion
  under its smoothness hypothesis, obtained here without that hypothesis
  but also without 189's stronger conclusion. **I claim no novelty for
  C1/C2 against 188/189.**
* **Possibly new, novelty unresolved:** B1 (weighted-degree law for
  `deg Sigma` with the `Lambda` criterion), B2, and C3 (the plane-genus
  coupling of the Hurwitz data). These are elementary and may well be in
  the non-properness literature (Jelonek's degree bounds for `S_F`,
  Vitushkin-type covering arguments); priority is **not** verified, so
  novelty stays open.
* **Admissibility (framework §4).** (a) the conclusions are not equivalent
  to JC2; (b) the Keller hypothesis is used in named places: etaleness in
  A1/A2/D1 and the constant-Jacobian top-form structure
  `P_top = alpha H^r, Q_top = beta H^s` in B1/B3; (c) the tests are finite
  and were run; (d) grep of `docs/route-ledger.md` and of
  `blocked_inferences` in `docs/proof-graph.yaml` for
  `sigma / preimage / local iso / Riemann-Hurwitz / normalization / genus
  formula` returned the 188/189 companion lane (overlap declared above) and
  no blocked inference that this packet crosses.

## 9. Non-claims

No JC2 progress. No new exclusion of any passport cell: the single-node
cell of §5 ends **consistent**. `Sigma = empty <=> F` automorphism is a
detector, not a mechanism, and is not used as evidence. The escape
inequality `sum_i m_i <= mu - 1` recovered in D2 is the already-known (E2)
budget, re-derived, not strengthened. Nothing in this packet was written
to the repository.
