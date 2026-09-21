# Independent hostile review: CUBIC-cascade packet (Theorems 1, 1', 2, Lemma A, Corollary via RL)

Reviewer: Fable/Claude (Opus), fresh context, 21 September 2026. Review only;
no promotion, no git operations, candidate files untouched. JC2 remains OPEN.

## FROZEN INPUTS

Live main at review start: `git rev-parse HEAD` = `daa2ada26c1c9ea9e5c3fe32844a4cb086851e52`
(the packet was written at `dca22cf1…` and is committed in HEAD `daa2ada2` by the
coordinator; `git ls-tree HEAD` blob ids equal the on-disk `git hash-object` ids below, so the
reviewed text is the committed text). Git blob ids of every file relied on:

| file | blob |
|---|---|
| `CUBIC-cascade/02-result.md` (the candidate) | `25efb2ff5379d94eefa3e48c796a5313733104ae` |
| `CUBIC-cascade/01-target-and-bridge.md` | `1d744e611cef96a48abefe7ddafa25e820dc4777` |
| `CUBIC-cascade/README.md` | `93ba81ac7892d41ab5ad88e9bc2f3397fbbbb7e6` |
| `CUBIC-cascade/receipt.txt` | `45d863e7044d01ff8642985a63a9b81a3f2f0d1a` |
| `CUBIC-cascade/cascade.py` | `03c7cb9f6ebabced83bd39266574c5fbe169d1ba` |
| `CUBIC-cascade/verify_member.py` | `632234195be970e54d8f147996d36342f9ef7c96` |
| `CUBIC-cascade/run_verify.py` | `c506375ab65897c973b7a7d1177d6fc236d92d96` |
| `CUBIC-cascade/controls.py` | `9482cc7aeb7248f402d72f686076df8c8e7e9ffe` |
| `CUBIC-cascade/check_d4.py` | `95c3beef16ade11d919f616ba336eec1cc0c108c` |
| `CUBIC-cascade/exotic_line.py` | `88ce68fd5e51e40e812c0dc3f5c87ea2c5f1f630` |
| `CUBIC-cascade/formal_power.py` | `815b1cba79a37ada091a600393b36c96f12464fc` |
| `CUBIC-cascade/families.py` | `fd6a100c7caec3cfcda0e45b94a6a0e505f29a23` |
| `CUBIC-cascade/newton_box.py` | `13a405789001279248ad6080d18cf65e5bc8ff06` |
| `CUBIC-cascade/check_n11.sage` | `92e0e5d9c3ba6f47fd6b33f828b0369331dbd663` |
| `CUBIC-cascade/run_all.sh` | `41bdc4b5d9aeccb6b447cda4b5d313e95e59745c` |
| `route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` (CI, RL) | `8440220cc91ab131ff88349acad814d18cb38f63` |
| `route-A-20260921/CI-37e70a97-astra/03-legal-target-descent-and-unresolved-coverage.md` | `c0854fe291e3710bd4e21c18f75c244a92740d30` |
| `route-A-20260921/CI-37e70a97-astra/review-ci-20260921/review.md` | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` |
| `external-intake/grok-20260921/01-theorem34-constant-leading-34-chart.md` | `2e36c209a76bd2e8dd46d74a3c3cb8de039e2a02` |
| `external-intake/grok-20260921/grok.md` | `887118db7dbf9aef678bbe75d2678d1c1a92cdca` |

The sha256 digests of the ten scripts and five inputs listed in `receipt.txt` were recomputed
and all match (so the receipt describes the files on disk). Also read: `docs/target.md`,
`docs/agent/research-workflow.md` section 6, CLAUDE.md sections "Mathematical scope and
review" and "Evidence and synchronization", `docs/literature-statements.yaml` entries
CHAU04-LEAD, LANG91-SIM, AM73-DEF, MOH80-DEF, AM73-APPROXROOT-DEF (novelty section).

Reviewer artefacts (this directory): `review_check_fable_cubic_cascade_20260921.py`
(independent checker, does not import the packet's `cascade.py`) and
`review-fable-cubic-cascade-20260921-receipt.txt` (its executed output and the replay of the
packet's scripts). Scratch logs: `/mnt/storage/claude-scratch/jc2/review-cubic-cascade/`.

## VERDICT

**Theorem 1 (3 ∤ N, depressed constant-leading cubic, `J ∈ C[u]\{0}` ⟹ `u` integral): PASS.**
Reconstructed from §1-2 alone; every step (Fact 0, degree bound 2.1, adapted weights 2.2,
Lemma A, top-component identification 2.4, isobaric resultant 2.5) is correct as written, with
one implicit vacuity case (when `6 ∤ (N+2)W−6` the hypotheses are contradictory; the proof's
inequalities still hold) that should be stated but is not a gap.

**Theorem 1' (all N by the in-class descent): PASS.**
`B − A^{N/3}` stays in the class by Fact 0, preserves `J` and `C[A,B]`, strictly lowers `N`,
and `N' = 0` is excluded by `J ≠ 0`; the descent needs nothing from packet 03 beyond the
trivial monic case. The resultant `Res_Z(A−X, B−Y)` is even invariant under the shear
(reviewer control R4), so integrality does not depend on where the descent stops.

**Lemma A: PASS.** The Euler/d-log argument is correct; the UFD step uses exactly `gcd(3,N)=1`
(general: `gcd(d,N)=1`), and "depressed" enters only through the `Z^{d−1}` coefficient of
`(Z+h)^d`. Controls M3 (gcd 2) and M4 (non-depressed) show both hypotheses are load-bearing.

**Theorem 2 (coprime `(d,N)`, one monic component): PASS-WITH-SCOPE.**
The proof is a verbatim generalisation (Fact 0 with `d b_N'`, degree bound with
`w = max_i deg a_i/(d−i)`, Lemma A with `B_0^d = cA_0^N`, isobaric resultant of weight `dN`);
I reconstructed each step and confirmed on `(4,5)` members obtained by my own linear solve.
Scope: author level, as the packet says; "one monic component" is used in Fact 0, in the
depression being a Jacobian-one automorphism, and in specialising the resultant; the other
leading coefficient is then forced constant.

**Corollary via Theorem RL (no Keller pair has a constant-leading `deg_c = 3` chart pullback;
by Theorem 2 none with coprime `(d,N)` and one constant leading coefficient): PASS-WITH-SCOPE.**
RL's reviewed proof consumes only "`u` integral over `C[A,B] ⊂ θ(C[x,y])`", which Theorem 1'/2
supply; the depression is an automorphism of `C[c,u]` fixing `u` with Jacobian 1, so
`J_{(Z,u)} = qκu^{n−q−1} ∈ C[u]\{0}` and `C[A,B]` is unchanged. The scope is exactly the
constant-leading (`h ∈ C^*`) branch of packet 03's residual; nonconstant `h`, `gcd ≥ 2` with
no divisibility, several missing primes and singular normalizers are untouched.

**Novelty: NOVELTY-UNRESOLVED** (section 7); the ingredients are classical.

## 1. Reconstruction of Theorem 1 from §1-2 alone

Setting: `A = Z^3 + f(u)Z + g(u)`, `B = Σ_{k≤N} b_k(u) Z^k`, `J = A_Z B_u − A_u B_Z`.

**(1.1)** Recomputed: `A_Z B_u = Σ_k (3 b_k' Z^{k+2} + f b_k' Z^k)`,
`A_u B_Z = Σ_k (k f' b_k Z^k + k g' b_k Z^{k−1})`; the `Z^m` coefficient is
`c_m = 3 b_{m−2}' + f b_m' − m f' b_m − (m+1) g' b_{m+1}`. Correct.

**Fact 0.** `c_{N+2} = 3 b_N'` (all other terms need an index `> N`). With `J ∈ C[u]`,
`b_N ∈ C`. Correct, and it holds for any `B` with `J(A,B) ∈ C[u]` (used again in the descent).
General `d`: `c_{N+d−1} = d b_N'` because `deg_Z A_u ≤ d−1 < d` when `a_d ∈ C^*`.

**Fact 1.** If `f, g ∈ C` then `A_u = 0`, `J = (3Z^2+f) B_u` has positive `Z`-degree unless
`B_u = 0`, i.e. `J = 0`. Correct; it gives `w > 0`.

**2.1 degree bound.** `w = max(deg f/2, deg g/3)` (rational, `> 0`). From `c_{N+1} = 3b_{N−1}'`
one gets `b_{N−1} ∈ C`; from `c_N = 3b_{N−2}' − N f'` (with `b_N = 1`), `deg b_{N−2} ≤ deg f ≤ 2w`.
For `2 ≤ m ≤ N−1` the equation `c_m = 0` expresses `3 b_{m−2}'` through `b_m, b_{m+1}` only
(and `f, g`), with degree `≤ max(deg f + deg b_m, deg g + deg b_{m+1}) − 1 ≤ (N−m+2)w − 1`
by downward induction, so `deg b_{m−2} ≤ (N−m+2)w`; when the right side is `0`, `b_{m−2}` is
constant and the bound holds because `w > 0`. All `b_k`, `0 ≤ k ≤ N`, are covered for
`N ≥ 2`; for `N = 1` the only lower coefficient is `b_0` (constant by `c_2 = 3b_0'`). The bound
holds for every coefficient, including `f = 0` (`w = deg g/3`), `g = 0`, `f` a nonzero
constant (`deg f = 0` contributes nothing), and `3 deg f ≠ 2 deg g` (the max handles it).
Reviewer sweep R1 confirms the bound on members produced by an independent linear solve.

**2.2 weights.** `W = 6w = max(3 deg f, 2 deg g) ∈ Z_{>0}`, `wt Z = W`, `wt u = 6`.
`wt(fZ) = 6 deg f + W ≤ 3W` iff `3 deg f ≤ W`, with equality iff `3 deg f = W`; likewise
`wt(g) = 6 deg g ≤ 3W` iff `2 deg g ≤ W`. Hence `A^top = Z^3 + f^top Z + g^top` with
`(f^top, g^top) ≠ (0,0)` by the definition of `W` as a maximum, so `A_0 ≠ Z^3` in every case
(`f = 0`: `g^top ≠ 0`; `g = 0` or `g` constant: `f^top ≠ 0`; `f` constant: `f^top = 0`,
`g^top ≠ 0`). `wt(b_k Z^k) ≤ 6(N−k)w + kW = NW`, so `B^top = Z^N + (weight-NW parts)`, monic
of `Z`-degree `N`. Both faces are weighted homogeneous; `A_0` has zero `Z^2` coefficient.
Correct. Note also `A_0(Z,0) = Z^3` since `f^top, g^top` are monomials of positive `u`-degree.

**2.3 Lemma A.** Let `E = W Z ∂_Z + 6u ∂_u`; Euler gives `E A_0 = 3W A_0`, `E B_0 = NW B_0`.
If `J(A_0,B_0) = 0`, with `λ = ∂_Z B_0/∂_Z A_0` (denominator `3Z^2 + f^top ≠ 0`) one has
`∂_u B_0 = λ ∂_u A_0`, hence `E B_0 = λ E A_0`, so `λ = N B_0/(3A_0)`, so
`3 dlog B_0 = N dlog A_0` for both partials and `Φ = B_0^3/A_0^N` has `dΦ = 0`, i.e.
`Φ ∈ C` (characteristic 0, `C` algebraically closed: the kernel of all derivations of
`C(Z,u)/C` is `C`). So `B_0^3 = c A_0^N`, `c ∈ C^*`. In the UFD `C[Z,u]`, `3 mult_p(B_0) = N e_p`
for each prime `p | A_0`, and `3 ∤ N` forces `3 | e_p`: `A_0 = c' H^3`, `deg_Z H = 1`, leading
coefficient constant, `H = Z + h(u)`, `c' = 1`, and the `Z^2` coefficient `3h` must vanish,
so `A_0 = Z^3`, contradicting 2.2. Correct. The lemma uses only: weighted homogeneity of
both faces, `A_0` monic depressed and `≠ Z^3`, `gcd(3,N) = 1`. It does not need `A_0`
squarefree (a double root `A_0 = p^2 q` still has a multiplicity not divisible by 3).

**2.4 top component.** Differentiation lowers weight by exactly `wt` of the variable (or
kills the term), so `A_Z B_u − A_u B_Z = J(A_0,B_0) + (lower weight)`; `J(A_0,B_0)` is weighted
homogeneous of weight `(N+2)W − 6` and nonzero by Lemma A, hence it is the top weight
component of `ρ(u)`: `J(A_0,B_0) = ρ_top u^{deg ρ}`, `6 deg ρ = (N+2)W − 6`. Correct.
Implicit vacuity: if `6 ∤ (N+2)W − 6`, the weight-`((N+2)W−6)` component of `ρ(u)` is `0`,
contradicting Lemma A, so no such pair exists and the theorem holds vacuously (reviewer
control R2: `A = Z^3 + uZ`, `N = 5` has no `B` with `J ∈ C[u]\{0}`). The text does not say
this; it should, but every inequality used remains valid. The orbit argument for
`V(A_0,B_0) ⊂ {u = 0}` is correct (`(WZ_0, 6u_0) ≠ 0` is tangent to the curve
`{A_0 = B_0 = 0}` through `(Z_0,u_0)`, so both gradients lie in a line and `J` vanishes there).
Together with `A_0(Z,0) = Z^3`, `V(A_0,B_0) = {0}`.

**2.5 isobaric resultant (load-bearing).** `Res(p,q)` for monic `p` (degree 3) and `q`
(degree `N`) is isobaric of weight `3N` for `wt a_i = 3−i`, `wt b_k = N−k`: checked by the
scaling `Res(t^{−3}p(tZ), t^{−N}q(tZ)) = t^{−3N} Res(p,q)` (roots scale by `1/t`, each
`q_t(r/t) = t^{−N} q(r)`). The coefficients of `A_0` are `u`-monomials of weight `(3−i)W`,
those of `B_0` of weight `(N−k)W`, so `Res_Z(A_0,B_0) ∈ C[u]` is weighted homogeneous of
weight `3NW`, nonzero (2.4: for `u_0 ≠ 0` the monic specialisations are coprime and
specialisation commutes with the Sylvester determinant because both leading coefficients are
constant), hence `= ρ_res u^{NW/2}`. Giving `X, Y` the weights `3W, NW`, the coefficients of
`A − X, B − Y` in `C[u,X,Y]` have weights `≤ (3−i)W, ≤ (N−k)W` with top parts the coefficients
of `A_0 − X, B_0 − Y`; isobarity makes every monomial of `Res_Z(A−X,B−Y)` of weight `≤ 3NW` and
the weight-`3NW` component equal to `Res_Z(A_0−X, B_0−Y)`. In that component the monomials
`u^a X^b Y^c` satisfy `6a + 3Wb + NWc = 3NW`, so `a = NW/2` forces `b = c = 0`, and the
coefficient of `u^{NW/2}` is `Res_Z(A_0,B_0)|_{u^{NW/2}} = ρ_res`; every other monomial of the
full resultant has `u`-degree `< NW/2`. So the leading `u`-coefficient of
`Res_Z(A−X,B−Y) ∈ C[X,Y][u]` is the nonzero CONSTANT `ρ_res`, independent of `X, Y`: exactly
the claim. Finally `Res_Z(A−X,B−Y)|_{X=A,Y=B} = 0` in `C[Z,u]` (for monic `p, q` over a domain
with a common root `Z` in the domain, `p = (Z'−Z)p_1` and `Res(p,q) = q(Z)·Res(p_1,q) = 0`;
the pointwise argument in the text is equivalent). So `u` is a root of the monic polynomial
`ρ_res^{−1} P(T) ∈ C[A,B][T]` of degree `NW/2`. Correct. Reviewer checker verifies the
vanishing `P(u)|_{X=A,Y=B} = 0` symbolically on every member (the packet's `verify_member.py`
checks only the leading coefficient), and for the `N = 4` member an independent lex Gröbner
elimination of `(A−X, B−Y)` returns a monic generator of `u`-degree 12 dividing the resultant.

## 2. Theorem 1' (3 | N): the descent stays in the class

With `A` monic of `Z`-degree 3 and `B` of `Z`-degree `N = 3m` with constant leading coefficient
`λ`, `B' = B − λA^m` has `Z`-degree `< N`, `J(A,B') = J(A,B)` (`J(A,A^m) = 0`) and
`C[A,B'] = C[A,B]`. No lemma of packet 03 is needed beyond this monic special case (packet 03's
lemma covers the general `b/a^m ∈ C^*`; here `a = 1`). By Fact 0 applied to `(A,B')` the new
leading coefficient is again constant, so the pair is again in the class after scaling;
`B' ∈ C[u]` is impossible since then `J = A_Z B'_u` would have positive `Z`-degree unless
`J = 0`. Iterating, `N` strictly decreases to some `N'' ≥ 1` with `3 ∤ N''`, and Theorem 1
applies (`N'' ∈ {1,2}` included: for `N'' = 1` the cascade forces `B = Z + const`, `f ∈ C`,
`J = −g'`, and `g(u) = A − Z^3 − fZ ∈ C[A,B]` is monic in `u` up to a constant; for `N'' = 2`
the argument of §2 runs unchanged). Correct.

Reviewer control R4 (`A = Z^3 + 2Z + u^3 + u`, `B = A^2 + Z + 7`): `J = −3u^2 − 1 ∈ C[u]`,
the adapted top faces have `J(A_0,B_0) = 0` (Lemma A's conclusion genuinely fails for
`3 | N` without descent: `B_0 = A_0^2`), yet `Res_Z(A−X, B−Y) = Res_Z(A−X, Z+7−(Y−X^2))` is
literally invariant under the shear (`B ≡ X^2 + Z + 7 mod (A−X)`), `u`-degree 3, leading
coefficient `−1`. So the descent repairs the *proof* (Lemma A), and the resultant conclusion
itself is shear-invariant, which is why Theorem 1' needs no bookkeeping of where the descent
stops.

## 3. Theorem 2 (coprime `(d,N)`, one monic component)

Reconstruction with `A = Z^d + Σ_{i≤d−2} a_i(u)Z^i` (depressed, monic) and `B` of `Z`-degree
`N`, `gcd(d,N) = 1`, `J ∈ C[u]\{0}`:

* Fact 0: `c_{N+d−1} = d b_N'` (only `i = d, k = N` reaches that `Z`-degree because `a_d = 1`
  is constant), so `b_N ∈ C^*`; normalise `b_N = 1`. Fact 1 as before gives some nonconstant
  `a_i`, so `w := max_i deg a_i/(d−i) > 0`.
* Degree bound: the `Z^{k+d−1}` coefficient of `J` reads
  `d b_k' = −Σ_{i≤d−2} (i a_i b_{k+d−i}' − (k+d−i) a_i' b_{k+d−i})` (the `i = d−1` term is absent
  because `a_{d−1} = 0`), involving only `b_{k+2}, …, b_{k+d}`; downward induction gives
  `deg b_k ≤ (N−k)w` exactly as in 2.1.
* Weights `(wt Z, wt u) = (W, m)` with `W/m = w` in lowest terms (any positive integer
  multiple works; the packet's "`d!`-scaled" phrase means this). Then `A_0 = Z^d + Σ a_i^top Z^i`
  with at least one `a_i^top ≠ 0`, zero `Z^{d−1}` coefficient, and `B_0` monic of degree `N`.
* Lemma A with `E = WZ∂_Z + mu∂_u`: `B_0^d = cA_0^N`; `d | N e_p` and `gcd(d,N) = 1` give
  `d | e_p`; `A_0 = (Z+h)^d`, `Z^{d−1}` coefficient `dh = 0`, so `A_0 = Z^d`: contradiction.
* 2.4-2.5 verbatim with `3 → d`: `Res` isobaric of weight `dN`, `Res_Z(A_0,B_0) = ρ_res u^{dNw}`,
  `Res_Z(A−X,B−Y)` has constant leading `u`-coefficient `ρ_res`, `u` integral.

Where "one monic component" is used: (i) Fact 0 needs `a_d ∈ C^*` (with `a_d` nonconstant
the `Z^{N+d−1}` coefficient is `d a_d b_N' − N a_d' b_N`, packet 03's equation, which does not
force `b_N` constant); (ii) the depression `Z → Z − a_{d−1}/(d a_d)` is a polynomial
automorphism of `C[Z,u]` fixing `u` only when `a_d ∈ C^*`; (iii) the top faces are monic and
the resultant specialises. Given one constant leading coefficient the other is forced
constant (Fact 0), so "one monic component" is the correct hypothesis; the symmetric case
`B` monic swaps the roles (sign of `J` irrelevant).

Reviewer control R6: for `A = Z^4 + 3u^2Z^2 + (9/8)u^4` the space of `B = Z^5 + …` with
`deg b_k ≤ 5` and `J(A,B) ∈ C[u]` is a 3-parameter affine space; two random points have
`J ≠ 0` and pass every step (`deg_u Res = 20 = dNw`, leading coefficient `59049/524288`,
`P(u)|_{A,B} = 0`), reproducing `check_d4.py`'s constant independently of that script.

Scope note: Theorem 2 is author level in the packet and I keep it there; the argument is
identical in structure to Theorem 1 and I found no gap, but its only executed controls are
bidegree `(4,5)`. Note also that coprime `(d,N)` with `J` a nonzero CONSTANT is vacuous for
`min(d,N) ≥ 2` (the top component `J(A_0,B_0)` would have positive weight `(N+d−1)W − m > 0`),
consistent with the classical degree-divisibility fact for Jacobian pairs; the content of the
theorem is for nonconstant `ρ(u)`, which is the chart situation.

## 4. Grok N = 4 reproduction and the cascade/exotic claims (§4-5, not load-bearing)

`cascade.py 4` (replayed) gives `b_3 = c_3`, `b_2 = 4F/3 + c_2`, `b_1 = Fc_3 + 4G/3 + c_1`,
`b_0 = 2F^2/9 + 2Fc_2/3 + Gc_3 + c_0`, `R_4 = −4FG/3 − Fc_1 − 2Gc_2`, `J = c_0`. With `c_3 = 0`,
`G = g_0`, `c_1 = −4g_0/3`, `c_2 = κ/3` this is exactly Theorem 34(b)'s
`B = Z^4 + ((4s+κ)/3)Z^2 + (2/9)s^2 + (2κ/9)s + ν` and `J = s'·2s(2s+κ)/9`; the member
`s = u^2+u` gives leading coefficient `2/729` (packet and reviewer checker agree, and the
reviewer's Gröbner elimination returns a monic degree-12 generator dividing the resultant).
The reviewer sweep R1 also reproduces Proposition 5.1's parity/direction pattern without using
the packet's code: with `g` constant only even `N` (4, 8) admit members, with `f` constant only
`3 | N−1` (4, 7), and generic `(f,g)` with `3 deg f = 2 deg g` but the wrong ratio admit none.
The exotic `N = 8` line (`deg f = deg g = 1`, `c_7 = 1`, `e = 3`, `δ = 2`, `t = u`): the
`B`-space with `deg b_k ≤ 6` is a 4-parameter affine space; four random points have `J ≠ 0`,
`W/m = 1/2`, `J(A_0,B_0) = −4096000000 u^4/847288609443`, `deg_u Res = 12 = 3·8·(1/2)` with
constant leading coefficient: the exotic points obey Theorem 1, as claimed. §4-5 are not
consumed by Theorem 1 and were not re-derived beyond these spot checks (`formal_power.py`,
`families.py`, `newton_box.py`, `check_n11.sage` were not replayed by me; their receipt lines
are recorded in `receipt.txt` and do not carry weight in the verdict).

## 5. Computations: replay and reviewer mutations

Replayed with explicit timeouts (all exit 0; outputs in the reviewer receipt and in
`/mnt/storage/claude-scratch/jc2/review-cubic-cascade/`): `controls.py` (M3-M5, 0.6 s),
`check_d4.py` (three `(4,5)` members and reparametrisations, 19 s), `run_verify.py`
(13 members, all `THEOREM STEPS OK=True`, plus M1 and M2, 4.7 s). Outputs match
`receipt.txt` line by line (leading coefficients `2/729`, `−49/19683`, `−123904/531441`,
`8/729`, `−250/14348907`, `21125/27`, `812048384/27`, `−686/387420489`, `59049/524288`,
`−7144929/262144`). Not replayed by me: `cascade.py`, `formal_power.py`, `exotic_line.py`,
`families.py`, `newton_box.py`, `check_n11.sage` (non-load-bearing §4-5 material; their
receipt entries are taken as the author's record only).

Reviewer checker `review_check_fable_cubic_cascade_20260921.py` (own code; 21 s; exit 0):

| control | content | result |
|---|---|---|
| R0 | Theorem 34(b) member from the grok formula; exotic `N=8`, `t=u` (4 points of the 4-parameter `B`-space) | all steps + `P(u)|_{A,B}=0`; Gröbner oracle monic deg 12 at `N=4` |
| R1 | linear sweep: 7 pairs `(f,g)` × `N ∈ {4,5,7,8}`, `B`-space solved exactly, 2 random points each when nonempty | 14 members with `J ≠ 0`, all pass every step; empty exactly where Prop. 5.1 predicts |
| R2 | parity vacuity `A = Z^3+uZ`, `N=5` (`NW/2 = 15/2`) | no `B` with `J ∈ C[u]` at all (system inconsistent) |
| R3 | non-depressed cubic: shear `Z → Z+u^2` of the `N=4` member (`a_2 = 3u^2`) | `J` unchanged; depression recovers the member; steps pass |
| R4 | `3 | N` without descent: `(A, A^2+Z+7)` | `J(A_0,B_0) = 0` (Lemma A fails), resultant shear-invariant, leading coefficient `−1` |
| R5 | Lemma A on 200 random weighted-homogeneous depressed `A_0 ≠ Z^3`, monic `B_0`, `3 ∤ N` | 0 failures; structured `J=0` cases `(H^2,H^3)`, `((Z+u)^3,(Z+u)^5)` reproduced |
| R6 | Theorem 2, `(4,5)`, `B`-space solved independently of `check_d4.py` | 2 members pass; leading coefficient `59049/524288` |
| R7 | residual probe `(4,6)`, `A = (Z^2+u)^2 + Z` | no `B` of `Z`-degree 6 with `J ∈ C[u]` exists for this `A` (no claim either way) |

Countercontrol attempt "resultant leading coefficient depending on `X`" inside the class:
none found, and none can exist by 2.5 (every monomial containing `X` or `Y` has
`u`-degree `< NW/2` for weight reasons); the search space of R1 (exact affine solution spaces,
not hand-picked members) is the reviewer's independent evidence. The exotic `N = 8` member,
the packet's "smallest countercontrol" to the grok bridge (ii), satisfies the theorem.

A finite sweep is not a proof; the verdict rests on section 1, the sweep only failed to
falsify it.

## 6. Applicability (Theorem RL composition) and exact scope

The actual one-prime chart is `A = P∘θ, B = Q∘θ ∈ C[c,u]`, `θ = (u^{−q}, u^n(c − β(u^{−1})))`,
with `J_{(c,u)}(A,B) = qκu^{n−q−1}` by the chain rule (0.1) of the CI note; polynomiality of
`A, B` forces `n − q − 1 ≥ 0`, so `J ∈ C[u]\{0}` (a monomial; the theorem needs only
`C[u]\{0}`). RL's reviewed proof (`review-ci-20260921/review.md`, "RL and the q>1 subfield
issue") uses only: `θ` injective, `B' = θ(C[x,y])` normal, `u^q = θ(1/x) ∈ Frac(B')`, and
"`u` integral over `C[A,B] ⊂ B'`". Any theorem supplying the last predicate plugs in; the
Corollary is therefore a legitimate use of RL at its reviewed scope, not an extension of RL.

Composition checked: for `deg_c A = 3`, `lc_c A ∈ C^*`, the map `Z = c + a_2(u)/3` is an
automorphism of `C[c,u]` fixing `u` with Jacobian 1, so `J_{(Z,u)} = J_{(c,u)} ∈ C[u]\{0}` and
`C[A,B]` is the same subring of `C[c,u] = C[Z,u]`; `B` needs no hypothesis (Fact 0); `N ≥ 1`
is automatic; `3 | N` descends inside the class. Then Theorem 1' and RL give the contradiction.
For Theorem 2 the same holds with `Z = c + a_{d−1}/(d a_d)`.

**Does the actual chart satisfy "constant leading coefficient"? No, not in general.** Packet
03 §3 shows only `a = αh^{d/g}`, `b = βh^{N/g}` with `h ∈ C[u]`; constant leading coefficient
is the sub-case `h ∈ C^*`. Exact statement of what is removed from packet 03's residual
(the residual after all divisibility shears, both `c`-degrees `≥ 3`, neither dividing the
other): the constant-leading branch of every bidegree `(3,N)` and `(N,3)` (Theorem 1'), and
of every coprime `(d,N)` (Theorem 2, author level). Still open in the constant-leading
branch: `gcd(d,N) ≥ 2` with neither dividing the other — `(4,6), (6,4), (4,10), (6,8), (6,9),
(6,10), (8,12), …` — where the top faces are powers of one `H` and `J(A_0,B_0) = 0` (the
packet says this correctly). Open outside it: every nonconstant `h`, including coprime
bidegrees (the transport `Z' = hZ` is only rational), multiple missing primes, singular
normalizers, and W16's chart-production coverage itself (author level per the CI review).
The Corollary is a statement about chart pullbacks in a normalised class; it is not a
statement about all Keller pairs and contributes nothing to JC2 without the open coverage
arrows.

## 7. Novelty: NOVELTY-UNRESOLVED

Not verified against primary literature in this review. Ingredients that are classical and
should not be claimed: Lemma A is the weighted form of the common-power relation for
algebraically dependent (weighted-)homogeneous polynomials (registry CHAU04-LEAD in the
total-degree case; the Euler/d-log proof is the textbook one, e.g. van den Essen's book
Ch. 10 style, Abhyankar's expansion lectures, Nagata's weighted-degree treatment of
Jacobian pairs); "top faces with only the trivial common zero ⟹ finite map" is the standard
quasi-homogeneous properness criterion, and the isobaric-resultant proof of it is standard.
The specific packaging — `J ∈ C[u]\{0}` (not constant), one monic depressed component of
degree coprime to the other, conclusion "`u` integral" — is a "Jacobian pair over `C[u]`"
statement that I do not recognise as a named theorem; it may exist in the "one place at
infinity"/approximate-root literature (Abhyankar–Moh 1973, Moh 1974/1975 registry entries
MOH75-POWER, AM73-DEF; Mello–Xavier's survey line in `docs/literature.md` on injectivity when
one component has one place at infinity) in a different guise. Theorem 2 with constant `J` is
vacuous for `min(d,N) ≥ 2` and is then the classical degree-divisibility fact, so any novelty
lies only in the nonconstant-`ρ(u)` case. Keep NOVELTY-UNRESOLVED; a theorem-level comparison
with Abhyankar–Moh's expansion technique for `f ∈ C[u][Z]` monic in `Z` is required before
any publication claim.

## 8. First bad bridge

None found in Theorems 1, 1', 2, Lemma A, or the RL composition. Presentation repairs (not
gaps): (a) §2.4-2.5 should state the vacuity case `6 ∤ (N+2)W − 6` (equivalently `NW` odd) in
which no pair exists; (b) §2.6 should give the weights explicitly (`wt Z = W`, `wt u = m`,
`W/m = w`) instead of "`d!`-scaled"; (c) §3 should say that the descent uses only the monic
special case of packet 03's lemma; (d) §7 SCOPE should say in one line that the actual chart
has constant leading coefficient only when packet 03's `h` is constant (the CONSUMER paragraph
implies it, the SCOPE line "closes the entire structural class" reads wider than it is).

## 9. Exact scope boundary and non-claims

Proved (author level, now independently reconstructed): for `A, B ∈ C[Z,u]` with
`A = Z^3 + fZ + g`, any `N ≥ 1`, `J(A,B) ∈ C[u]\{0}`: `u` integral over `C[A,B]`; same for
`A` monic depressed of degree `d`, `deg_Z B = N`, `gcd(d,N) = 1`. Consequence at RL's reviewed
scope: no Keller pair has a W16 chart pullback of this normalised shape. Not proved: anything
with a nonconstant leading coefficient; `gcd(d,N) ≥ 2` without divisibility; chart coverage;
JC2. No finite computation here certifies a universal statement; the theorem is certified by
section 1, the runs are controls.

## 10. Reopening condition

Reopen this review only if (i) a pair in the class with `J ∈ C[u]\{0}` and
`Res_Z(A−X,B−Y)` of non-constant leading `u`-coefficient is exhibited (impossible by 2.5
unless 2.5 is wrong — then the isobaric weight of `X, Y` is the place to look), (ii) Theorem
RL's reviewed proof is retracted, or (iii) the candidate text changes at a load-bearing step
(blob `25efb2ff…`). A literature hit giving the same theorem changes the novelty line only.
