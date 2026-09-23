# Uniform Lemma N for gcd >= 2 charts: reduction to one branch inequality, and its JC2-equivalence at constant J

Worker: Fable/Claude (Opus 5), 22 September 2026, at main
`ce2a687b470bd33c12d10d7a5e76042d0f764e18` (start) / `4a5c20c77398dad580c9b52d5eb795b0bd6d5503`
(during the run). **AUTHOR-PROOF** for the lemmas below; no promotion; no git operations by
this worker. Exact algebra replayed by the scripts in this directory (`receipt.txt`).
Consumers: Theorem RL (`research/route-A-20260921/CI-37e70a97-astra/01-…`, reviewed at
scope), CHART-gcd2 §6's residual list, PLAN P1-AT.

Summary. (1) **Lemma D'** (§1): for a constant-leading pair with `J = rho in C[u]\{0}`, `u` is
integral over `C[A,B]` as soon as `deg_u A_Z(Z_i(u),u) < deg rho + 1` for every Puiseux root
`Z_i` of every fibre `A - X_0` (`X_0 in C`); the second Lemma D condition (`X_0`-independent
discriminant degree) is a *consequence*, not a hypothesis. Consequently Case F of every
bidegree is closed by a one-line weight count, and in Case S the only missing input for
**every** bidegree is the lower bound (LB): `deg rho >= (d-1) w - 1` (or its cluster-refined
form (LB')). (2) **Theorem J** (§2): statement (U) of `01-target-and-bridge.md` restricted to
constant `rho` is equivalent, over all bidegrees, to the two-dimensional Jacobian conjecture;
per bidegree it is equivalent to "no Keller pair has `Z`-degrees `(d,N)` with constant
`Z`-leading coefficients". Hence (LB) uniform in `(d,N)`, or (U) uniform in `(d,N)`, implies
JC2, and the requested uniform Lemma N is **JC2-hard**. Against the registry reading of
Heitmann's leading-form theorem (HEIT90-T112), the constant-`J` slice of every `g = 2`
bidegree with integral `w` is classical (equal multiplicities), while `g >= 3` bidegrees
such as `(6,9)` with face `(Z - c u^w)^4 (Z + 2c u^w)^2` lie in a sector Heitmann's theorem
admits: a proof of (U) there is a new partial JC2 statement. (3) Computations (§3): explicit
pairs and degree data for the next bidegrees, the predicted `(4, 4k+2)` formulas, and the
controls. (4) The exact residual is stated in §4 with SCOPE/CONSUMER/CONTROLS/NON-CLAIMS.

Notation as in CHART-gcd2 §1-3: `A = Z^d + sum_(i<d) a_i(u) Z^i` (depressed, `a_(d-1) = 0`),
`B` of `Z`-degree `N` with `lc_Z B in C^*` (Fact 0), `J(A,B) = rho(u) != 0`,
`w := max_i deg a_i/(d-i) > 0`, weights `wt Z = w`, `wt u = 1`, top faces `A_0, B_0`; Case F:
`J(A_0,B_0) != 0`; Case S: `J(A_0,B_0) = 0`, then (Lemma A's Euler argument, UFD)
`A_0 = H^(d')`, `B_0 = c H^(N')`, `H` monic weighted-homogeneous of `Z`-degree `g = gcd(d,N)`,
`d = g d'`, `N = g N'`, `d' >= 2`. `K_infty := ∪_e C((u^(-1/e)))`, `deg_u` = pole order at
`u = infinity`. Lemmas R, B, D, E are those of CHART-gcd2 §1-2 (author level there).

## 1. Lemma D': the discriminant condition is automatic

**Lemma D'.** Let `A in C[u][Z]` be monic of `Z`-degree `d >= 1`, `B in C[u][Z]`, and
`J(A,B) = rho in C[u]\{0}`. Assume

    (a)  for every X_0 in C and every root Z_i(u) in K_infty of A - X_0:
         deg_u A_Z(Z_i(u),u) < deg rho + 1.

Then `u` is integral over `C[A,B]`; moreover `lc_u Disc_Z(A - X) in C^*` and
`deg_u Res_Z(A - X, B - Y) = d (deg rho + 1) - deg_u Disc_Z(A - X)`.

Proof. Put `P := Res_Z(A - X, B - Y) in C[X,Y][u]`, `D := deg_u P`, `p_D in C[X,Y]` its
leading coefficient, and `Delta(X) := Disc_Z(A - X) in C[X][u]`, `delta_gen := deg_u Delta`.
Fix `X_0 in C`. The roots `Z_1, …, Z_d in K_infty` of `A - X_0` are distinct (Lemma B: a
repeated root kills `rho`), and by Lemma B `(B(Z_i))' = rho / A_Z(Z_i)`. By (a) the series
`rho / A_Z(Z_i)` has degree `> -1`, so `B(Z_i)` has degree
`D_i(X_0) := deg rho + 1 - deg_u A_Z(Z_i) > 0` with leading coefficient
`lc(rho) / (D_i · lc A_Z(Z_i)) != 0`. For every `Y_0 in C`,
`P(X_0,Y_0,u) = ± prod_i (B(Z_i) - Y_0)` (resultant of the monic `A - X_0` with `B - Y_0`),
hence

    deg_u P(X_0,Y_0,u) = sum_i D_i(X_0) = d (deg rho + 1) - delta(X_0),
    delta(X_0) := sum_i deg_u A_Z(Z_i) = deg_u Delta(X_0,u),                        (1.1)

using `Disc_Z(A - X_0) = ± prod_i A_Z(Z_i)`; the leading coefficient of `P(X_0,Y_0,u)` is
`prod_i lc B(Z_i) != 0`. Two trivial inequalities: `deg_u P(X_0,Y_0,u) <= D` for all
`(X_0,Y_0)`, and `delta(X_0) <= delta_gen` for all `X_0`, with equality iff
`(lc_u Delta)(X_0) != 0`. Pick `X_0` with `(lc_u Delta)(X_0) != 0` and `Y_0` with
`p_D(X_0,Y_0) != 0` (nonempty Zariski-open conditions): (1.1) gives
`D = d(deg rho + 1) - delta_gen`. Now for arbitrary `X_0`, (1.1) and `deg_u P(X_0,Y_0,u) <= D`
give `delta(X_0) >= delta_gen`, hence `delta(X_0) = delta_gen`: the polynomial `lc_u Delta in
C[X]` has no root, so it is a nonzero constant. Then (1.1) gives `deg_u P(X_0,Y_0,u) = D` for
every `(X_0,Y_0) in C^2`, i.e. `p_D` vanishes nowhere on `C^2`, so `p_D in C^*`, and Lemma R
gives integrality. ∎

Remarks. (i) Lemma D is Lemma D' plus a redundant hypothesis; Theorem 46's proof only needs
its (N.1) (`deg A_Z(Z_i) < 3w <= deg rho + 1`), not the finer (N.2). (ii) Nothing in the
proof uses `gcd(d,N)`, the top faces, or Lemma E. (iii) The hypothesis must hold on *every*
fibre: a single fibre with a root `Z_i` of `deg A_Z(Z_i) >= deg rho + 1` is exactly a bounded
branch (Lemma B), and then `u` is not integral. So (a) is also necessary.

**Corollary 1.1 (what remains per bidegree).** Let `(A,B)` be as in (U) with adapted weight
`w`. All roots of all fibres have `deg_u Z_i <= w` (the top face of `A - X_0` is `A_0` for every
`X_0`), so `deg_u A_Z(Z_i) <= (d-1) w` always; in Case S every root has at least `d' - 1 >= 1`
other roots at distance of degree `< w` (its cluster: the roots with the same leading term
`gamma u^w`, of size `>= d'` because every root of `A_0(Z,1) = H(Z,1)^(d')` has multiplicity
`>= d'`), so `deg_u A_Z(Z_i) < (d-1) w` in Case S. Hence:

- **Case F is closed for every bidegree.** `J(A,B) = J(A_0,B_0) + (lower weight)` with
  `J(A_0,B_0) != 0` weighted homogeneous of weight `(d+N-1)w - 1`, so
  `deg rho = (d+N-1)w - 1` and `deg rho + 1 = (d+N-1) w > (d-1) w >= deg A_Z(Z_i)` for every
  root of every fibre; Lemma D' applies. (This replaces the isobaric resultant argument of
  the cubic packet §2.4-2.5; it does not use `gcd(d,N) = 1`.)
- **Case S reduces to a lower bound on `deg rho`.** Sufficient (LB): `deg rho >= (d-1) w - 1`.
  Exact (LB'): `deg rho + 1 > max_(X_0, i) deg_u A_Z(Z_i) = max_(X_0,i) [ (d - n_i) w +
  sum_(j in cluster(i), j != i) deg_u (Z_i - Z_j) ]`, `n_i` the cluster size, which is also
  necessary (Remark (iii)).

For `(4,6)`: Lemma N gives `deg rho = (m+3) w - 1 >= 4w - 1 > 3w - 1`, so (LB) holds and
Theorem 46 follows from Lemma D' alone; the `X_0`-independence of the discriminant degree,
`(m+6) w`, is then a corollary rather than an input.

## 2. Theorem J: the constant-`J` slice of (U) is the Jacobian conjecture

**Theorem J.** (i) Let `(d,N)` be a nondividing bidegree (`d ∤ N`, `N ∤ d`, `d, N >= 2`).
Statement `(U)_(d,N)` restricted to constant `rho` is equivalent to: *no pair `A, B in C[Z,u]`
with `J(A,B) in C^*`, `Z`-degrees `(d,N)` and constant `Z`-leading coefficients exists.*
(ii) Statement (U) for all nondividing `gcd >= 2` bidegrees, together with the reviewed
coprime constant-leading theorem (CUBIC-cascade Theorem 2) and the divisibility descent,
implies the two-dimensional Jacobian conjecture; conversely JC2 implies (U) at constant `rho`
for every bidegree. (iii) In particular the lower bound (LB), or (LB'), proved uniformly in
`(d,N)` implies JC2.

Proof. (i) `⇐`: vacuous. `⇒`: let `(A,B)` be such a pair. `(U)_(d,N)` gives `u` integral over
`C[A,B]`; `Z` is integral over `C[A][u]` (`A` monic in `Z`), so `C[Z,u]` is integral, hence
finite, over `C[A,B]`. The map `F = (A,B): C^2 -> C^2` is then finite and étale (`J in C^*`),
i.e. a finite covering of the simply connected `C^2`, so it is an isomorphism and
`C[A,B] = C[Z,u]`. Specialize `u = u_0`: from `Z = G(A,B)` we get
`C[A(Z,u_0), B(Z,u_0)] = C[Z]` with `deg A(Z,u_0) = d`, `deg B(Z,u_0) = N` (constant leading
coefficients), and the Abhyankar-Moh epimorphism theorem (AM73, registry `AM73-DEF`/…; the
classical one-variable statement) gives `d | N` or `N | d`: contradiction.
(ii) Let `(P,Q) in C[x,y]^2` with `J(P,Q) = kappa in C^*`. Choose linear coordinates `(Z,u)`
in which the top-degree forms of `P` and `Q` vanish neither at `(1:0)` nor at `(0:1)`; then
`P, Q` are polynomials in `Z` over `C[u]` with constant leading coefficients and `Z`-degrees
`(d,N) = (deg P, deg Q)`, and likewise in `u` over `C[Z]`. If `d | N` replace `Q` by
`Q - lambda P^(N/d)` (same ring `C[P,Q]`, same `J`; the new leading coefficient is constant by
Fact 0); iterate until the `Z`-degrees are nondividing or one of them is `<= 1`. The cases
`d <= 1` or `N <= 1` give integrality directly (`A = Z + a_0(u)`: after `Z' = Z + a_0`,
`J = B'_u in C[u]` forces `B' = R(u) + S(Z')`, `R' = kappa != 0`, and `u` is integral over
`C[R(u)]`; `N = 0` forces `d <= 1`). Coprime nondividing bidegrees are the reviewed Theorem 2;
`gcd >= 2` nondividing ones are (U). So `u` is integral over `C[P,Q]`, symmetrically `Z` is,
`C[Z,u]` is finite over `C[P,Q]`, and as in (i) the Keller map is an isomorphism. Conversely,
under JC2 every Keller pair is an automorphism and `u` is trivially integral.
(iii) Lemma D' and Corollary 1.1. ∎

**Consequences for the assignment.**

1. The requested *uniform* Lemma N (a proof of (LB)/(LB') for all `(d,N)`) is JC2-hard: any
   bookkeeping argument that succeeded uniformly would prove JC2. The honest outcome of this
   worker is therefore stopping rule (4) of the preamble: the first open implication is
   isolated, and it is the conjecture itself in its constant-`J` slice. Nonconstant `rho`
   (the RL entrance has `rho = -q u^(e-1)`, `e >= 1`, so `e = 1` *is* the constant slice) does
   not escape this: (U) is a single statement over all `rho`.
2. Per bidegree, `(U)_(d,N)` is a partial JC2 statement plus a genuinely new nonconstant-`J`
   statement. Which partial JC2 statement? Comparison with the registry reading of Heitmann's
   leading-form theorem (HEIT90-T112: for `J = 1` exactly and any monomial valuation with both
   weights positive, the leading form is `a Alpha^m Beta^n` with `Alpha, Beta` linear and
   `m != n`, or `a x^M (y + zeta x^(integral))^n`, or the mirror): in Case S with `w in Z`,
   `A_0 = H(Z,u)^(d')` where `H(Z,u) = u^(gw) H(Z/u^w, 1)` splits into linear factors
   `Z - gamma_l u^w` with multiplicities `mu_l`, so `A_0 = prod_l (Z - gamma_l u^w)^(d' mu_l)`.
   - `g = 2`: `H = Z^2 + h_0 u^(2w)`, `h_0 != 0`, two factors with equal multiplicities
     `d' = d'`. Excluded by T1.12 at `w in Z`. So the constant-`J` slice of every `g = 2`
     bidegree (`(4,6)`, `(4,10)`, `(6,8)`, `(6,10)`, `(4,4k+2)`, `(6, 6k±2)`, …) with `w in Z`
     is classical; for `w in Z + 1/2` (`H = Z^2 + h_0 u^(odd)` irreducible) the registry text
     does not decide and the primary text was not consulted (NON-CLAIM).
   - `g >= 3`: `H` may have a repeated root. `(6,9)`: `H = (Z - c u^w)^2 (Z + 2c u^w)`
     (depressed, `c != 0`) gives `A_0 = (Z - cu^w)^4 (Z + 2cu^w)^2`, `m = 4 != n = 2`: a form
     T1.12 admits. `(8,12)`: `H = (Z - cu^w)^3 (Z + 3cu^w)` gives `(m,n) = (6,2)`, admitted.
     `(6,9)` with squarefree `H` (three clusters) and `(8,12)` with `H = (Z^2 + u^(2w))^2` or
     with three or four distinct roots are excluded by T1.12 (too many factors, or `m = n`).
   So a proof of `(U)_(6,9)` or `(U)_(8,12)` by the Theorem 46 method would exclude, in its
   constant-`J` slice, hypothetical Keller pairs whose leading forms pass Heitmann's theorem;
   it must be handled with the scrutiny of a JC2 partial proof, and its novelty is exactly
   that of a new leading-form exclusion. `(4,N)` and `(6, N)` with `g = 2` have no such
   sector at integral `w` (their new content is the nonconstant-`rho` statement and the
   half-integral `w` case).
3. What the K-bookkeeping can still deliver without JC2-strength: a proof of (LB) for a
   fixed bidegree family whose constant-`J` slice is classical (e.g. `d = 4`, all
   `N = 4k+2`), where the Newton-polygon casework is finite in the weight parameters but
   uniform in `k`; §3 records the predicted formulas and the computational evidence.
