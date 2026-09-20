# Family D (constructions and arithmetic) — 8 proposals

Inventor slot, 20 September 2026. Repository read-only. Notation as in `00-framework.md`. Status labels:
PROVED-HERE / EXACT-COMPUTATION / CONJECTURE / REFUTED. Nothing here closes JC2; nothing here is offered as
a detector. Two scripts were actually run (`inv_d_controls.py`, `inv_d_frobenius.py`, beside this file);
commands and full output are in the last section. Seeds deliberately avoided: passport enumeration as such,
and the unit-fibre `Q|_C = z^d` question (D0/18). Overlaps are named where they occur.

A correction used throughout: the framework's `(E1)` assumes `chi(h_i^nu)=1` and `chi(X)=1`. The source- and
component-general form is `sum_{p in Sp}(mu - n_p) = (mu - chi(X)) - sum_i m_i (chi_i - beta_i)` with `chi_i
= chi(h_i^nu)`. This version passes three controls (last section); the mutation that sets `chi_i=1` for a
`C*` component fails.

## INV-D-construction-1 — Missing divisors as valuations at infinity; build `Cbar` as a bounded-growth ring

**Claim.** PROVED-HERE: for a Keller pair with `mu>=2`, (i) `Cbar = {f in C[x,y] : v_j(f) >= 0, j=1..s}`
where `v_j = ord_{E_j}` is a divisorial valuation of `C(x,y)` centred at infinity; (ii) `v_j(P) = v_j(Q) =
0` for every `j`, with `deg(P|_{E_j}) = f_j m'_i r`, `deg(Q|_{E_j}) = f_j m'_i s`. So every missing divisor
is a common dicritical of both pencils, with the fixed ratio `s/r`. Proof (i): `Spec B subset Y` open with
divisorial complement, `Y` normal. Proof (ii): `P,Q in A subset Cbar` give `v_j>=0`; Chau's `deg_P(h_i)=m'_i
r>=1` plus `E_j -> h_i` finite make `P|_{E_j}` nonconstant, so `v_j(P)=0` exactly. CONJECTURE: the search
below terminates with no Keller pair. **Corollary (PROVED-HERE, exclusion of a passport class).** No `E_j`
is a monomial valuation: for `v(x)=-a, v(y)=-b` with `a,b>0`, `v(f) = -deg_{a,b}(f) < 0` for every
nonconstant `f`, contradicting `v(P)=0`. **Keller input.** Chau's structure theorem for `S_F` (needs `J`
constant), and Zariski/BCW integral closure for `Cbar`. **Not a detector.** Produces an outright exclusion
of toric missing divisors and turns `(r,s,m'_i,f_j)` into the value data of a key-polynomial sequence.

**Decisive test (sympy, today).** For depth-1 valuations with key polynomial `g = y^q - c x^p` and assigned
`v(g) = -w`, generate `R_v` in bounded degree by linear algebra on monomials in `x,y,g`, then solve the
linear/quadratic system for a pair in `R_v` with constant Jacobian. Positive/negative control already run:
for `F_2=(x,xy^2+y)` (non-Keller) `z=xy` is integral with `z^2+z-uv=0`, `Y = Spec C[u,v,z]/(z^2+z-uv)`,
missing divisor `E={u=0,z=-1}`, and there `v_E(P)=1>0` with `P|_E` constant — exactly the failure of (ii)
without Chau.

**Ledger check.** `key polynomial`, `valuation at infinity`, `Favre`, `Jonsson` → 0 hits in `route-ledger.md` and `proof-graph.yaml`. `dicritical` → 5 ledger hits, all the "Dicritical terminality control"
entry (line 3808), which refutes a terminality bridge for arbitrary SNC compactifications, not this
description. Adjacent blocked inference: `inequality_z_e_z_1_applies_divisors` (`a_Z>=e_Z+1` is *not*
asserted for affine dicritical boundary divisors) — respect that scope. **Cost.** medium.

## INV-D-construction-2 — Kulikov surface as a passport *realizer*; isolate the `A^2`-specific term

**Claim.** CONJECTURE: the Kulikov surface (étale, non-finite, degree 3 onto `A^2`, factorial, simply
connected, constant units) realizes every entry of a `mu=3` passport except `chi(X)=1` and the integral
torsion of INV-D-construction-3. If true, no purely numerical passport argument can exclude a
counterexample; the exclusion must consume `chi(X)=1` or the torsion. **Keller input.** Étaleness (finite
covering `X\Sigma -> T\S'`), non-contraction (every component of `Sigma` dominates some `h_i`). **Not a
detector.** Deliverable is a demarcation: which passport constraints are source-free (hence useless alone)
and which are not. That is a constraint on future work, and a budget term `mu - chi(X)`.

**Decisive test.** Extract `chi(X_K)`, `S_F`, `Sigma`, `m_i`, `beta_i`, `Sp`, `n_p` from the reviewed packet
07 (`R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`, Luna 137) and check the general identity above numerically; then
re-check on the three controls already verified by hand in the last section. **Ledger check.** `grep -i
kulikov route-ledger.md` → packet-07 entry (~line 2368): reviewed, "remains a negative control: trace
survival, source-faithful transfer from an actual target cycle and arbitrary-source coverage are open".
Using it as a numerical passport realizer is inside that open area. The Euler node
`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` carries exactly the scope hypotheses (`E_j` disjoint smooth
lines, `h_i^nu = A^1`) that the correction removes. **Cost.** low for the identity, medium for the
extraction.

## INV-D-construction-3 — Integral torsion test: `H_1` of the cover by Fox calculus

**Claim.** PROVED-HERE (elementary): with `G = pi_1(T\S_F)`, `rho: G -> S_mu` transitive, `H = rho^{-1}(Stab
1) = pi_1(X\Sigma)`, the source being `A^2` gives `H^{ab} = H_1(A^2 \ Sigma) = Z^c` with `c` the number of
irreducible components of `Sigma`. So `H^{ab}` is **torsion-free** of a rank the passport predicts. Any
passport whose `(G,rho)` yields torsion in `H^{ab}` is excluded. **Keller input.** Étaleness (to have the
cover); `pi_1(A^2)=1` and `Pic(A^2)=0`; non- contraction so `Sigma` is a curve. **Not a detector.** A
computable exclusion functional on pairs (plane curve, representation). It is the integral refinement of
`(E1)`: Euler characteristics see only `rank H^{ab}`; this sees the torsion, i.e. the Zariski–Libgober
Alexander module of the branch curve.

**Decisive test (sympy, today).** Presentations available in closed form: `x^a=y^b` gives `<u,v | u^a=v^b>`;
the cusp gives `B_3 = <a,b | aba=bab>`; a nodal cubic gives `Z`. For each transitive `rho` with `mu<=6`
respecting `sum_i m_i <= mu-1`: Reidemeister–Schreier for generators of `H`; Fox-derivative Alexander matrix
evaluated through `rho`; `sympy.matrices.normalforms. smith_normal_form` over `Z`. Report rank and torsion;
a metacyclic quotient of `B_3` is the expected first torsion witness. Rank controls: `Sigma` has 1 component
for `(x,y^2)` and 2 for `(x,y^3+xy)` (computed, last section).

**Ledger check.** `Alexander`, `Fox calculus`, `Smith normal` → 0 hits in both files. `Reidemeister` → 1
ledger + 5 graph hits, all in the R25 six-sheet lane, used for a *presentation* of a cyclic kernel, never
for integral homology; blocked inference `do_not_assume_that_whole_cyclic_kernel` warns against guessed
generators, which is why mechanical Reidemeister–Schreier is the right tool. `torsion` hits in the graph are
`target torsion searches are closed by flatness` — `A`-module torsion of `Cbar`, a different object.
**Cost.** medium.

## INV-D-construction-4 — `mu=5` and `mu=6` in the Orevkov/Domrina style

**Claim.** CONJECTURE with a finite decisive enumeration: for `mu=5` the image of `rho` is one of `Z/5, D_5,
F_20, A_5, S_5`, each meridian `rho(m_i)` has non-fixed support `<= m_i` with `sum_i m_i <= mu-1` (`(E2)`,
at its scope), and the list of `(image, meridian classes, k, (m_i,d_i), beta_i, Sp, n_p)` that
simultaneously satisfies the general `(E1)`, Jordan's theorems (a primitive group with a transposition is
`S_5`; with a 3-cycle is `A_5`) and Orevkov's local rigidity (each missing-divisor germ has local complement
group `Z`, `docs/zero-correction- cyclic-germs.md`) is empty or very short. Same for the 16 transitive
subgroups of `S_6`. **Keller input.** Étaleness plus Chau's one-place-at-infinity structure of `S_F` (giving
`chi_i=1`); `(E2)` is a Keller missing-sheet identity. **Not a detector.** It would exclude an entire
`mu`-sector, extending Orevkov 1987 (`mu=3`) and `DO98-T1` (`mu=4`, one dicritical component only). **Trap
already refuted, do not repeat.** "The supports of the `k` meridians must cover all `mu` sheets, hence `mu
<= sum m_i <= mu-1`" is REFUTED: `G` is normally generated by meridians, so the generators are the
*conjugates* `g m_i g^{-1}`, whose supports are translates. Ledger lines 234–236 record the two survivors of
this trap ("Abelian sheet monodromy — EXCLUDED"; "Pure support/conjugacy monodromy closure — REFUTED BY
ABSTRACT CONTROL", the `S_(2e)` family). The enumeration must run over actual groups.

**Decisive test (sympy, today).** `sympy.combinatorics`: enumerate transitive subgroups of `S_5`, `S_6`; for
each, enumerate class tuples whose normal closure is transitive and whose supports respect the budget; solve
the `(E1)` Diophantine relation for `(beta_i, |Sp|, n_p)` with `n_p>=1`, `beta_i>=0`; print the survivor
table. Entirely finite, minutes.

**Ledger check.** `orevkov` → 1 ledger hit (line 2934, the `e_j>N/2` missing- prime comparison); `domrina` →
0 ledger hits, only `literature.md` line 67 and `DO98-T1`, whose caveat is that general `mu=4` is deferred
to a companion paper the repository does not hold. `mu=5`, `mu = 5`, `small mu`, `degree 5` → 0 hits each.
Do not confuse this with blocked inference `old_u_v_4_5_g_9`, which is about *source degrees* `(u,v)=(4,5)`,
not about `mu`. **Cost.** medium.

## INV-D-construction-5 — Bezout budget at the single common point at infinity

**Claim.** CONJECTURE: by Chau all `h_i` are polynomial curves sharing ONE point `O` at infinity with
Puiseux slope `s/r`, so `deg h_i · deg h_j = I_O(h_i,h_j) + sum_{q in A^2} I_q(h_i,h_j)`, and the shared
slope forces `I_O` to absorb almost the whole Bezout number. Consequence to be proved: the affine
intersection budget is so small that `(E1)` in the form `sum_p (mu-n_p) = (mu-1) - sum_i m_i(1-beta_i)`
forces `beta_i >= 1` for at least one `i`, i.e. **at least one component of `S_F` is singular or self-
intersecting in `A^2`**. **Keller input.** Chau (constant `J`) for the degrees and the common point;
étaleness for `(E1)`. **Not a detector.** It forbids a class of passports — "all `h_i` smooth and pairwise
disjoint in `A^2`" — rather than testing invertibility.

**Decisive test (sympy, today).** For `r<s<=8`, `m'<=4`, build the two parametrized curves with generic
coefficients, homogenize, compute `I_O` from the Puiseux contact (resultant minus affine part) and tabulate
`deg·deg − I_O`. Controls: two conics meeting at infinity with distinct tangents (budget large); `(x,y^2)`
with irreducible `S_F` (budget vacuous).

**Ledger check.** Blocked inference `chau_polynomial_parametrizations_common_point_at_infinity`: "Chau
polynomial parametrizations, a common point at infinity, projective Bezout, and the target conductor formula
**alone** do not exclude another component through the node". That blocks the node-transport conclusion.
This idea does not draw it: the consumer is `(E1)`'s `Sp`/`beta_i` entry, not node meeting. Any packet here
must quote that blocked inference and stay clear of it. **Cost.** medium.

## INV-D-construction-6 — `A^1`-components carry no escape

**Claim.** PROVED-HERE: let `C` be a component of a fibre `P=c`. `C` is smooth (`dP` nowhere zero) and
`Q|_C` is unramified (`dP ∧ dQ` nowhere zero). If `C ≅ A^1` then `Q|_C` is a polynomial in the coordinate
with nowhere-vanishing derivative, hence of degree 1, so `d_C = 1` and, by `(FIB)`, `E_C = d_C - chi(C) =
0`. **So all escape lives on components with `chi(C) <= 0`.** Consequence via `(ESC)`: if some fibre `P =
c_0` is a disjoint union of `a` copies of `A^1`, then `E(c_0)=0` and `mu = chi(F_{c_0}) = a`. Corollary
(CONJECTURE to be tested): a counterexample has no fibre that is a disjoint union of fewer than `mu` lines,
and the number of `A^1` components of any fibre is at most `mu`. **Keller input.** `dP` nowhere zero
(smoothness of every fibre component) and `dP ∧ dQ` nowhere zero (`Q|_C` unramified) — the two named Keller
facts. **Not a detector.** It removes `A^1` components from the escape budget, which is a hard constraint on
the fibre half of the passport, and turns any fibre structure theorem for `P` into a bound on `mu`.
**Relation to the taken seed.** The companion case `C ≅ C*` — where the same argument forces `Q|_C` to be
exactly a monomial `c z^k`, `d_C=k`, `E_C=k` — is the unit- fibre/D0-18 seed and is left to its owner. The
`A^1` case is not.

**Decisive test (sympy, today).** Verify `(FIB)` on explicit pairs: `C = A^1`, `Q=t` gives `1 = 1 + 0`; `C =
C*`, `Q = z^k` gives `k = 0 + k` (puncture at 0 with `e=k`, pole at ∞); `C = C*`, `Q = z + 1/z` is ramified,
so it is a negative control and must be rejected by the unramifiedness test. Then scan the fibres of
Briançon's critical-point-free polynomial and of `P = x + y^d` for `A^1` components and check `E_C = 0` on
each.

**Ledger check.** `grep -i "unit"` → 56 ledger hits, all in the D0 unit-power / nonmonic-valuation lanes;
the D0 entry (ledger ~1978) is about a nonconstant unit `z` on an irreducible fibre with `Q|_C = z^d`, i.e.
the `C*`-type case, and explicitly states "global-plane and fibrewise monodromy remain distinct". The `A^1`
statement above is not in that entry, and `grep -i "escape"` returns no ledger entry attaching escape
multiplicity to component type. **Cost.** low.

## INV-D-construction-7 — Build `Cbar` from structure constants with discriminant supported on Chau curves

**Claim.** PROVED-HERE (assembling known repository inputs): `Cbar` is a normal surface ring finite over the
regular 2-dimensional `A = C[P,Q]`, hence Cohen–Macaulay, hence **free of rank `mu`** (Auslander–Buchsbaum);
and since every `E_j` maps into `S_F`, `pi` is étale over `T \ S_F`, so the discriminant of the free
`A`-algebra `Cbar` is supported on `S_F`: `disc = const · prod_i h_i^{c_i}`. CONJECTURE: for small `mu` the
moduli of such algebras with `h_i` a Chau curve is empty or explicitly parametrizable. **Keller input.**
Étaleness outside `S_F`; Zariski's open-immersion theorem for `Spec B subset Y`; Chau for the shape of
`h_i`. **Not a detector.** It is a *construction*: one writes the multiplication table of `Cbar` in a free
basis `1,e_2,..,e_mu` over `C[P,Q]` and imposes (a) associativity, (b) `disc = prod h_i^{c_i}`, (c) the
existence of `s` divisors whose removal leaves a polynomial ring. Any solution is a candidate; the absence
of solutions for a given `(mu, S_F)` excludes that passport. **Decisive test (sympy, today).** `mu=2`: `Cbar
= A[z]/(z^2 - d(P,Q))` with `d = prod h_i^{c_i}`; decide when `Y` minus a divisor is `A^2`. `mu=3`: cubic
algebras over `A` are classified by a binary cubic form (Gan–Gross–Savin / Delone–Faddeev), so the whole
search is a Groebner computation on the four coefficients of a binary cubic over `C[P,Q]` with prescribed
discriminant. Positive control: the F_2 control reproduces `z^2+z-uv`, discriminant `1+4uv`.

**Ledger check.** `structure constant`, `free A-module` → 0 hits. Freeness itself is already used: ledger
line ~4159 records the A0 repair "replacing a too-quick A-reflexivity assertion with the two- dimensional
Cohen–Macaulay/ Auslander–Buchsbaum argument", and the A0 trace-image entry uses miracle flatness and
Quillen–Suslin. So (a) is not new; the *binary-cubic-form construction search* is. `discriminant` → 14
ledger hits, all in the RNS/ resultant lanes, none building `Cbar` from structure constants. **Cost.** high.

## INV-D-construction-8 (unrestricted invention) — Frobenius decomposition `x = sum d_{ij}^p P^i Q^j`

**Claim.** PROVED-HERE and EXACT-COMPUTATION. Let `k` have characteristic `p`, `B = k[x,y]`, `P,Q in B`.
Then the `p^2` elements `P^i Q^j`, `0 <= i,j < p`, form a basis of `B` as a free module over `B^p =
k[x^p,y^p]` **iff** `J(P,Q) in k^*`. Proof of the "if": `J=1` gives `Omega_{B/A}=0`, so `B/A` is étale, so
`Der_A(B)=0`; the commuting derivations `∂_P, ∂_Q` (defined by `∂_P(P)=1, ∂_P(Q)=0` etc.) then satisfy
`∂_P^p = ∂_Q^p = 0` because `∂_P^p, ∂_Q^p` are `A`-linear derivations; `B` is therefore free of rank `p^2`
over `ker∂_P ∩ ker∂_Q` with basis `P^iQ^j`, and that kernel contains `B^p` with `[B:B^p] = p^2`, so it
equals `B^p`. The transition determinant was computed and equals `J^{p^2}` on every instance tried. Over the
prime field this reads `x = sum_{i,j<p} d_{ij}^p P^i Q^j` with `d_{ij} in F_p[x,y]` — an explicit "mod `p`
inverse" of a Keller map, counterexample or not. **Keller input.** Constancy of `J` exactly, through
`Omega_{B/A}=0`. **Not a detector.** It holds for counterexamples too, so it cannot detect `mu=1`. Its use
is constructive: the `d_{ij}` are new passport data. The first consumer to test: apply `v_j`
(INV-D-construction-1, `v_j(P)=v_j(Q)=0`) to the identity. The minimal- valuation terms must cancel, forcing
an algebraic relation `sum c_{ij} bar P^i bar Q^j = 0` among the residues on `E_j`, which are one-variable
polynomials of degrees `f_j m'_i r` and `f_j m'_i s`; degree collisions `ir+js = i'r+j's` then constrain
`(r,s,f_j,m'_i)` modulo `p`. **Decisive test.** Already run for `p=3,5` (last section): Keller pairs give
`det = 1`; `(x,y^2)` gives `-y^9`; `(x,xy^2+y)` gives `1-x^9y^9`; the `J=0` common-power pair gives `0`.
Next step: compute the `d_{ij}` for a shear of large degree and tabulate `deg d_{ij}` against `p`, `deg P`,
`deg Q`.

**Ledger check.** `Frobenius`, `Chebotarev`, `Lang-Weil`, `mod p`, `point count` → 0 hits in `route-ledger.md`; `characteristic p` → 1 ledger hit (line 188) and 1 graph hit, both meaning "characteristic
polynomial", not char `p`. A graph boundary line (node ~3646) lists "finite fields" among the things that
"remain open", i.e. explicitly unworked. Honesty note: this identity is close to the classical char-`p`
material behind Tsuchimoto's and Adjamagbo–van den Essen's work on the Dixmier/Jacobian equivalence;
**novelty is unresolved** and must be checked at theorem level before any priority claim. **Cost.** low to
run, medium to consume.

## Ideas I rejected during triage

- *`D = P_y∂_x − P_x∂_y` is locally nilpotent on `C[x,y]`*: REJECTED, equivalent to JC2. If `D` is LND with
  slice `Q`, Rentschler gives `ker D = C[f]` with `f` a coordinate, `P = p(f)`, `J = p'(f)` constant, so `P`
  is a coordinate. Fails filter (a).
- *Support-budget proof of JC2* (`mu <= sum_i m_i <= mu-1`): REFUTED by conjugation, see INV-D-
  construction-4. Recorded here so it is not re-proposed.
- *Keller-locus connectivity / degeneration of a counterexample to an automorphism*: already on the retired
  list in `route-ledger.md` line 283.
- *Point counting over `F_q` with Lang–Weil error terms*: the `O(q^{3/2})` Chebotarev error swamps the
  `O(q)` missing-sheet deficit, and the exact Grothendieck–Lefschetz version reduces, by Shapiro's lemma, to
  the Betti bookkeeping of `(E1)`. Only the *integral* refinement survives, which is INV-D-construction-3.

## Controls actually run

Full commands and pasted output: `inv-d-controls-output.md` (same directory); scripts `inv_d_controls.py`,
`inv_d_frobenius.py`. Summary of what was executed:

- `python3 inv_d_controls.py` (sympy 1.14.0). For `F_2=(x,xy^2+y)`: `J=2xy+1`, fibre discriminant `1+4uv`,
  `(xy)^2+(xy)-uv=0` on the graph, and `1+4PQ=(2xy+1)^2`. For `(x,y^3+xy)`: `J=x+3y^2`, discriminant
  `-4u^3-27v^2`, distinct fibre roots 3 / 2 / 1 over `(1,1)` / `(-3,2)` / `(0,0)`, and the fibre over the
  cuspidal-cubic point factors as `(y-2t)(y+t)^2`.
- Hand check of the corrected `(E1)` on three controls, all PASS: `(x,y^2)`: `0 = 1 - 1*(1-0)`. `F_2`: `0 =
  1 - [1*(1-0) + 1*(0-0)]` with `S' = {u=0} u {1+4uv=0}`, `Sigma = {x=0} u {2xy+1=0}`. `(x,y^3+xy)`: `2 = 2
  - 1*(1-1)` with `beta_1=1` at the cusp, `Sp={cusp}`, `n=1`. MUTATION control: forcing `chi_i=1` for the
  `C*` component of `F_2` gives `0 = -1`, FAIL, so the `chi_i` correction is load-bearing.
- `python3 inv_d_frobenius.py`: `det=1` for the three Keller pairs (`p=3,5`); `det=-y^9` for `(x,y^2)`;
  `det=-x^9y^9+1` for `(x,xy^2+y)`; `det=0` for the `J=0` common-power pair. In every row `det = J^(p^2)`.
