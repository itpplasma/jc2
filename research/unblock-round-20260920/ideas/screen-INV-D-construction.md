# Hostile screen — family INV-D-construction (8 proposals)

Screener: hostile screener slot, 20 September 2026. Repository `/home/ert/proj/jc2` read only; nothing was edited. Notation from `00-framework.md`. Verdicts: EXECUTE (4),
MERGE (2), PARK (2), KILL (0).

Ledger greps re-run by me (`grep -c -i`, route-ledger.md / proof-graph.yaml): key polynomial, valuation at infinity, Favre, Jonsson 0/0; Alexander, Fox calculus, Smith
normal 0/0; structure constant, binary cubic 0/0; Frobenius, Lang-Weil 0/0; domrina 0/0; Reidemeister 1/5; orevkov 1/2; Auslander 1/1; escape 1/11; dicritical 5/8;
kulikov 5/9.

The inventor's ledger-check counts reproduce. Three blocked inferences the inventor did not cite bear on this family, quoted verbatim from `docs/proof-graph.yaml`:

- `ker_pi_1_2_delta_z_not`: "ker(pi_1(A^2-Delta)->Z) is not the quotient obtained by killing the selected meridian. Conflating the infinite cyclic cover with the filled-
  selected complement changes the group and invalidates the producer."
- `actual_monodromy_representation_does_not_factor_through`: "The actual monodromy representation does not factor through the quotient obtained by setting the selected
  meridian to one; use the infinite-cyclic kernel."
- `target_curve_permutation_control_never_polynomial_keller`: "A target-curve or permutation control is never a polynomial Keller counterexample."

Every group-theoretic packet in this family must quote all three and stay clear of them.

## 1 — Missing divisors as divisorial valuations at infinity — **EXECUTE (narrowed)**

I checked the proofs. (i) is correct but is a restatement: `Spec B subset Y` open with divisorial complement and `Y` normal give `Cbar = O_Y(Y) = B cap (cap_j {v_j >=
0})`. Note the inclusion runs `Cbar subseteq B`, not `B subseteq Cbar`; the inventor's displayed set is right, the phrase "build `Cbar` as a bounded-growth ring" must not
be read as growth inside `Cbar`. (ii) is correct and is the sharpest item here: `P,Q in A subseteq Cbar` give `v_j >= 0`; `E_j -> h_i` finite and `deg_P(h_i) = m'_i r >=
1` (Chau, needs `J` constant) make `P|_{E_j}` nonconstant, so `v_j(P) = 0` exactly, and likewise for `Q`. The toric corollary is correct: for a monomial `v` with `v(x) =
-a`, `v(y) = -b`, `a,b > 0`, the top weighted-homogeneous part of a nonconstant `f` is nonzero, so `v(f) = -deg_{a,b}(f) < 0`, contradicting `v(P) = 0`.

**What I cut.** The "decisive test" as written — a bounded-degree linear/quadratic search for a Keller pair inside `R_v` — is vacuous. Heitmann forces `K = gcd(deg P, deg
Q) >= 16` for a counterexample, so a search in `deg <= 8` can only return automorphisms and shears, which are already controls. A null result there is not evidence. The
search must be dropped or replaced by an argument valid for all degrees.

**What survives.** The exclusion is real but narrow (nobody was proposing toric `E_j`); the reusable output is the value data, not the exclusion. `v_j(P) = v_j(Q) = 0`
plus the residue degrees `f_j m'_i r`, `f_j m'_i s` is an exact control that INV-D-construction-8 wants to consume and that the A0 divisorial lane can reuse. Respect
`inequality_z_e_z_1_applies_divisors` ("not asserted for affine dicritical boundary divisors").

**Execution task (<=12 lines).**
1. Prove (i) and (ii) in full, with the inclusion direction `Cbar subseteq B` stated explicitly.
2. Prove the toric corollary; state it as "no `E_j` is monomial in any fixed coordinate system with both weights negative", and say honestly what it does not exclude.
3. Compute, for a depth-1 divisorial `v` at infinity with key polynomial `g = y^q - c x^p` and `v(g) = -w`, the exact set of `(v(x), v(y), w)` admitting `f` with `v(f) =
   0` and `f` nonconstant; tabulate against `(r,s)` via `deg(P|_{E_j}) = f_j m'_i r`.
4. Controls: `(x,y)` and the shear (every valuation at infinity is admissible, `mu = 1`, no `E_j`); `F_2 = (x, xy^2 + y)` non-Keller, where `Y = Spec C[u,v,z]/(z^2 + z -
   uv)`, `E = {u = 0, z = -1}` and `v_E(P) = 1 > 0` with `P|_E` constant — the exact failure of (ii) without Chau (negative control); mutation control: drop Chau's `m'_i
   r >= 1` and check (ii) fails.
5. Output: packet with the two proofs, the corollary, the `(v(x),v(y),w)` table with pasted script output, and an explicit "no bounded-degree search was run and none
   would be informative" note.
6. Consumers: INV-D-construction-8 step 1; the A0 divisorial-frames lane.

## 2 — Kulikov surface as passport realizer — **MERGE into S01-E1-identity**

The load-bearing item is not the Kulikov realizer, it is the correction to (E1). The inventor is right that the framework's (E1) silently assumes `chi(h_i^nu) = 1` and
`chi(X) = 1`; the general form `sum_{p in Sp}(mu - n_p) = (mu - chi(X)) - sum_i m_i (chi_i - beta_i)` with `chi_i = chi(h_i^nu)` is what the three hand controls and the
recorded mutation control (forcing `chi_i = 1` on the `C*` component of `F_2` gives `0 = -1`, FAIL) actually support. S01 owns (E1); it must prove the corrected form, not
the framework form, and must carry `chi_i` and `chi(X)` as free symbols so the `A^2`-specific term `mu - chi(X)` is visible. That is the merge.

The realizer conjecture itself is weaker than advertised. The ledger entry at line 2368 already records packet 07 as reviewed and explicitly "remains a negative control:
trace survival, source-faithful transfer from an actual target cycle and arbitrary-source coverage are open". Also `mu = 3` is already excluded for `A^2` sources by
Orevkov, so a `mu = 3` realizer demarcates nothing that Orevkov has not already settled; the demarcation only becomes informative at a `mu` that is open. Merged, with the
realizer extraction deferred to whoever needs `chi(X_K)` numerically.

## 3 — Integral torsion of `H_1` of the cover by Fox calculus — **EXECUTE (best in family)**

I verified the foundation. For a curve `D subset A^2` with `c` irreducible components, `H_1(A^2 \ D; Z) = Z^c`, free, generated by meridians (Alexander duality in `C^2`).
With `X \ Sigma -> T \ S_F` finite etale of degree `mu` (etaleness, non-contraction so `Sigma` is a curve), `H = rho^{-1}(Stab 1) = pi_1(X \ Sigma)` and therefore
`H^{ab}` is torsion-free of rank `c = #components(Sigma)`. Any pair `(G, rho)` whose `H^{ab}` has torsion, or whose rank misses the passport's `c`, is excluded. This is
an honest exclusion functional on passports, not a detector: its output is "this `(S_F, rho)` is impossible", never "the map is an automorphism".

Why it is not blocked. The three blocked inferences above all punish *guessed* generators and *quotients obtained by killing a meridian*. Reidemeister-Schreier on
`rho^{-1}(Stab 1)` guesses nothing and takes no quotient; `do_not_assume_that_whole_cyclic_kernel` is precisely the warning that mechanical RS answers. Ledger line 222
(nodal cubic excluded as sole branch component) and line 3352 (`q^2 = p(p-1)^2` complement is `Z`) are the crude Euler/transitivity version of this test; the integral
refinement has 0 hits.

Known limitation to state in the packet: `pi_1(A^2 \ S_F)` is not known for an unknown `S_F`, so the test is a filter on *candidate* `S_F` with closed-form groups, not a
universal theorem. Torsion-freeness is necessary, not sufficient.

**Execution task (<=12 lines).**
1. Prove `H^{ab} = H_1(A^2 \ Sigma; Z) = Z^c` and record the two Keller inputs used (etaleness; non-contraction).
2. Fix the candidate list: `S_F = {x^a = y^b}`, `gcd(a,b)=1`, `G = <u,v | u^a = v^b>`; the cusp `B_3 = <a,b | aba = bab>`; the nodal cubic, `G = Z`; and one reducible
   two-component case.
3. For every transitive `rho: G -> S_mu`, `mu <= 6`, with meridian supports respecting `sum_i m_i <= mu - 1` at (E2)'s recorded scope: Reidemeister- Schreier for `H`;
   Fox-derivative Alexander matrix of the relators; `sympy.matrices.normalforms.smith_normal_form` over `Z`.
4. Report rank and torsion per `(G, rho)`; list the excluded pairs.
5. Controls: `(x, y^2)` -> `Sigma` has 1 component, `H^{ab} = Z`; `(x, y^3 + xy)` -> 2 components, `Z^2`; positive control `mu = 1` (`rho` trivial, `H = G`); mutation
   control: a deliberately wrong `rho` (not transitive) must be rejected by the transitivity filter, and a metacyclic quotient of `B_3` must show the expected torsion
   witness.
6. Output: packet plus script with exact command and pasted output; every entry labelled EXACT-COMPUTATION.
7. Must quote `ker_pi_1_2_delta_z_not`, `actual_monodromy_representation_does_not_factor_through` and `target_curve_permutation_control_never_polynomial_keller`, and
   state that no permutation control is a polynomial Keller counterexample.

## 4 — `mu = 5, 6` in the Orevkov/Domrina style — **MERGE into S04-passport-enumeration**

Not a detector, and the group enumeration is genuinely finite. But the claim "the list is empty or very short, minutes with sympy" is not supported. The finite part
(transitive subgroups of `S_5`, `S_6`; class tuples with transitive normal closure; the (E1) Diophantine relation) is exactly what S04 already owns for small `mu`. The
part that would turn a survivor list into a *sector exclusion* is the geometric realizability layer — Orevkov 1987 for `mu = 3` and DO98-T1 for `mu = 4` (the latter only
under the one-dicritical-component restriction, with general `mu = 4` deferred to a companion paper the repository does not hold, per `docs/literature.md` line 67). That
layer is a paper, not a script. So the honest deliverable is a survivor table, i.e. a narrowing of the passport enumeration, which is S04's output format.

Merged. S04 should absorb: the transitive-subgroup layer for `mu = 5, 6`; Jordan's theorems as filters; the corrected (E1) from the merge of idea 2; and the REFUTED trap
recorded verbatim so it is not re-derived — "the supports of the `k` meridians must cover all `mu` sheets, hence `mu <= sum m_i <= mu - 1`" is refuted, because `G` is
normally generated by meridians and the generators are the conjugates `g m_i g^{-1}` whose supports are translates (ledger lines 234-236; blocked inference
`nonabelianity_support_budget_alone_do_not_contradict`, "the `S_(2e)` control realizes them abstractly").

## 5 — Bezout budget at the common point at infinity — **PARK**

The stated implication runs backwards. If the shared Puiseux slope forces `I_O` to absorb almost the whole Bezout number, the affine intersection budget `deg h_i · deg
h_j - I_O` is SMALL, so the components are close to disjoint in `A^2`, so the `beta_i` are small — which is exactly consistent with all `beta_i = 0`. Putting `beta_i = 0`
into the corrected (E1) gives `sum_i m_i = (mu - 1) - sum_p (mu - n_p) <= mu - 1`, i.e. (E2), with no contradiction. So a small affine budget does not force `beta_i >=
1`; nothing in the proposal closes that gap.

It is also uncomfortably close to `chau_polynomial_parametrizations_common_point_at_infinity`: "Chau polynomial parametrizations, a common point at infinity, projective
Bezout, and the target conductor formula alone do not exclude another component through the node; the explicit `d_0, d_c` control saturates all those counts." The
consumer differs, but the inputs are exactly the four named there.

**Reopen condition.** Reopen only when a written derivation exhibits an explicit inequality of the form `sum_p (mu - n_p) >= 1` (or `sum_i m_i beta_i >= 1`) whose inputs
are the affine budget plus something the `d_0, d_c` control does not saturate, on a corrected (E1) that S01 has proved. A tabulation of `deg·deg - I_O` alone does not
reopen it.

## 6 — `A^1` fibre components carry no escape — **EXECUTE (cheap)**

The core claim is correct and short. `C` a component of `P = c` is smooth (`dP` nowhere zero); `Q|_C` is unramified (`dP wedge dQ` nowhere zero). If `C ~= A^1` with
coordinate `t` then `Q|_C = q(t)` with `q'` nowhere zero, so `q'` is a nonzero constant and `deg q = 1`. Then `E_C = 0` directly, without (FIB): the single puncture of
`A^1` is a pole of `Q`, so there is no puncture with `Q` finite. This matters — the inventor routed `E_C = 0` through the unreviewed (FIB), and it does not need it.

What is genuinely new versus the repository: ledger ~3755 (packet 187, irreducible-fiber genus filter, reviewed) reaches "degree one" in the genus- zero case, but only
after importing Kaliman irreducibility and a finite-nonvertical-direction choice, via a Picard/differential argument. The statement here needs neither import and applies
componentwise to reducible fibres. The execution must say plainly whether it subsumes or merely re- proves the genus-zero half of 187.

What is NOT free: the corollary `mu = chi(F_{c_0}) = a` for a fibre that is a disjoint union of `a` lines uses (ESC), which is unreviewed and owned by S02/S05. State it
as CONJECTURE conditional on (ESC).

**Execution task (<=12 lines).**
1. Write the five-line proof of `C ~= A^1 => d_C = 1 => E_C = 0`, using only `dP != 0` and `dP wedge dQ != 0`; do not route through (FIB).
2. Prove the same for `C` a smooth affine rational curve with one puncture; say explicitly where the argument stops for `n_inf >= 2`.
3. State the `C*` case (`Q|_C = c z^k`, `E_C = k`) as belonging to S12-unit-fibre and do not develop it.
4. State the fibre corollary as CONJECTURE conditional on (ESC), naming S02/S05 as owners of (ESC).
5. Controls: `(x,y)` (every fibre is `A^1`, `E = 0`, `mu = 1`); `(x, y^2)` (negative control, non-Keller, ramified); `C = C*`, `Q = z + 1/z` (mutation control, ramified,
   must be rejected by the unramifiedness test); scan the fibres of `P = x + y^d` and of Briancon's critical-point-free polynomial for `A^1` components and check `E_C =
   0` on each, with pasted output.
6. Compare against packet 187 (`research/.../187-irreducible-fiber-genus-filter/`) and record the verdict subsumes / re-proves / independent.
7. Output: one short packet, EXACT-COMPUTATION for the scans, PROVED-HERE for steps 1-2.

## 7 — `Cbar` from structure constants with discriminant on Chau curves — **PARK**

The PROVED part is already in the repository: ledger ~4159 records the A0 repair "replacing a too-quick `A`-reflexivity assertion with the two- dimensional Cohen-
Macaulay/Auslander-Buchsbaum argument", so freeness of `Cbar` of rank `mu` over `A` is not new. The discriminant statement (`pi` etale off `S_F`, so `disc = const ·
prod_i h_i^{c_i}`) is correct and cheap.

The construction search is the new part (`structure constant`, `binary cubic` -> 0 hits) but it does not scale. Classification of degree-`mu` algebras by a single form
exists for `mu = 2` (a square root), `mu = 3` (Delone-Faddeev / Gan-Gross-Savin binary cubics) and `mu = 4, 5` (Bhargava); there is nothing at `mu >= 6`. `mu = 3` is
already excluded by Orevkov and `mu = 4` partly by DO98-T1, so the method's whole reachable range is either settled or is the same range idea 4/S04 is attacking by
cheaper means. Cost is high, payoff caps out early.

**Reopen condition.** Reopen when S04 (with the merged idea 4) produces a short survivor list at `mu = 4` or `mu = 5` with an explicit `S_F` and explicit `c_i`. At that
point the Bhargava parametrization becomes a decisive realizability test on a finite named list rather than an open-ended moduli search, and the `mu = 2` positive control
(`F_2`: `z^2 + z - uv`, discriminant `1 + 4uv`) is available to validate the pipeline.

## 8 — Frobenius decomposition `x = sum d_{ij}^p P^i Q^j` — **EXECUTE (cheap, literature-gated)**

I checked the proof and it is correct. `J in k^*` gives `Omega_{B/A} = 0`, hence `Der_A(B) = 0`. The derivations `partial_P, partial_Q` exist because the Jacobian matrix
is invertible; `[partial_P, partial_Q]` kills `P` and `Q` so it lies in `Der_A(B) = 0`, hence they commute; `partial_P^p` and `partial_Q^p` are derivations killing `P`
and `Q`, hence zero. Jacobson's correspondence for commuting `p`-nilpotent derivations then makes `B` free of rank `p^2` over `C = ker partial_P cap ker partial_Q`, with
basis `P^i Q^j`; `B^p subseteq C` and `[B : B^p] = p^2` force `C = B^p`. The computations (`det = 1` for Keller pairs at `p = 3, 5`; `det = -y^9` for `(x, y^2)`; `det = 1
- x^9 y^9` for `(x, xy^2 + y)`; `det = 0` for the `J = 0` common-power pair, all matching `det = J^{p^2}`) are consistent.

The honest problem is the consumer, and the inventor says so: the identity holds for counterexamples too, so it cannot detect `mu = 1`, and the transfer from
characteristic `p` back to characteristic `0` is the classical hard step (Tsuchimoto; Adjamagbo-van den Essen; the Dixmier/Jacobian equivalence). Novelty is unresolved.
Because the run cost is low and the literature check is decisive either way, EXECUTE — but gated: if the identity is classical, the packet says so and the family closes
here.

**Execution task (<=12 lines).**
1. Write the proof above in full, naming Jacobson's theorem on commuting `p`-nilpotent derivations and the place where constancy of `J` enters (`Omega_{B/A} = 0`).
2. Prove or refute `det = J^{p^2}` in general, not on instances; if only instances, label EXACT-COMPUTATION.
3. Literature check at theorem-and-hypothesis level, BEFORE any priority claim: Tsuchimoto's char-`p` work, Adjamagbo-van den Essen, and any `p`-basis formulation of the
   Jacobian condition. Record findings in `docs/literature-statements.yaml` format in the packet (repository stays read-only).
4. If classical: say so, record the reference, and stop. The family closes.
5. If not classical: compute `d_{ij}` for a shear of large degree and tabulate `deg d_{ij}` against `p`, `deg P`, `deg Q`, with pasted output.
6. Then, and only then, apply `v_j(P) = v_j(Q) = 0` from idea 1 to the identity and state exactly what relation among residues on `E_j` follows, with the quantifier
   written out.
7. Controls already run stay as the positive/negative/mutation set (`(x,y)`, shear, `(x, y^2)`, `(x, xy^2 + y)`, `J = 0` common-power).
8. Do NOT claim any characteristic-zero consequence; a mod-`p` identity is not a characteristic-zero proof.

## Summary

| idea | verdict | target / condition |
|---|---|---|
| 1 valuations at infinity | EXECUTE (narrowed; bounded search dropped) | - |
| 2 Kulikov realizer | MERGE | S01-E1-identity (the `chi_i` / `chi(X)` correction) |
| 3 Fox-calculus torsion | EXECUTE | - |
| 4 `mu = 5, 6` enumeration | MERGE | S04-passport-enumeration |
| 5 Bezout budget at `O` | PARK | explicit `sum_p (mu - n_p) >= 1` inequality on a proved (E1) |
| 6 `A^1` carries no escape | EXECUTE (cheap) | - |
| 7 structure constants | PARK | short S04 survivor list at `mu = 4` or `5` with explicit `S_F` |
| 8 Frobenius decomposition | EXECUTE (literature-gated) | - |

Nothing in this family closes JC2, and none of the four EXECUTE items is a detector: their outputs are exclusions of named passport classes (1, 3), an escape-budget
constraint (6), and an explicit char-`p` construction (8). No script was run by this screener; every computational claim above is attributed to the inventor's
`inv_d_controls.py` / `inv_d_frobenius.py` output as pasted in `inv-d-controls-output.md`, or is a proof I checked by hand.
