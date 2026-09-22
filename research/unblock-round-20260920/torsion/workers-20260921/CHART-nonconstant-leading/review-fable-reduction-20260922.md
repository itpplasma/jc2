# Independent hostile review: CHART-nonconstant-leading (Theorem 2 reduction, Theorem 3, Corollaries 4.1/4.2)

Reviewer: fresh Fable/Claude (Opus) reviewer, 22 September 2026, no prior
context. Read first: `CLAUDE.md` (computational trust; scope and review),
`docs/agent/research-workflow.md` section 6, `docs/target.md`. JC2 remains
OPEN; nothing here is a source exclusion beyond the algebraic chart
contract stated below. No git operations except `rev-parse` / `hash-object`.

## FROZEN INPUTS

`git rev-parse HEAD` = `32213c06def9c9ca56645e5060a5152a1f6387e7`
(candidate files are untracked in the working tree; blob ids by
`git hash-object`).

| file | blob |
|---|---|
| candidate `02-result.md` | `7e71a761e0c53f55ca29530455136023c31d02b8` |
| candidate `01-target-and-bridge.md` | `617e673c918398998bb5af99e3a25771df4629f2` |
| candidate `README.md` | `66f0fe0deaae910c33f14d3e8b8ec4d12f22a589` |
| candidate `receipt.txt` | `3d44fad39326c639be5a68a941c247fe1b4b4cab` |
| candidate `check_reduction.py` | `46eb090ba39307f8f1c097a53e5e615a3119164e` |
| candidate `cascade_nonconstant.py` (read, not replayed) | `3ed1b854fa5c504a9401dc8713ce379527a7b8e0` |
| `CUBIC-cascade/02-result.md` (Theorem 2 section 2.6, Theorem 1', section 3) | `216738e50b2eb4e73ccf71d00709025d96f24fac` |
| `CUBIC-cascade/review-luna-repair-20260921/review.md` | `05b2e31ecb74b9c8475063c7ef83efe701a92bb5` |
| `CUBIC-cascade/review-luna-repair-20260921/followup-review.md` | `7f3fd9f0341d5e6f5db30de37c6e707fa9bfc740` |
| `CUBIC-cascade/review-luna-repair-20260921/final-review.md` (PASS at scoped status, incl. d=1) | `ab6918ee2dfa3cd414851f0d82e944f1f51e2db5` |
| `CUBIC-cascade/review-fable-cubic-cascade-20260921.md` | `e856fe7f30fa2da34af8b414540bb80fdb1ac1ea` |
| `route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` (Theorem RL) | `8440220cc91ab131ff88349acad814d18cb38f63` |
| `route-A-20260921/CI-37e70a97-astra/review-ci-20260921/review.md` | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` |
| `route-A-20260921/CI-37e70a97-astra/03-legal-target-descent-and-unresolved-coverage.md` | `c0854fe291e3710bd4e21c18f75c244a92740d30` |
| `final-assembly-20260921/06-coverage-refresh-20260922.md` (section 7) | `86f5393c6c6949c649669cebe0a205bcbcf38f32` |
| `docs/target.md` / `docs/agent/research-workflow.md` | `de4fa08a…` / `d76ff073…` |
| this reviewer's `review_check_fable_reduction_20260922.py` | `8a572b02d3a89604df8386051f49dc5898cb5757` |

Receipt: `review-fable-reduction-20260922-receipt.txt` (same directory).
Scratch: `/mnt/storage/claude-scratch/jc2/review-chart-nonconstant/`.

## VERDICT PER CLAIM

**Step 0 / leading-coefficient shape (1.1): PASS.** The shape
`a_d = alpha h^d`, `b_N = beta h^N` with a COMMON `h` is derived, not
assumed: the `Z^(d+N-1)` coefficient of `J` is `d a_d b_N' - N a_d' b_N`
(my R0, symbolic), it must vanish since `d+N-1 >= 1`, hence
`(b_N^d/a_d^N)' = 0`, and unique factorisation with `gcd(d,N) = 1` gives
`ord_p(a_d) = d m_p`, `ord_p(b_N) = N m_p` for every irreducible `p`.

**Theorem 2 (reduction `A, B in C[hZ,u]`, `h | rho`): PASS.** I
reconstructed Steps 1-4 independently (section 1 below); every step is
correct, including the rational-weight grading, the identification of the
weight-`w_J` component of `J` with `J(At^low,Bt^low)`, the Euler/UFD step
(which is exactly where `gcd(d,N) = 1` enters), and the `[V^0]` argument.
Degenerate cases `d = 1`, `N = 1`, multiple roots of `h`, `h` constant are
covered by the written proof without modification; the hostile variants
(Laurent `a_0`, `J notin C[u]`, `gcd = 2`) break exactly the steps the
packet names, and my own bounded search found no counterexample.

**Theorem 3 (u integral, any leading coefficient): PASS (at the reviewed
scope of its dependency).** The composition with CUBIC-cascade Theorem 2
is exact: `(At,Bt)` is a constant-leading coprime pair with
`J = rho/h in C[u]\{0}`, the depression `sigma` is a `u`-fixing
Jacobian-one automorphism, and `C[A,B] = iota(C[At,Bt])` under the
injective `C[u]`-algebra map `iota: V -> hZ`. CUBIC-cascade Theorem 2 has
a fresh-Luna PASS at exactly the used scope (monic, depressed, coprime,
`d >= 1`).

**Corollary 4.1 (RL, all leading coefficients): PASS-WITH-SCOPE.** The
algebraic statement (no `P,Q in C[x,y]` with polynomial W16 pullbacks,
`J in C[u]\{0}`, coprime `c`-degrees) follows from Theorem 3 plus the
reviewed RL mechanism, which consumes only "`u` integral over
`C[A,B] subset theta(C[x,y])`". The words "no Keller pair has such a
one-prime chart" are conditional on the chart entrance (E0)-(E4) of
`06-coverage-refresh` section 7, which this packet neither claims nor
uses; that conditionality must travel with the corollary.

**Corollary 4.2 (descent to `(3,N)`, `(N,3)`): PASS.** Each shear
`B -> B - lambda A^m` is legal from the top equation alone
(`b_N = lambda a_d^m`), preserves `J`, `C[A,B]` and polynomiality, lowers
`N`, and the leading-coefficient form is recomputed afresh for the new
pair, so nothing about `h` needs to survive the shear. The same argument
gives every `(p,N)`, `(N,p)` with `p` prime (the candidate claims only
`p = 3`; `p = 2` is anyway CI).

**Proposition 1 (chart form of `lc_c`): PASS.** Elementary and verified
on a fresh `(q,n,beta)` with a nonmonomial `P_a` (R7). Informational only;
Corollary 4.3 is a description of an empty class.

**Lemma R (resultant criterion): PASS.** Standard; the factor
identification `V(R) = {h=0} cup V(m)` and the monicity criterion are
correct. It is used only as an oracle in the checks.

**Computation: PASS (replayed and extended).** `check_reduction.py`
replayed: 20/20 PASS, exit 0, 4.0 s. My independent script: 38/38 PASS
(own nullspace oracle, `d = 2` first-nonvacuous cases, own mutations).
Random sweep: 71 nondivisible `A` across six bidegrees and four `h`, no
mate with `J != 0`. The cascade runs were not replayed (falsification
instrument, not load-bearing).

**Novelty: NOVELTY-UNRESOLVED.** The packet makes no novelty claim and
did no literature comparison; I did none either. The reduction
"`J in C[u]` and coprime degrees force `A, B in C[hZ,u]`" is the kind of
statement that may exist in the Abhyankar-Moh / one-place-at-infinity
literature or in work on Jacobian pairs over a discrete valuation ring.
Nothing in the verdicts above depends on novelty.

**First bad bridge: none found.** Textual nits only (section 5).

## 1. Reconstruction of Theorem 2

Notation as in the candidate: `A = sum a_i Z^i`, `B = sum b_k Z^k`,
`J = rho in C[u]\{0}`, `gcd(d,N) = 1`, `a_d = alpha h^d`, `b_N = beta h^N`.

### 1.1 Step 0 (shape of the leading coefficients)

`A_Z B_u` has top term `d a_d Z^(d-1) * b_N' Z^N`, `A_u B_Z` has
`a_d' Z^d * N b_N Z^(N-1)`; the `Z^(d+N-1)` coefficient of `J` is
`d a_d b_N' - N a_d' b_N` (R0 confirms this for `(2,3)`, `(3,4)`, `(1,2)`
with symbolic coefficient functions). Since `d + N - 1 >= 1` and `J` is
`Z`-free, it vanishes, which is `(b_N^d / a_d^N)' = 0` after multiplying
by `b_N^(d-1) a_d^(N-1) / a_d^(2N)`. So `b_N^d = lambda a_d^N`. At each
irreducible `p`, `d ord_p b_N = N ord_p a_d`, and `gcd(d,N) = 1` forces
`ord_p a_d = d m_p`, `ord_p b_N = N m_p`; `h := prod p^(m_p)`. This is what
the candidate does (Step 0 and packet 03 section 3). Derived, not assumed.

### 1.2 Step 1 (transport)

`iota: C[V,u] -> C[Z,u]`, `V -> hZ`, is an injective `C[u]`-algebra map
(`h != 0`), extended to `K[V] -> K[Z]`, `K = C(u)`. With
`alpha_i = a_i/h^i`, `beta_k = b_k/h^k in K` one has `A = iota(At)`,
`B = iota(Bt)`, and the chain rule gives
`J_(Z,u)(A,B) = h * iota(J_(V,u)(At,Bt))` (R1, symbolic coefficients,
`(3,4)`): the cross terms `h' Z At_V * h Bt_V` cancel. Injectivity of
`iota` on `K[V]` turns `h * iota(J(At,Bt)) = rho` into
`J_(V,u)(At,Bt) = rho/h` as an element of `K subset K[V]` (V-free). Correct.

### 1.3 Step 2 (weights, lowest faces, and the weight-`w_J` component)

Fix a root `u_0` of `h`, `t = u - u_0`, `v` the `t`-adic valuation on
`K subset C((t))`. All `alpha_i, beta_k` lie in `C((t))` (integer
valuations); `alpha_0 = a_0`, `beta_0 = b_0` are polynomials, so
`v(alpha_0), v(beta_0) >= 0`; `v(alpha_d) = v(beta_N) = 0`. Assume a pole.
`mu_A = max_(i<d) (-v(alpha_i))/(d-i)`, `mu_B` likewise, `mu = max > 0`.
Monomials `c t^a V^i` get weight `a - i mu in Q` (this is a genuine
`Q`-grading of `C[t^(+-1)][V]`, and a filtration on `C((t))[V]` whose
weight components are finite sums; fractional exponents are needed only
in Step 3). Then `v(alpha_i) - i mu >= -d mu` for all `i`, with equality
at `i = d` and exactly on `crit_A`; `0 notin crit_A` because
`v(alpha_0) >= 0 > -d mu` (uses `d >= 1`, `mu > 0`, `a_0` polynomial).
So `At^low` is weighted homogeneous of weight `-d mu`, contains
`alpha V^d`, and has zero `V^0`-coefficient; same for `Bt^low`. At least
one of `crit_A`, `crit_B` is nonempty because `mu` is attained.

Weight bookkeeping for the Jacobian: `d/dV` raises the weight of every
monomial by `mu` (and kills `V^0`), `d/dt` lowers it by `1` (and kills
`t^0`). Hence `At_V` has all weights `>= -d mu + mu` with weight-exact
component `(At^low)_V != 0`; `Bt_t` has all weights `>= -N mu - 1` with
weight-exact component `(Bt^low)_t` (possibly `0`); symmetrically for
`At_t`, `Bt_V`. The weight-`w_J` component of a product of two filtered
elements is the product of their lowest components, so the weight-`w_J`
component of `J(At,Bt)` is exactly `J(At^low, Bt^low)`. Correct.

### 1.4 Step 3 (nonvanishing of the face Jacobian; this is where gcd = 1 enters)

Suppose `J(At^low,Bt^low) = 0`. `E = t d/dt - mu V d/dV` acts on a monomial
of weight `w` by multiplication with `w`, so `E At^low = -d mu At^low`,
`E Bt^low = -N mu Bt^low`. `At^low_V != 0` (contains `d alpha V^(d-1)`).
With `lambda = Bt^low_V / At^low_V`, `J = 0` gives
`Bt^low_t = lambda At^low_t`, hence `E Bt^low = lambda E At^low`, i.e.
`lambda = N Bt^low / (d At^low)`. Both partial logarithmic derivatives of
`Phi = (Bt^low)^d / (At^low)^N` vanish; `Phi_V = 0` puts `Phi` in the
coefficient field (char 0), `Phi_t = 0` makes it a constant `c != 0`. In
the UFD `C[s^(+-1)][V]`, `s = t^(1/r)`, every irreducible factor of
`At^low` has multiplicity divisible by `d`, so `At^low = (unit) H^d`; the
leading coefficient `alpha` forces the unit and `lc(H)` to be
constants, so after normalisation `At^low = alpha (V + gamma)^d`,
`gamma in C[s^(+-1)]`. Weighted homogeneity of the `V^(d-1)` term forces
`gamma = gamma_0 t^(-mu)`; the `V^0`-coefficient `alpha gamma_0^d t^(-d mu)`
must vanish (Step 2), so `gamma_0 = 0`, `At^low = alpha V^d`,
`crit_A = EMPTY`. Then `(Bt^low)^d = c alpha^N V^(dN)` gives
`Bt^low = beta V^N`, `crit_B = EMPTY`: contradiction. Correct.

I checked the face statement exactly for `(2,3)`, `(3,4)`, `(1,4)`,
`(2,5)` (R2: with `f_0 = g_0 = 0`, the only `J = 0` faces are the pure
powers) and confirmed the gcd = 2 failure mode on `(2,4)` (R2 control:
`(V^2 + a s V, (V^2 + a s V)^2)`, a one-parameter family of `J = 0` faces
with zero `V^0`-coefficients). Note that Step 3 does not need the shift
`V -> V - gamma` to be polynomial or chart-legal; it only reads off one
coefficient of an exact power. That is the difference from the failed
"redo Lemma A" route of section 6 of the candidate.

### 1.5 Step 4 (the `[V^0]` contradiction)

By 1.3, `J(At^low,Bt^low)` is the weight-`w_J` component of
`rho/h in C((t))`, i.e. a `V`-free monomial `c t^(w_J)` (or `0` when
`w_J notin Z` or the coefficient is absent). So it equals its own
`V^0`-coefficient. All four factors in
`At^low_V Bt^low_t - At^low_t Bt^low_V` are polynomials in `V`, so
`[V^0]` is multiplicative on each product, and
`[V^0] Bt^low_t = d/dt [V^0] Bt^low = 0`, `[V^0] At^low_t = 0`. Hence
`J(At^low,Bt^low) = 0`, contradicting 1.4. Therefore no `alpha_i, beta_k`
has a pole at any root of `h`; being rational functions with poles only
at roots of `h`, they are polynomials: `h^i | a_i`, `h^k | b_k`. Then
`At, Bt in C[V,u]` and `rho/h = J(At,Bt) in C[V,u] cap K = C[u]`. Correct.

### 1.6 Degenerate cases

- `d = 1`: `crit_A subset {1,...,d-1} = EMPTY` automatically and
  `mu = mu_B`; Step 3 gives `At^low = alpha V`, `Bt^low^1 = c (alpha V)^N`,
  `crit_B = EMPTY`. The written proof covers it. `N = 1` symmetric. (My
  R3 with `N = 1` and R2 `(1,4)` exercise these.)
- Multiple roots of `h`: the argument is local at each root and does not
  see multiplicity; `h = u^2` and `h = u(u-1)` are in R3, C4, C9, sweep.
- `h` constant: no root, vacuous; Theorem 3 is then CUBIC-cascade
  Theorem 2 verbatim (no double counting).
- Laurent coefficients (C5, my R6b: `A = (uZ + 1/u)^2 + u`, `B = uZ + 1/u`,
  `J = -u`, `a_1 = 2`): breaks exactly `0 notin crit` (Step 2). Hypothesis
  "`a_0, b_0 in C[u]`" is load-bearing and is part of `A, B in C[Z,u]`.
- `J notin C[u]` (C6, my R6a): breaks Step 4 only; the reduction fails.
- `gcd >= 2` (C7, my R2 control, R6c): breaks Step 3 only; the RESIDUAL
  description `At^low = alpha H^(d/g)` is accurate.

## 2. Theorem 3: the composition with CUBIC-cascade Theorem 2

Consumed statement (`CUBIC-cascade/02-result.md` section 2.6, blob
`216738e5…`; fresh-Luna `final-review.md` "PASS at scoped status", after the
`d = 1` repair): `A = Z^d + sum_(i<d) a_i Z^i` with `a_(d-1) = 0`,
`B in C[Z,u]` of `Z`-degree `N`, `gcd(d,N) = 1`, `J(A,B) in C[u]\{0}`
implies `u` integral over `C[A,B]`. The candidate's `(At/alpha) o sigma`,
`Bt o sigma` satisfy exactly this: leading coefficient `1`, depressed
(`sigma: V -> V - at_(d-1)/d` is polynomial because `at_(d-1) in C[u]`
after Theorem 2 and the leading coefficient is now `1`), `Bt o sigma` of
`V`-degree `N`, Jacobian `rho/(alpha beta h)` (a `u`-only function is fixed
by `sigma`, and `Jac(sigma) = 1`), nonzero polynomial by Theorem 2's
`h | rho`. `sigma^*` is a ring automorphism of `C[V,u]` with
`sigma^*(u) = u`, so a monic equation of `u` over
`C[At o sigma, Bt o sigma] = sigma^*(C[At,Bt])` pulls back to one over
`C[At,Bt]`. Finally `iota` (1.2) is an injective ring map with
`iota(u) = u` and `iota(C[At,Bt]) = C[A,B]`, so the monic equation
transports to `C[A,B] subset C[Z,u]`. "Same elements" in the candidate is
literally true after identifying `C[V,u]` with `C[hZ,u] subset C[Z,u]`
via `iota`. The dependency's exact scope is used and not exceeded. PASS.

## 3. Corollaries 4.1 and 4.2

**4.1.** Inputs: `A = P o theta`, `B = Q o theta in C[c,u]`,
`J_(c,u)(A,B) = rho in C[u]\{0}` (for a Keller source
`rho = q kappa u^(n-q-1)` by (0.1) of the CI note), `c`-degrees
`(deg_y P, deg_y Q)` coprime and `>= 1` (Prop. 1 gives `deg_c A = deg_y P`
since `lc_c A = u^(na) P_a(u^(-q)) != 0`). Theorem 3 with `Z = c` gives
`u` integral over `C[A,B]`. The reviewed RL proof (CI note section 3;
`review-ci-20260921/review.md` "RL and the q>1 subfield issue") uses only
that `C[A,B] subset B' = theta(C[x,y])`, `B'` normal, `u^q = theta(1/x) in
Frac(B')`, and `u` (hence `u^q`) integral over `B'`; then
`1/x in C[x,y]`, contradiction. The candidate's use is the same
consumption as CUBIC-cascade's reviewed corollary. PASS-WITH-SCOPE: the
statement is a theorem about polynomial W16 pullbacks with `J in C[u]\{0}`;
turning it into "no Keller pair has such a one-prime chart" requires the
entrance (E0)-(E4) of `06-coverage-refresh` section 7 (BGV import, `Y_j`
smooth along `M_j`, residue degree one, `A^1`-fibration adapter), which is
author-level there and is not touched by this packet.

**4.2.** If `N = m d`, the top equation `d a_d b_N' - N a_d' b_N = 0`
gives `(b_N/a_d^m)' = 0`, so `b_N = lambda a_d^m` and `B' = B - lambda A^m`
has `Z`-degree `< N`, `J(A,B') = J(A,B)`, `C[A,B'] = C[A,B]`, `B'`
polynomial (R7 exhibits this on a `(2,4) -> (2,3)` example, where the
new pair also satisfies Theorem 2's divisibility, as it must). No property
of `h` is carried across the shear: Theorem 3 is applied to the terminal
pair with its own Step 0. Termination: `N` strictly decreases. Terminal
cases: `N' >= 1` with `gcd(d,N') = 1` (Theorem 3), or `N' = 0` (then
`J = A_Z B'_u` is `Z`-free with `deg_Z A_Z = d - 1`, so `d = 1`, and
`B' in C[u]` nonconstant makes `u` integral directly). The candidate's
"for `d >= 2` this cannot happen" is correct in general, not only for
constant-leading pairs; its citation to CUBIC-cascade section 3 is
therefore slightly narrower than the fact, harmless. The descent covers
every `(d,N)` whose chain of divisibility shears ends coprime; for
`d = p` prime this is every `N` (`gcd in {1, p}`), so all `(p,N)`,
`(N,p)`; the candidate's `(3,N)`, `(N,3)` claim is a subcase. PASS.

## 4. Computation

- Replay: `timeout 600 python3 check_reduction.py`, exit 0, 20/20 PASS,
  wall 4.0 s, output identical in substance to `receipt.txt` section 1
  (receipt: `review-fable-reduction-20260922-receipt.txt`).
- Own script `review_check_fable_reduction_20260922.py` (blob
  `8a572b02…`), 38/38 PASS, exit 0, wall 4.0 s: R0 top coefficient
  (symbolic functions, three bidegrees); R1 chain rule with symbolic
  coefficient functions; R2 exact face solve for `(2,3)`, `(3,4)`, `(1,4)`,
  `(2,5)` plus the gcd = 2 `(2,4)` control; R3 `d = 2` predictions
  (`A = h^2 Z^2 + a_1 Z + a_0` with `h !| a_1`, `h in {u, u+1, u(u-1)}`,
  `N in {1,3,5}`, `deg_u b_k <= 8/8/6`: every `Z`-free `J` is `0`), oracle
  sanity on `(uZ)^2 + u`, Lemma R agreement; R4 `d = 3` predictions with
  `h in {u, u+1}` and non-divisible `a_2` or `a_1`, `N in {4,5}`, plus a
  reduced `(3,4)` pair with `h = u^2 + 1` (mate found, `h | rho`); R5 the
  even `(2,4)` case; R6 my own mutations (a) `J notin C[u]`, (b) Laurent
  `a_0` with `J = -u`, (c) gcd = 2 faces; R7 Prop. 1 fresh instance and the
  4.2 shear. One initial FAIL in my own R3 control was my error (I had
  guessed that `(u^2 Z^2 + Z + u, uZ)` has nonconstant `lc_u Res`; in fact
  `A = B^2 + B/u + u` gives `u^2 - (A - B^2) u + B = 0`, so `u` IS integral
  although `J notin C[u]`); corrected to the true statement. Nothing in
  the candidate claims that `J notin C[u]` prevents integrality.
- Random sweep (scratch `sweep.py`, seed 20260922): 71 random
  non-divisible `A` over `(2,3),(3,4),(2,5),(3,5),(4,5),(2,7)` and
  `h in {u,u+1,u^2,u(u-1)}`, bounded mates: 0 mates with `J != 0`.
- Not replayed: the `cascade_nonconstant.py` runs (falsification
  instrument; the packet itself says it "never certifies absence").
  Bounded linear algebra is likewise not a proof; the verdict on
  Theorem 2 rests on section 1, the computations only failed to refute it.

## 5. Textual nits (no repair required)

1. Step 2 says "Grade `C((t^(1/r)))[V]`"; the coefficients live in
   `C((t))` and fractional exponents are needed only for `gamma` in Step 3.
   Saying "`Q`-graded by `a - i mu`" would remove the detour.
2. Step 3 "`H` monic of `V`-degree one": add "the unit and `lc(H)` are
   constants because `lc_V At^low = alpha in C^*`" (used implicitly).
3. Theorem 3 mentions "for `min(d,N) <= 2` also CI": CI needs (AD) for
   `d >= 2`; the remark is not load-bearing and should not be read as an
   alternative proof for `d = 2`.
4. Corollary 4.2: the `N' = 0` remark holds for all pairs, see section 3.
5. The candidate's Summary (1) says "`J(A,B) in C[u]\{0}`" but the shape
   (1.1) also needs `d, N >= 1`, stated in Theorem 2; fine.

## 6. Exact scope boundary, non-claims, reopening condition

**Closed at author level by this packet, with reviewed dependencies:**
for the algebraic chart contract `A, B in C[Z,u]`, `J in C[u]\{0}`,
`d, N >= 1`: every coprime `(d,N)` with ANY leading coefficient `h`
(Theorem 3), and every `(d,N)` whose divisibility descent ends coprime,
in particular all `(p,N)`, `(N,p)` with `p` prime, including `(3,N)`,
`(N,3)` (Corollary 4.2). Composed with reviewed RL: no `P,Q in C[x,y]`
with polynomial W16 pullbacks of these bidegrees and `J in C[u]\{0}`.
This removes residual (ii) "nonconstant leading coefficient" of
`06-coverage-refresh` section 7 for those bidegrees and the "nonconstant
`h`" entry of packet 03 section 3 / PLAN P1-AT at the same bidegrees.

**Not closed (unchanged):** `gcd(d,N) = g >= 2` with `d !| N`, `N !| d`
(smallest `(4,6)`), constant or nonconstant `h` (residual (i); face shape
`alpha H^(d/g)`, `beta' H^(N/g)` correctly recorded); several missing
primes / reducible divisors; singular normalizers; the chart entrance
(E0)-(E4) (residual (iii)); source-to-chart coverage. Theorem 3 is an
integrality statement, not a Keller exclusion; RL supplies the exclusion
only under retained source polynomiality. No novelty is established.

**Status recommendation:** Theorems 2, 3 and Corollary 4.2 PASS at the
stated algebraic scope; Corollary 4.1 PASS-WITH-SCOPE (entrance
conditional). Promotion to a graph node should carry the exact
hypotheses "`A, B in C[Z,u]`, `d, N >= 1`, `gcd(d,N) = 1` (or descent
ending coprime), `J in C[u]\{0}`" and the dependency on CUBIC-cascade
Theorem 2 at its reviewed scope and on RL's reviewed mechanism.

**Reopening condition:** an explicit polynomial pair `A, B in C[Z,u]`
with coprime `Z`-degrees, `J in C[u]\{0}`, and some `h^i !| a_i` (this
would contradict Theorem 2; the check `review_check_fable_reduction_20260922.py`
R3/R4 style oracle decides any concrete candidate exactly); or a
retraction of CUBIC-cascade Theorem 2 / RL at the scopes cited above; or
a change of the chart contract that makes `J` non-polynomial in `u` or
the pullbacks non-polynomial.
