# Adjudication: Helali's exact exclusion of the (72,108) frontier

**Date:** 2026-07-25. **Scope:** read-only audit of an external result. New files
only (`HELALI_ADJUDICATION.md`, `helali_adjudication_check.py`). No existing file
in this repo was edited; nothing was pushed anywhere.

**Subject.** Billel Helali, *Exact Computer-Assisted Exclusion of the (72,108)
Frontier in the Two-Dimensional Jacobian Problem*, repo commit
**`c530fe44e5f53b17840110931803e7c7c5a24cde`** (2026-07-21),
**doi:10.5281/zenodo.21479814**, release bundle
`jc2_72_108_exact_replay_v1.0.1.zip`
(`sha256 232204bdb598cc2ea0368e154c8573e18bbfdc69fa631c8878de4b884b38bb18`).

**Our side.** `d2_plane_72_108` at commit
**`ccf26d59c2f663bc20a06a36ba42e2fc9c89545c`** (the task named `d2ceb1f`; the
tree had advanced by one commit, `ccf26d5`, when this audit ran).

---

## 0. VERDICT — **SUBSUMES**

**His Case 1 covers our `sub1`, and his Case 2 covers our `sub2`. His reduction
is sound, it is complete in the sense our ledger needs, and we should adopt it.**

Every step of his Case-1 chain is one of: a linear solve over a *field*, a
division by a nonzero rational *integer*, an exhaustive factorization split, an
invertible affine change of variable, or an explicitly cased `h = 0` / `h != 0`
split. There is no point in the chain at which a stratum, a component, or a
degeneration can be silently dropped. I checked each of those steps
individually and re-verified all four of his exact certificates with arithmetic
I wrote myself.

**The 13-vs-7275 tension dissolves and is not evidence against him.** His 13
equations are what survives *complete, lossless* elimination of the bracket
layers `z⁴` down to `z^{-3}` — every band pair at every one of those layers,
nothing dropped — leaving 6 parameters over a **zero-dimensional degree-35**
first block. (He does not impose layers `z^{-4}` and below at all; that only
makes his claim harder to prove, never weaker.) Our 7275 are *valuation/degree strata* of a different parametrization,
produced by a filter that is explicitly an over-approximation of the solution
set (`CASCADE_ENGINE_REPORT.md:66-69`) and that never resolves the continuous
coefficients inside a stratum (each surviving state still carries 66 spare
scalars, `G4_ROW.md:301`). Alternative **(A)** of the task framing is correct:
7275 is not a competing count of the same thing.

I found **no uncovered state**, and I now believe none exists, for a structural
reason given in §6 rather than for want of looking.

**Two things to hand him, both presentational, neither affecting the result:**
a display bug in the paper's equations (J1) and (J0) (§7.1) and a stale section
in the bundled internal report (§7.2). His *code* is right in both cases.

**One thing we can give him:** his own open issue #1 — "verify the Proposition
4.3 transcription bridge", which he calls his main remaining risk — is
**discharged on the transcription half**, machine-checked against the arXiv
source in `helali_adjudication_check.py` (T1). See §8.

---

## 1. What I actually ran

Everything below is reproducible; see §9.

| # | check | result |
|---|---|---|
| R1 | His full replay `verify_all.sh`, on Windows/native CPython **3.10.6** with a freshly installed `gmpy2 2.3.1` — a different OS, Python (his reference used 3.14), and library build from his Apple-Silicon run | **`JC2_72_108_EXACT_REPLAY_PASS`** |
| R2 | Deleted `case1_checkpoint.pkl` and **regenerated the whole Case-1 band descent from scratch** (`case1_descent_checkpoint.py`) | checkpoint **byte-for-byte identical** (`sha256 2dcf13d9…0240ba`); all 13 residual equations identical line-for-line |
| R3 | **Independently re-derived** the 6 first-block residual generators from `J4` in my own script (`fb_gen.py`), verifying every elimination pivot | identical to his `firstblock_Q_exact.sing` ideal, all 11 pivots are the integers 1,3,5,…,21 |
| R4 | **Independently recomputed** the first-block Gröbner basis over **Q** (`modStd(I,1)` — Singular's *exact* modular standard basis — then `fglm`), which he never reported dimension data for | **`DIM=0`, `VDIM=35`**, lex basis **byte-identical** to his `L[1]…L[6]` |
| R5 | Checkpoint audit: 13 equations, `s`-split exhaustiveness, `S != 0`, `E6 − λE2 = S·L²`, the discarded equations | all pass (`helali_adjudication_check.py` T6–T8) |
| R6 | **Independent replay of the hard 89 MB identity** `h = ΣT_iE_i`, written on `python-flint` doing straight polynomial arithmetic in `L[h,u1,u2]` — *not* his `gmpy2` 2010×1925 scalar-row path | 385 multiplier terms parsed, **13,410 `L`-products**, residual is exactly the monomial `h` |
| R7 | Independent replay of the three unit certificates (Case 2, and `h=0` on both branches), again on my own `flint` arithmetic | all three give exactly `1` |
| R8 | Transcription bridge against `paper_src/2204.14178.tex` | all four corner sets match character-for-character; `L^{(1)} = K[x,x^{-1},y]` confirmed |

`helali_adjudication_check.py` bundles R3, R5, R6, R7, R8 plus the band and
layer-completeness census: **46 checks, 0 failures.**

---

## 2. PROVED / CHECKED / INFERRED

### PROVED (mathematical argument, verified here, not machine-dependent)

- **P1. The normalization `a_1 = a_8 = c_8 = 1` is a genuine WLOG.** Under
  `P̃ = ρP(λx,μy)`, `Q̃ = σQ(λx,μy)` the bracket scales by `ρσλ³μ`, so `σ`
  restores `[P̃,Q̃] = x²`; the three vertex coefficients transform by the
  monomial matrix with rows `(ρ,λ,μ)`-exponents `(1,1,0)`, `(1,8,14)`,
  `(1,8,16)`, whose determinant is **14 ≠ 0**. Over an algebraically closed
  field a monomial map with nonzero exponent determinant is surjective on
  `(K*)³`, so `(a_1,a_8,c_8)` can be moved to `(1,1,1)`. The scaling preserves
  the Newton polygons exactly. `helali_adjudication_check.py` T4.
- **P2. The `J4` elimination is division-free.** Solving the eleven `D`
  coefficients triangularly divides only by the *integers* `2m−3` for
  `m = 2..12`, i.e. `1,3,5,…,21`. Hence
  `J4 ⟺ {d_m = f_m(a)} ∧ {res = 0}` with **no component lost**, `res` being 6
  honest polynomials in `a_2..a_7`. T5.
- **P3. Every layer he uses is complete.** In `t = xy²`, `z = y^{-1}` a
  monomial `x^i y^j` is `t^i z^{2i−j}`, and layer `k` of `[P,Q]` collects every
  band pair `(i,j)` with `i+j−1 = k`. At layer `k ≤ 1` exactly two bands are
  new — `P_{k−2}` and `Q_{k−1}` — and both appear as *unknown columns* in
  `case1_descent_checkpoint.py:38-57`; every other pair is already solved. T3
  enumerates all pairs for `k = 4,3,2,1,0,−1,−2,−3` and finds none missing.
- **P4. Using only layers `4 … −3` is sound.** Layers `−4 … −21` are simply
  not imposed. Dropping necessary conditions enlarges the solution set, so an
  exclusion proved on the subset is *a fortiori* valid. Likewise he never
  imposes the vertex-nonvanishing conditions at `(0,8)`, `(0,12)`, `(12,21)`,
  `(12,24)`, and he discards the (bracket-irrelevant) constant terms of `C` and
  `G`: all relaxations, all in the safe direction.
- **P5. The `s = ±c` split is exhaustive.** The first compatibility equation
  `q0` depends on `s` **alone**, has `s`-degree 4, and equals
  `κ(s²−c²)²` exactly with `κ ≠ 0` and `c² ≠ 0`. So the zero set of `q0` in `s`
  is exactly `{c, −c}` — **there is no `c = 0` component to drop**, and the
  `c ≠ 0` claim in his paper is a consequence, not an assumption. T7.
- **P6. `S ≠ 0` is established, not assumed.** `S` is read off as the `r²`
  coefficient of `E6 − λE2` and the identity `E6 − λE2 = S·L²` with
  `L = r + αh + βu_2 + γ` is *checked exactly* — it is an `assert` on the
  execution path of `case1_cascade_machine.py`, which `verify_all.sh` runs. `K`
  is a field, so `S·L² = 0 ⟺ L = 0`, eliminating `r` with **no division by a
  variable expression**. T8c/T8d.
- **P7. Nothing is lost when he trims 13 equations to 7.** After the `r`
  substitution, four of the thirteen vanish identically and the two live ones
  he drops (indices 6 and 12) are exact `K`-scalar multiples of a kept one
  (`13/9` resp. `4/9` on branch 1; `−13/9` resp. `4/9` on branch 2). T8e.
- **P8. The only division by a variable in the whole pipeline is `u_3 = N/h`,
  and `h = 0` is covered separately.** `derive_hne0.py:41-48` homogenizes by
  `h^d` and strips a common `h^{m}`, which is valid on `h ≠ 0`; the `h = 0`
  locus is excluded by its own pre-division unit certificate built from the
  seven equations *before* that division. This is exactly the place where a
  reduction of this shape usually leaks, and he plugged it.
- **P9. The branch involution is a legitimate transport.** `φ: h↦h,
  u_1↦−u_1, u_2↦−u_2` is a ring automorphism; the branch-2 system is checked to
  be `s_i·φ(E_i^{(1)})` term-by-term, so `T'_i = s_iφ(T_i)` gives
  `ΣT'_iE_i^{(2)} = φ(h) = h`. `verify_hne0_branch_symmetry.py:330-334`.

### CHECKED (machine-verified here, exactly, in characteristic zero)

- **C1.** `JC2_72_108_EXACT_REPLAY_PASS` on an independent platform (R1).
- **C2.** Byte-identical regeneration of the Case-1 descent checkpoint (R2).
- **C3.** First block is **zero-dimensional of degree exactly 35** over Q, lex
  basis byte-identical to his (R4). This is the check that closes coverage of
  the first block: combined with his own verification that the 35 conjugate
  points satisfy all six residuals, `V(res) = V(H, five linear relations)`, so
  `K = Q[u]/(H)` is the **entire** first-block solution field.
- **C4.** `1 = ΣT_iR_i` for Case 2 over `K`, replayed on my own arithmetic.
- **C5.** `1 = ΣA_iE_i|_{h=0}` on both branches over `K`, ditto, and the seven
  generators regenerate from the descent.
- **C6.** `h = ΣT_iE_i` over `L = Q[w]/(w⁵−w⁴+3w³+3w²+26)`, replayed by direct
  polynomial multiplication (13,410 `L`-products), residual exactly `h`.
- **C7.** GGHV Prop 4.3 transcription: exact, all four corner sets.

### INFERRED (believed, resting on something not re-derived here)

- **I1.** GGHV Proposition 4.3 is *exhaustive* — i.e. its own proof is correct.
  Neither program has audited that. It is the shared conditionality and he
  states it correctly.
- **I2.** Singular's `modStd(I,1)` / `fglm` are correct. I ran them on input I
  generated myself and got byte-identical output to his, and `modStd`'s
  `exactness = 1` default is documented as computing a standard basis "for
  sure", but this is still one CAS and one algorithm family. A plain Buchberger
  `std` over Q on the same ideal was launched as a further hedge and **timed
  out** (`EXIT=124` at 50 minutes — a timeout, never a verdict); see §9.1. This
  is the single largest remaining exposure in the whole audit, and it is small.
- **I3.** `python-flint`/FLINT rational arithmetic is correct. My replays and
  his `gmpy2` replay agree, and they use different libraries for the big
  integers, which is decent independent evidence.
- **I4.** The `nfmodStd` "UNIT" outputs quoted in his bundled
