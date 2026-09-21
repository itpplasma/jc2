# Theorem M: any singular configuration of total jet weight D has universal group Z, for every p and every position of the points, as soon as s >= r + D; hence a nonabelian irreducible polynomial curve has singularity weight D > s - r

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR (Lagrange interpolation plus the exact criterion of note 34, Lemma S, Hattori, Lemma L); consistency check `sage/theorem_m_check.sage`. Not Luna-reviewed. Consumer: PLAN item 1 (higher/multiple nonordinary intrinsic geometry): a uniform coverage statement for arbitrary configurations, complementary to the sharp roots-of-unity theorems (notes 27, 28, 34, 35) which need joint strata.

## 1. Statement

Fix `p` monic of degree `r` and a singular configuration given by homogeneous linear jet conditions on `q` at finitely many points `xi_a` (each condition involves `q^(i)(xi_a)`, `i <= K_a`, at one or several of the points; cross-point conditions such as `q(xi_1) = q(xi_2)` or the tacnode condition are allowed, with `K_a` the highest derivative order used at `xi_a`; jet conditions at infinity of note 35 are not included here). Put

    D := sum_a (K_a + 1)     (the total vanishing weight),

and let `L` be the affine space of monic degree-`s` polynomials `q` satisfying the conditions (assumed nonempty), `L_0` its direction space.

**Theorem M.** If `s >= r + D`, then `pi_1(Y_L) = Z`, for every `p` and every choice of the points. Consequently (Lemma L, generic direction; coprime `(r, s)` so no non-birational members) every irreducible polynomial curve of coprime type `(r, s)` whose affine singularities are exactly this configuration plus ordinary nodes has complement group `Z`.

Proof. Let `h := prod_a (xi - xi_a)^(K_a + 1)`, `deg h = D`, and `I := h . Poly_(<= s - 1 - D)`. Every `m in I` vanishes to order `>= K_a + 1` at each `xi_a`, so all jet conditions (including cross-point ones) hold for `m` and `I subset L_0`. For `u_0` such that `p - u_0` is squarefree with roots `xi_1, ..., xi_r` avoiding the `xi_a` (all but finitely many `u_0`), the evaluation `ev : I -> C^r`, `m -> (m(xi_j))_j`, is `diag(h(xi_j))` composed with the evaluation of `Poly_(<= s-1-D)` at `r` distinct points, which is surjective by Lagrange interpolation when `s - 1 - D >= r - 1`. Hence `ev(L_0) = C^r`, so on every triple of roots the evaluation vectors of `L` span `C^3`, the exact criterion of note 34 holds, and a general-position line slice exists; Lemma S and Hattori give `pi_1(Y_L) = Z`. QED.

## 2. Consequences

1. **Necessary condition for nonabelian complements.** If an irreducible coprime polynomial curve `h` has nonabelian complement, then its singular configuration (all non-nodal points, with their jet weights) satisfies `D > s - r`. Check against every known nonabelian case (`theorem_m_check.sage`): cuspidal cubic `D = 2 > 1`; graph duals `D = 2(r-1) > 1`; `E_6` + cusp `(4,5)` `D = 5 > 1`; `(t^3, t^5)` `D = 5 > 2`; no known nonabelian case violates it, and no certificate case is misclassified (the bound is only sufficient: `E_6 (4,5)` has `D = 3 > 1` yet is `Z` by its certificate).
2. **Multiple higher singularities.** Any number of `E_6` points (`K = 2` each), `A_4` points (`K = 3`), tacnodes (two points, `K = 1` each), triple points (three points, `K = 0`), flexes-turned-cusps (`K = 1`) in any positions: abelian complement whenever `s >= r + D`. For example two `E_6` points on type `(5, 11)` (`D = 6`), or one `E_6` and one tacnode on `(4, 11)` (`D = 7`). This is the uniform statement PLAN item 1 asks for, in the interpolation range; below the range the joint-stratum certificates (notes 29, 34, 35) and, for the rigid configurations, the C-lane source arguments apply.
3. **Relation to Nori.** For `c` ordinary cusps `D = 2c`, and `s >= r + 2c` is essentially Nori's `4c < r + s - 1` (C/02 scope): Theorem M is the "enough freedom" mechanism behind that inequality, with jets of arbitrary type in place of cusps, and no resolution cost is computed.
4. **Sharpening.** In a joint stratum the positions and `p` vary, adding directions to `L_0` beyond `I`; this is how notes 27-28 reach all `d >= 2` for maximal cusps although Theorem M alone needs `d >= 2r - 2` there. A joint version of Theorem M (interpolation in the position parameters) should lower the bound for multi-point configurations similarly; not done here.

## 3. Where the irreducible sector stands after notes 25-36

Abelian at author scope: ordinary members of all cusp cells except graph duals (28); generic-infinity and all but the deepest special-infinity levels for `m' > 1` (30, 35, with C/145-146); every configuration with `s >= r + D` (36); single-point configurations for `s >= r + K + 1` (34); sampled tacnode/triple/`A_4`/`E_6` strata (29). Nonabelian or open: configurations with `D > s - r` that are rigid in the sense of note 34 section 2, containing the graph duals and their degenerations (closed by C/84-85, C/129-139 at reviewed scope), the quasi-homogeneous curves (link-excluded), and whatever else is rigid, which is now a finite linear-algebra question per `(r, s)`: enumerate configurations with `D > s - r` and test the exact criterion.
