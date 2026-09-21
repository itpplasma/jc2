# Independent hostile review: chart normal form (R1 Part A) and ONE-PRIME Lemma 1 / Corollary 2

21 September 2026. Fresh reviewer (Fable/Claude Opus 5), no prior context on
either packet. Read first: `docs/agent/research-workflow.md` Section 6,
`docs/target.md`. Scope is exactly the two candidates named below; Part B of
R1 (the `q=1` intersection system) and ONE-PRIME Sections 2--4 are NOT
reviewed here. No candidate file was edited. No git command other than
read-only `rev-parse`, `hash-object`, `status --short` was run.

## Frozen inputs

HEAD at review time: `37e70a97c72720780363a3719c66e5f0ed0cac3f` (main,
shared checkout; both candidate directories are untracked at this HEAD, so the
blob hashes below are the authoritative fingerprints).

`git hash-object` (first 12 hex) of every relied-on file:

| blob | file |
| --- | --- |
| `573706a21bfc` | `R1-embedding-E-in-Y/02-result.md` (candidate 1, Part A = A.1--A.7, Part C controls) |
| `fd03beb4a57a` | `R1-embedding-E-in-Y/01-target-and-bridge.md` |
| `c6934e17365d` | `R1-embedding-E-in-Y/check_normal_form.py` |
| `32a17cd5f264` | `R1-embedding-E-in-Y/check_mu.py` |
| `66a8dbc04d04` | `R1-embedding-E-in-Y/receipt.txt` |
| `12fc55972688` | `ONE-PRIME-monomial-jacobian/02-result.md` (candidate 2, Lemma 1, Cor. 1--2) |
| `4a97c718bbba` | `ONE-PRIME-monomial-jacobian/01-target-and-bridge.md` |
| `08cbc69db8d9` | `ONE-PRIME-monomial-jacobian/chart_ring.py` |
| `c6c2e5b8ad1f` | `ONE-PRIME-monomial-jacobian/controls.py` |
| `f82fde3d893b` | `ONE-PRIME-monomial-jacobian/receipt.txt` |
| `acc3674bdce7` | `research/literature/bgv-2026-endomorphisms-dossier.md` |
| `76fbdc11a20d` | `literature/borisov-gabber-vasiu-2026-endomorphisms.pdf` (pp. 51--57 read via helpy_pdf) |
| `9137717cd8ff` | `research/frontier-prompts-20260921/R1-TUBE/review-global-line-51b82ecf/review.md` |
| `be44ed7b1118` | `research/frontier-global-20260920/C/immersed-source-extension-20260921.md` (Section 4) |
| `24c463620b20` | `research/frontier-global-20260920/C/299-luna-review-immersed-source-extension.md` |
| `3b6143c938fc` | `research/route-A-20260921/SF-958d25f2-astra/03-cyclic-chart-source-guard.md` |
| `de4fa08a07b7` | `docs/target.md` |
| `341fecb4e85c` | `docs/agent/research-workflow.md` |

Reviewer artifacts (this directory): `review_checks_chart_normal_form.py`
(independent checks and mutations) and
`review-chart-normal-form-receipt.txt` (replay of the candidates' scripts and
of the reviewer script, verbatim outputs). Scratch:
`/mnt/storage/claude-scratch/jc2/review-chart-nf/`.

## VERDICT

**Candidate 1 (R1 Part A, A.1--A.5): PASS-WITH-SCOPE.** Every statement
A.1--A.5 is correct with its hypotheses (smooth affine `Y = A^2 u M`,
`M` a missing prime of residue degree one and index `e` of an actual Keller
map), after two wording repairs: the base-change cover is etale only over
`x != 0` (Astra's guard; nothing load-bearing uses global etaleness), and the
gluing polynomial `beta` must be allowed arbitrary degree modulo
`w^n C[w^q]` (terms `w^k`, `k >= n`, `q` not dividing `k-n` are NOT removable
by the allowed coordinate changes when `q >= 2`; exact witness below). The
peripheral remark "nonproper set of `Pi` is `C u F({x=0})`" is wrong for
`q = 1` (it is `F({x=0})` only); no consumer uses it.

**Candidate 2 (ONE-PRIME Lemma 1, Corollary 2): Lemma 1 PASS; Corollary 2
PASS-WITH-SCOPE.** Lemma 1 (a)--(d) is a correct bare-substitution argument
for arbitrary `(q, n, beta)`; independently reconstructed and mutation-tested.
Corollary 2's forward direction is valid only for the target read with
unrestricted `beta` degree (the 01-target statement fixes `d <= n-1`, which
loses `q >= 2` members) and only for missing primes with `e_j >= 2`, which
BP21-01 supplies at its exact scope (complete irreducible divisor) but not for
every missing prime of every Keller non-automorphism; the converse direction
holds exactly as stated (non-contracted case).

No Keller member is excluded by either packet; nothing here is a JC2
statement. The chart theorem "no `(Pi, beta)`" remains OPEN and is, by
Lemma 1, literally JC2 on the smooth-one-prime-extension class.

## 1. Statement-level audit of R1 Part A (question 1 of the protocol)

Notation: `Y` connected affine normal surface, `X = A^2 = Y \ M`, `M`
irreducible; `F = (P,Q)` the Keller map, `pi: Y -> T` its finite
normalization restricted to `Y` (when `Y = X u M_j` is only one of several
`X u M_j`, `pi` means the restriction of the normalization map).

**A.1 (fibration coordinate).** Verified against the primary source. Lemma
11.1 (p. 51): each coordinate projection extends to `Y -> P^1`, constant on
every boundary component. The proof of Theorem 11.2(1) (p. 53) shows
`beta_1 beta_2 = 0`, i.e. at least one of the two coordinates of any
coordinate system has a pole along `M`, and the fibration `Sigma` of 11.2(1)
IS the extension of such a coordinate `x`. So: choose `x` with
`v_M(x) = -q < 0`; then `x^{-1}(infinity) = qM` as a divisor (`x` is finite on
`A^2`), `x^{-1}(A^1) = A^2` with `x` the first coordinate. Correct with no
hidden hypothesis. The residue-degree hypothesis is not used in A.1.

**A.2 (chart and gluing data).** The load-bearing chain is: (i) `Y~` :=
normalization of `Y x_{P^1} P^1_w`, `w^q = x`, is finite over `Y`, hence
affine, smooth (it is `A^2_{w,y}` union the charts), and etale over `Y` along
`M` when `Y` is smooth (`div(x^{-1}) = qM` Cartier, so locally
`x^{-1} = t^q v` with `v` a unit and `Y~` is `Spec O_Y[s]/(s^q - v)`, etale in
characteristic zero); hence the fibre over `w = infinity` is `q` pairwise
disjoint copies of `A^1` (a degree-`q` finite etale cover of `M = A^1` is
trivial), permuted simply transitively by `mu_q`. (ii) `Y~_0 := Y~ \ (M~_1 u
... u M~_{q-1})` is the complement of a Cartier divisor in an affine scheme,
hence affine; `Y~_0 -> P^1_w` has every closed fibre `A^1` and reduced (over
`A^1_w` trivially; over `infinity`, `div(w^{-1}) = sum M~_i`), so
Kambayashi--Miyanishi Thm. 1 makes it an `A^1`-bundle, Zariski locally
trivial; every `O(U)`-automorphism of `O(U)[t]` over a domain is affine, so
transition functions are affine, and over the affine curve `A^1_u` the torsor
is trivial (`H^1(A^1, L) = 0`). This is exactly BGV's own argument for
Theorem 11.2(3.a) (p. 53, "`X_i := X_C^n \ W_i` is affine by Nagata's
theorem ... `Sigma_2|X_i` is an `A^1`-line bundle over `C`"). (iii) The
transition over `C^*_w` is `c = lambda w^m y + b(w)`; scaling and the sign
give `y = u^n (c - beta(1/u))`. Correct.

Two repairs. (R-a) The words "connected etale `mu_q`-cover (free action,
since `Y` is smooth)" are false globally: `w^q = x` is branched along the
retained line `x = 0` (Astra's guard, `03-cyclic-chart-source-guard.md`,
Section 2). Only (i) above is used; ONE-PRIME already records this. (R-b)
The allowed changes are `y -> a y + p(x)` with `p in C[x] = C[w^q]` and
`c -> a' c + gamma(u)`, so `beta` is determined in
`w C[w] / w^n C[w^q]` (up to `C^*`-scaling and the `mu_q`-action
`b_k -> zeta^{i(n-k)} b_k`). For `q = 1` this is `span(w, ..., w^{n-1})`
(the torsor class in `H^1(P^1, O(-n))`) and `d <= n-1` is without loss of
generality. For `q >= 2` a term `b_k w^k` with `k >= n` and
`q` not dividing `k - n` is torsor-trivial but NOT removable. Witness:
`(q, n, beta) = (2, 3, w + w^4)`. There `v(x) = -2`, `v(y) = -1` (reviewer
check M6), the two central lines are distinct (M1: `gcd(2, {2, -1}) = 1`),
`Y~_0` is the nontrivial torsor `Y(1,3,w)` (affine), and the glued `Y~` is
affine (reviewer computation: the boundary of the completion of `Y~` is a
chain `E_1..E_7` of `(-2)`-curves with a `(-1)`-curve `S~` attached at
`E_4`; the divisor `E_1 + 3E_2 + 6E_3 + 10E_4 + 6E_5 + 3E_6 + E_7 + 9 S~` has
intersection number `1` with every boundary component, so it is ample by
Nakai--Moishezon since `Y~` contains no complete curve; scratch
`intmat.py`, `ample.py`). Hence `Y(2,3,w+w^4)` is a smooth affine sphere-like
surface whose gluing datum relative to the coordinate `x` has `d = 4 > n-1`.
(In this witness `y` has a simple pole, so the OTHER coordinate gives a `q'=1`
normal form; no general coordinate-choice lemma achieving `d <= n-1` is
proved anywhere, so R1 A.2 must be read, as its text actually allows, with
`beta` of arbitrary degree.) R1 A.2's residual sentence "some `b_k != 0` with
`1 <= k <= n-1`" (affineness of `Y~_0` forces a nontrivial torsor) is
correct: a trivial torsor is the total space of `O(-n)` and contains the
zero section `P^1`.

Separatedness / smoothness criterion `gcd(q, {k-n : b_k != 0}) = 1`:
reconstructed. Chart `i` is the `zeta^i`-translate; its central-line
valuation is `v_{beta^{(i)}}` with `beta^{(i)}_k = zeta^{i(n-k)} b_k`, and
`b -> v_b` is injective on `w C[w]` (`v_b(y + sum_k b_k w^{k-n}) = n`, while
`v_{b'}` of the same element is `< n` for `b' != b`). The lines `0` and `i`
are distinct iff `delta_i := sum_k b_k (1 - zeta^{i(n-k)}) w^k != 0`, and
`delta_i != 0` for all `i in 1..q-1` iff `gcd(q, {n-k}) = 1` (if `g > 1`,
`i = q/g` kills every term; conversely `q/gcd(q,i) | g`). Also the pair of
charts is separated iff `delta_i != 0` (then `C[1/w, delta_i(w)]` contains
`w`). By BGV's proof of 11.2(5)--(7) (p. 54) the number `s` of lines over
`infinity` is `q/|G_i|`, and `Y` is singular iff `|G_i| > 1`; so the gcd
condition is exactly "`Y` smooth along `M`". Reviewer check M1 confirms the
criterion on eight `(q, n, beta)` including two violating cases.

(A.2.1) `O(Y) = C[x,y] cap {ord_u(g o theta) >= 0}`: correct by normality
(regular in codimension one implies regular) and because `ord_u` on
`C[c][u, u^{-1}]` is the valuation of `M~_0`, which equals `v_M` on
`C(x,y)` since `Y~ -> Y` is etale along `M`.

**A.3 (`n = q + e`).** `dx ^ dy = -q u^{n-q-1} du ^ dc` is an identity of
Laurent polynomials (reviewer check M5 on four `(q,n,beta)` including the
`d > n-1` witness; the order is independent of `beta`). Since `dx ^ dy` is
nowhere zero on `A^2`, `div_Y(dx ^ dy) = (n-q-1) M`. Keller gives
`dP ^ dQ = kappa dx ^ dy`, and `div_Y(dP ^ dQ) = (e-1) M` is the tame
codimension-one different (C/immersed-source-extension Section 4, identity
(K), reviewed PASS in C/299; the different exponent `e-1` holds for any
residue degree in characteristic zero, so residue degree one is not needed
here). Hence `n = q + e`. Correct. The "index" must be the ramification
index of `O_{T,C} -> O_{Y,M}`; this is how the one-bad reduction defines it.

**A.4 (polynomial chart map).** `Pi := F o theta in C[c,u]^2` needs only
`P, Q in O(Y)` (they are `pi^* U, pi^* V`, regular on the normalization)
and (A.2.1): an element of `C[c][u,u^{-1}]` with nonnegative `u`-order lies
in `C[c,u]`. The question "why regular on all of `A^2_{c,u}` including
`u = 0`" therefore has a one-line answer; no extension argument across the
chart is needed. `Jac_(u,c)(Pi) = kappa (-q u^{e-1})` is the chain rule.
`Pi(c,0) = (P,Q)|_M` is a birational parametrization of `C` exactly because
the residue degree is one (this is the only place in A.1--A.4 where residue
degree one enters). (A.4.1) is the exact `y^i`-coefficient condition
`sum_{j >= i} sum_m pi_{jm} C(j,i) w^{ni-m} beta(w)^{j-i} in C[w^q]`; I
re-derived it (`Pi(y w^n + beta(w), 1/w)` expanded in `y`) and checked it on
`F_2` with round trip (reviewer check M2). The consequences `q deg P_a <= a n`
and `deg_c p~ = a iff` equality are immediate from the top coefficient.

Error (peripheral): "nonproper set of `Pi` is `C u F({x=0})`" holds for
`q >= 2` (over a generic point of `C` the chart sees `eq + e < 2eq` sheets)
but for `q = 1` the chart is `Y \ {x = 0}` and `Pi` is proper over generic
points of `C` (`2e = 2e`); the nonproper set is then `F({x=0})` only. No
consumer uses this sentence.

**A.5 (resultant identity).** Reconstructed: `div_Y(x'-lambda) = L'_lambda -
q' M` (the coordinate line is closed in `Y` and misses `M`);
`N(x'-lambda) = chi_{x'}(lambda)` has `div_T = pi_* L'_lambda - q' f C` with
`f = 1`; each coefficient of `chi` has pole order `<= q'` along `C` (over a
generic point of `C` the `e` conjugates on the ramified sheet have Puiseux
order `-q'/e` in the local parameter of `C`, so `e_k` of them has pole order
`<= floor(k q'/e) <= q'`) with equality for generic `lambda`; so `G := c^{q'}
chi in C[U,V][lambda]` has leading coefficient `c^{q'}` and is primitive (a
common factor `h(U,V)` would put `{h=0}` inside `F({x'=lambda})` for every
`lambda`, impossible for a quasi-finite `F`). `Res_{y'}(P-U,Q-V)` has,
for generic `(U,V)`, exactly the `mu` roots `x'_i(U,V)` plus roots
independent of `(U,V)` (common zeros of the `y'`-leading coefficients), and
its content over `C[U,V]` is constant by the same argument; Gauss's lemma
then forces `Res = rho(x') * const * c^{q'} chi_{x'}(x')`. Correct, with
`c^{q' f}` in general. Reviewer check M4: for `F_2`, `F_3` the content is
`rho = x^9`, `x^20`, the primitive part has `x`-degree exactly `mu = 9, 20`
and leading coefficient `c^1` with `q' = 1`.

**A.6, A.7** were read for consistency only (not in scope): A.6 uses the
`q=1` torsor model and `K_Y = (e-1)M`, consistent with A.2--A.3; A.7's
leading-form argument is standard.

## 2. ONE-PRIME Lemma 1 and Corollary 2 (question 1 continued)

**Lemma 1.** Independently reconstructed for arbitrary `q >= 1`, `n`,
`beta in w C[w]` (no gcd, no nontriviality, no sign of `e` needed).
(a) `g -> g o theta` is a ring homomorphism `C[x,y] -> C[c][u,u^{-1}]`,
injective because `theta` is dominant on `u != 0` (a `q`-sheeted cover onto
`x != 0`); `O := {g : g o theta in C[c,u]}` is the preimage of a subring,
hence a subring; `x o theta = u^{-q} notin C[c,u]`. Correct. Note that "`x
notin O`" is a statement about the fixed coordinate `x` with `v(x) = -q`;
the argument needs only ONE element of `C[x,y]` outside `O`, and `x` is one.
(b) `C[P,Q] = C[x,y]` would give `x in C[P,Q] subset O`. Correct; this is the
whole non-automorphism argument and it is airtight. (c) The transport
identity is the chain rule with `Jac_(c,u)(x o theta, y o theta) = q
u^{n-q-1}` (sign convention `(c,u)`; R1 uses `(u,c)` and gets `-q`; both
scripts are internally consistent). Replayed. (d) Constant chart Jacobian
`lambda u^{n-q-1}` gives `Jac F = lambda/q` constant by injectivity; with
(b), `F` is a Keller non-automorphism; `mu > 1` because a birational Keller
map is an automorphism (classical). Correct.

Reviewer mutation M2 (independence of (J) and (R)): the Keller automorphism
`(x + y^2, y)` composed with `theta` has chart Jacobian exactly
`-q u^{n-q-1}` on `Y(1,3,w)`, `Y(2,5,w)`, `Y(3,7,w^2+w)` (condition (J)
holds) while `P = x + y^2` is NOT in `O` (condition (R) fails). So (R) is the
condition that carries all the content, as Lemma 1 says; a search that drops
regularity on one side must find automorphisms, which is what ONE-PRIME's
solver control reports.

**Corollary 1.** Correct as a restatement; the degree bound is Lemma 2's
and is outside this review's scope (not needed for the equivalence).

**Corollary 2, forward direction** ("target theorem implies every `X u M_j`
singular"). The chain is: `X u M_j` affine (Cor. 11.4(2), verified p. 55);
sphere-like; if smooth, R1 A.1--A.3 give the chart with `n_j = q_j + e_j`
(A.3 needs only the tame different, any residue degree) and `P, Q in O(X u
M_j)`; then `Pi_j := F o theta_j` satisfies (J) and (R); the target with
`(q_j, n_j, beta_j)` forbids this. Valid, with TWO scope conditions the
packet does not state:

  (S1) the target must be quantified over `beta` of arbitrary degree modulo
  `w^n C[w^q]`, not `d <= n-1` as in `01-target-and-bridge.md` and Lemma
  2.1 (`1 <= k_0 <= d <= n-1`). For `q = 1` the two agree. For `q >= 2` the
  witness `Y(2,3,w+w^4)` of Section 1 is a smooth affine sphere-like
  surface with a non-removable `w^4`. Since Lemma 1 holds for every `beta`,
  the repair is purely a restatement of the target (and of any search that
  enumerates `beta`); no mathematics changes.

  (S2) the target as stated needs `e >= 2`. BP21-01 (PLAN.md, review
  `BP21-ea118a91/review-e1-gate-04b870fa/`) proves `e >= 2` for the TOTAL
  missing degree of a complete IRREDUCIBLE actual Keller divisor and
  explicitly "does not apply componentwise to a reducible support". For a
  Keller non-automorphism with reducible nonproper divisor, `e_j >= 2` for
  each missing prime `M_j` is not supplied by any reviewed input. Repair:
  either state the target for `e >= 1` (Lemma 1 covers `e = 1`, and the
  packet's own `e = 1` calibration already treats it) or restrict the forward
  conclusion to primes with `e_j >= 2`.

The follow-on sentence "carries exactly one cyclic quotient point ... of
order `n_j > 1` dividing every pole order `-v_{M_j}(x')`" is derivable: for
each coordinate `x'` with a pole along `M_j`, Theorem 11.2(7) applies to the
fibration `x'` and gives a quotient by a subgroup of `Z/q(x')`; the order of
the (unique, 11.2(6)) cyclic quotient point is the order of its local
fundamental group, intrinsic to the point, hence divides every such
`q(x')`. "Lying over a non-immersion point of `M_j -> C_j`" is a
dossier-derived (Criterion 10.7 / Abhyankar) statement not re-verified here;
it is not used by the equivalence.

**Corollary 2, converse direction** (non-contracted case). Given `Pi` with
(J), (R) and `Pi(c,0)` nonconstant: `v := ord_u o theta^*` restricted to
`C(x,y)` is divisorial (residue field `C(c)`), `v(P), v(Q) >= 0`, so `v` has
a centre on `Y_F`; the image of the residue field map is the curve
parametrized by `Pi(c,0)`, so the centre is a curve, i.e. a missing prime
`M_j` with `v = v_{M_j}` (a valuation ring dominating a DVR of the same field
equals it). The extensions of `v_{M_j}` to `C(w,y)` are the `q` conjugates
`v_{beta^{(i)}}`, pairwise distinct under the gcd hypothesis, so `Y~` has
`s = q` lines over infinity and, by BGV's proof of 11.2(7) (p. 54, `Sing(X)
subset {Sigma_1(P_i)}` with `P_i` the point of nontrivial stabilizer, absent
when `G_i` is trivial), `X u M_j` is smooth; contradiction with the
hypothesis. The packet's own phrasing "`Y(q,n,beta) = X u M_j`" also holds
(two normal separated surfaces containing `A^2` with the same single
boundary valuation are isomorphic over `A^2`, by elimination of
indeterminacy: an undefined point would produce an exceptional curve mapping
onto `M_j` with the wrong centre), but it is not needed. The contracted case
`Pi(c,0) = const` is correctly left to Corollary 1. Correct as stated.

## 3. Source applicability (question 2)

**One-bad sector (R1's consumer).** Hypotheses of Part A: `Y = A^2 u M`
affine normal with ONE missing prime (reviewed: review-global-line Section
A, Theorem 11.2(5) / Cor. 11.4(1)); residue degree one (reviewed, same
review Section B); index `e` (reviewed one-bad reduction); `Y` SMOOTH. The
last is not a conclusion of review-global-line: its Section A says
explicitly "It does not say that the ambient `Y` is smooth". Smoothness is
assembled from the reviewed germ `(C^2, z^2 = u)` at the unibranch point
(Section C/D, `v = 1`), Kummer germs over smooth points of `C` (Criterion
10.7(1) / Cor. 11.8(7) mechanism, primary p. 57), and the dossier's DERIVED
Abhyankar sharpening over the ordinary nodes (dossier Section 9, H_B item
(ii)). The nodes step is author/dossier level. So Part A applies to the
one-bad sector at the evidence class "reviewed inputs + DERIVED smoothness",
which is what R1 states. No hypothesis is silently added: the reduced-fibre
step (Kambayashi--Miyanishi) is applied to `Y~_0`, whose fibre over infinity
is reduced by construction, not to `Y` itself (where the fibre is `qM`).

**Several missing primes (Corollary 2's universal use).** `X u M_j` is
affine for each `j` (Cor. 11.4(2)); the chart exists for each `j` with
`X u M_j` smooth (the derivation is local to one prime plus the global
`A^2`); `n_j = q_j + e_j` uses only the different along `M_j` and the
Keller identity, i.e. local data along `M_j` plus `dP ^ dQ = kappa dx ^ dy`.
Confirmed: the monomial chart Jacobian is a consequence of `K_{X u M_j} =
(e_j-1) M_j`, which is C/immersed-source-extension (K) restricted to one
prime; it does not require the other primes to be smooth or even known.
The residue degree of `M_j` is irrelevant to (J) and (R); it only affects
whether `Pi_j(c,0)` is birational onto `C_j`.

**What the actual source does NOT automatically satisfy.** (i) Smoothness
of `X u M_j`: for a general Keller non-automorphism BGV allow one cyclic
quotient point on `M_j`; the chart normal form then fails (fewer than `q`
lines) and Corollary 2's dichotomy is exactly the statement that this case
is the only survivor of the target. (ii) `e_j >= 2` per prime (S2 above).
(iii) The `d <= n-1` form of `beta` (S1 above).

## 4. Computation replay and reviewer mutations (question 3)

Replayed from the candidate directories, Python 3.14 / sympy, outputs in
`review-chart-normal-form-receipt.txt`:

* `check_normal_form.py` (blob `c6934e17365d`): exit 0, 0.66 s; output
  identical to `receipt.txt` lines 5--49 after whitespace normalization
  (`diff` empty). A1 chart identity on five `(q,n,beta)`; A2 classical
  control; A3 controls `F_2`, `F_3`, `F_2'`; A4 leading-coefficient check.
  The lines "`mu = deg_x Res_y = 18/40/30`" are mislabelled (they are
  resultant degrees inflated by the fixed root `x = 0`); the receipt already
  says so and the note's `mu = 9, 20, 15` come from `check_mu.py`.
* `check_mu.py` (blob `32a17cd5f264`): exit 0; `mu = 9, 20, 15`, retained
  `7, 17, 13`, missing `2, 3, 2`, node preimage count `11`. Reviewer
  hand-check for `F_2` over `(c0^2, c0^3)`: the branch `g = c0` gives `y = 0`
  and `x = c0` (one point, two escaped), the branches `g = zeta c0, zeta^2
  c0` give three points each: retained `7`, missing `2 = e`. Agrees.
* `chart_ring.py` self-test (blob `08cbc69db8d9`): `Jac_(c,u)(x o theta,
  y o theta) = q u^{n-q-1}` for `(1,2), (1,4), (2,5), (3,7)`. Agrees with
  the receipt.
* `controls.py` (blob `c6c2e5b8ad1f`): `ALL CONTROLS PASSED`; C1 classical
  `(x, xy^2-y)` in the swapped frame is regular with chart Jacobian
  `2cu + 1` (not monomial); C2 `F_2, F_3, F_4` regular with non-monomial
  chart Jacobian; C3 `x` never regular; C4 transport identity true.

Reviewer script `review_checks_chart_normal_form.py` (exact, `REVIEW CHECKS
PASSED`): M1 separatedness formula vs gcd criterion on eight cases including
the violating `(2,4,w^2)`, `(2,5,w^3)`, `(4,6,w^2+w^4)` and the high-degree
`(2,3,w+w^4)`, `(3,7,w^3+w^6)`; M2 (A.4.1) exact restatement with round trip
on `F_2`, and the automorphism mutation `(x+y^2, y)` (monomial chart
Jacobian, `x+y^2` not regular) on three surfaces; M3 the classical
non-Keller `(x, xy^2-y)` in R1's own frame (fibration coordinate `y`,
`q=1, n=2, beta=-w`): `P o theta = cu^2 + u`, `Q o theta = c`, chart Jacobian
`2cu + 1`, non-monomial, index one; M4 A.5 structure on `F_2`, `F_3`:
content `rho = x^9, x^20`, primitive part of `x`-degree exactly `mu` with
leading coefficient `c^1`; M5 `ord_u(dx ^ dy) = n-q-1` on four cases
including `beta` of degree `> n-1`; M6 pole orders in `Y(2,3,w+w^4)`.
Scratch-only: `intmat.py`, `ample.py` (boundary intersection matrix of
`Y(2,3,w+w^4)~`, signature `(1,7)`, ample boundary divisor found by LP).

Attempted countercontrol to "chart exists but `Pi` is not polynomial": none
exists, because `Pi in C[c,u]^2` follows from `P, Q in O(Y)` alone; a
"Keller-like rational map" with `P notin O(Y)` simply has no extension to
`Y` and is outside the hypothesis (the normalization is defined by `P, Q`).
The universal intermediate claims of Part A are all consequences of
`P, Q in O(Y)`, `dP ^ dQ = kappa dx ^ dy`, and the BGV structure theorems;
I found no gap to exploit other than (R-a), (R-b), (S1), (S2).

## 5. First unresolved ancestor and dependents (question 4)

Ancestors, with their evidence class as used here:

* BGV Lemma 11.1, Theorem 11.2(1),(2),(3.c),(5),(6),(7), Cor. 11.4:
  QUOTED-CHECKED at the primary PDF (pp. 51--55) for this review.
* Kambayashi--Miyanishi Thm. 1 and BCW Thm. 4.4: imported through BGV's
  own proof (p. 53); not read in their primary sources by this reviewer.
* `K_Y = sum (a_j-1) M_j` (C/immersed-source-extension Section 4): reviewed
  PASS (C/299). Used for `n = q + e`.
* One missing prime, residue degree one, index `e`, `v = 1` germ:
  review-global-line-51b82ecf PASS at its scope.
* `Y` smooth in the one-bad sector: DERIVED (dossier Section 9, H_B (ii));
  the nodes step is author level. This is the first ancestor of R1 Part A
  that is not independently reviewed.
* `e_j >= 2` for every missing prime of every Keller non-automorphism: OPEN
  as a universal statement (BP21-01 covers complete irreducible divisors).
  This is the first unresolved ancestor of Corollary 2's forward direction
  in its universal reading.

Dependents (PLAN and packet consumers):

* PLAN head H_A (one-bad `N >= 1` sector): R1 Part A rewrites the geometric
  residual as "polynomial `Pi` with `Jac = -q u^{e-1}` and (A.4.1)"; Part B
  (`q = 1` system E1--E7) consumes A.6--A.7 and is not reviewed here.
* `C_20260921_CA_TWO_TRACE_ENDPOINT` (Route A): R1's consumer (ii) claims
  trace regularity of the fibration coordinate when `q < e`; only the local
  Kummer computation is offered and it is not reviewed here.
* ONE-PRIME target statement and Lemmas 2--4, `keller_search.py`,
  `run_grid.py`: consume A.1--A.4 and Lemma 1; their `beta` enumeration is
  affected by (S1) for `q >= 2`.
* `docs/ramification-controls-normalization-singularities.md` (QS2) and the
  T123 templates: consumer (iii) of R1, structural only.
* The prior independent review of ONE-PRIME
  (`review-independent-20260921-75bb5782/review.md`, verdict REPAIR) is
  consistent with this one on Lemma 1, Corollary 1 and the non-contracted
  converse; it did not raise (S1) or (S2), and it flagged the "every pole
  order" sentence, which Section 2 above shows is derivable.

## First bad bridge with exact repair

There is no invalid load-bearing bridge in A.1--A.5 or in Lemma 1. The first
SCOPE-invalid bridge is in Corollary 2's forward direction, where "target
theorem" is silently read with `d <= n-1` (the 01-target statement) and
`e >= 2` for the prime at hand. Exact repair (two lines, no new mathematics):

    Target (repaired): for every q >= 1, e >= 1, n = q + e, every
    beta in w C[w] with gcd(q, {k-n : b_k != 0}) = 1 (q >= 2) and some
    b_k != 0, 1 <= k <= n-1, there is no Pi in C[c,u]^2 with (J) and (R).

With this statement Corollary 2 reads: target  <=>  every `X u M_j` of
every Keller non-automorphism (any residue degree, any `e_j >= 1`) is
singular, where "<=" is for the non-contracted charts only, exactly as the
packet already says for the converse. R1 A.2's text is compatible with the
repaired target; only the ONE-PRIME `01-target` clause `d <= n-1` and Lemma
2.1's `d <= n-1` need the change, and any `beta`-enumeration for `q >= 2`
must include exponents `k >= n` with `q` not dividing `k - n` (modulo
`w^n C[w^q]`).

Wording repairs in R1 A.2 (not load-bearing): replace "connected etale
`mu_q`-cover (free action, since `Y` is smooth)" by "finite cover, etale
over `x != 0` and along `M`; the `q` lines over infinity are distinct and
permuted simply transitively because `Y` is smooth along `M`"; in A.4
replace "nonproper set is `C u F({x=0})`" by "`F({x=0})`, plus `C` when
`q >= 2`".

## Exact scope boundary and non-claims

Reviewed and passing: A.1--A.5 as theorems about a smooth affine `Y = A^2 u
M` with `M` a missing prime of an actual Keller map of residue degree one
and index `e`, with `beta` of arbitrary degree; Lemma 1 for arbitrary
`(q, n, beta)`; Corollary 2 with the repaired target. Applicability to the
one-bad sector is at the evidence class of its weakest ancestor (DERIVED
smoothness of `Y` over the nodes).

Not claimed: any exclusion of a Keller member; any statement about singular
`X u M_j`; Part B (E1--E7) or `q >= 2` intersection systems; ONE-PRIME
Lemmas 2--4 and the Groebner calibrations; trace regularity (Route A);
the affineness of `Y(q,n,beta)` for arbitrary admissible data (only the
witness `(2,3,w+w^4)` was checked, and only affineness of `Y~`, which
implies affineness of `Y`); a coordinate-choice lemma reducing to
`d <= n-1`; primary-source reading of Kambayashi--Miyanishi or
Bass--Connell--Wright.

## Reopening condition

Reopen this review if: (a) a coordinate-choice lemma is proved showing that
every smooth `X u M_j` admits a coordinate with `d <= n-1` (then S1 becomes
unnecessary and the searches regain their claimed coverage); (b) a reviewed
per-prime `e_j >= 2` theorem for reducible nonproper divisors appears (S2
closes); (c) the DERIVED smoothness of `Y` over ordinary nodes in the
one-bad sector is refuted or independently reviewed (changes the evidence
class of the application, not the theorems); (d) any of the frozen blobs
above changes in A.1--A.5, Lemma 1 or Corollary 2.
