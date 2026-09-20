# Hostile screen: family INV-A-topology

Screener: Opus 5 hostile screener, 20 September 2026. Repository read-only. Status labels per
`00-framework.md`. Screened: the six ideas in the harness list plus `INV-A-topology-7` and `-8`,
in the same inventor packet and truncated out of that list. `python3 -c "import sympy;
print(sympy.__version__)"` -> `1.14.0` (EXACT-COMPUTATION; the only non-grep command I ran).

## 0. Ledger greps I re-ran myself (in /home/ert/proj/jc2)

Over `docs/route-ledger.md`, `docs/proof-graph.yaml`, `docs/literature.md`,
`docs/literature-statements.yaml`, with `grep -rniE`:
`alexander|libgober|torsion.free|cup product|cohomology ring` -> only
proof-graph.yaml:4523 and :8783, unrelated uses of "torsion"; `\bnori\b` -> nothing; `fibre
product|fiber product` -> nothing; `uniruled|jelonek` -> literature-statements.yaml:20-25 only
(the C^n form JEL93-T15);
`braid monodromy|link at infinity|neumann|van kampen` -> route-ledger.md:88,
:261 and proof-graph.yaml:2066, :2227, :2264, :5983, :6031, :6033, :6190, all LOCAL van Kampen
or the statement that a global braid-at-infinity computation is the MISSING producer; `abelian
monodromy|meridian` -> route-ledger.md:222, :234, :2310, :2348, :3352, :3365, :3391-3395. I also
read
`sed -n '7726,7790p' docs/proof-graph.yaml` (blocked_inferences) in full.

Every idea was checked against `:234` (abelian monodromy excluded, using only NORMAL generation
plus `sum_D w_D <= mu-1`), `:236` (the abstract `S_(2e)` control), `:261` ("the next producer is
an actual Zariski--van Kampen/ braid-at-infinity computation specialized to the same-map branch
divisor"), and the blocked inferences `nonabelianity_support_budget_alone_do_not_contradict`,
`s6_itself_not_contradiction_same_map_braid`, `ker_pi_1_2_delta_z_not`,
`actual_monodromy_representation_does_not_factor_through` (infinite cyclic
KERNEL only), `multiplier_one_cubic_collapse_note_20_permutation` and
`target_curve_permutation_control_never_polynomial_keller` (a permutation
control is never a counterexample: every item here is only ever a FILTER).

## 1. Verdicts at a glance

| key | verdict | one line |
|---|---|---|
| INV-A-topology-1 | EXECUTE | torsion-freeness of H_1 of the cover; uses `X = A^2` where nothing else in the programme does |
| INV-A-topology-2 | EXECUTE | the generation bound; the permutation half is PROVED-HERE and it excludes more than the packet claims |
| INV-A-topology-3 | MERGE -> S02-escape-identity | a topological re-derivation of (ESC) plus one cycle-count corollary |
| INV-A-topology-4 | MERGE -> S04-passport-enumeration | a constraint for the enumerator, not a programme |
| INV-A-topology-5 | EXECUTE | fibre-product descent; forces genus 0 on every Sigma component and builds a new etale surface |
| INV-A-topology-6 | MERGE -> INV-A-topology-1 | same homological idea, weaker form (unknown vs unknown) |
| INV-A-topology-7 | PARK | Nori's criterion is very probably vacuous here; one delta-count decides |
| INV-A-topology-8 | MERGE -> S07-degree-arithmetic | its cheap layer IS the plane-curve genus formula already owned by S07 |

Three EXECUTE, deliberately under the cap of four. Every item in this family is a FILTER on (D,
rho, passport): per
`target_curve_permutation_control_never_polynomial_keller` no permutation datum
is a Keller counterexample or a proof of JC2. Nothing below was executed.

## 2. Per-idea screening (EXECUTE first)

### INV-A-topology-1 -- torsion-free covering homology: EXECUTE

Passes the filter: the conclusion is "this (D, rho) is impossible", not "the map is an
automorphism", and the invariant is not known to vanish only for automorphisms; the Keller input
is etaleness plus `X = A^2`, and the Kulikov control breaks exactly that source hypothesis, so
the test is not formally empty; the computation is today-sized for mu <= 8; no ledger hit.
HOSTILE CAVEAT for the task: the obvious torsion examples are the CYCLIC covers, already
excluded upstream. Hand computation here (CONJECTURE, no script): for D the cusp, G = B_3,
Delta(t) = t^2-t+1, the 3-fold cyclic cover has
`H_1 = Z (+) Z[t]/(t^2-t+1, t^3-1) = Z (+) (Z/2)^2`, torsion -- but its meridian
is a 3-cycle on 3 sheets, `d_i = 0`, forbidden by (E2) and `:3393`. The run must answer whether
torsion survives on the rho that DO keep a retained fixed sheet; "never for mu <= 8" is an
acceptable cheap outcome and kills the idea.

Execution task:
1. D in {node, cusp x^2=y^3 (G = B_3), two cusps, cusp + transverse curve};
   standard ZvK presentation of G for each; then for mu <= 8 enumerate
   transitive rho: G -> S_mu with meridian cycle types `(1^(d_i), e_j^(f_j))`,
   `d_i >= 1` and `sum_i m_i <= mu-1` from (E2).
2. Reidemeister--Schreier the index-mu subgroup H, Fox Jacobian over Z,
   `sympy.matrices.normalforms.smith_normal_form`; reject every rho with a
   nontrivial elementary divisor and report both lists with counts.
3. Positive control: the (x^3,y) adapter (ledger Y1), target complement
   (C^*)^2, H = <a^3,b>; H_1 of the cover must come out Z^2, torsion-free.
4. Mutation control: drop `d_i >= 1` and confirm the 3-fold cyclic cusp cover is
   rejected with the predicted torsion (Z/2)^2.
5. Output `A1-torsion-filter.md` + script + pasted output; the verdict must say
   whether ANY admissible rho was rejected. If none, label REFUTED-AS-USELESS
   and stop. It is a filter, never a Keller exclusion.

### INV-A-topology-2 -- van Kampen generation bound: EXECUTE (headline)

I checked the proof. The permutation half is correct and PROVED-HERE: adjoining g lowers the
orbit count by at most `moved(g) - #(nontrivial cycles) = sum_cycles (len-1)`, which for cycle
type `(1^(d_i), e_j^(f_j))` equals
`sum_j (e_j-1) f_j = m_i - sum_j f_j = kappa_i`, so getting from mu orbits to 1
needs `sum_a kappa_(i(a)) >= mu-1`. The geometric half is a classical import, not a new claim:
for the pencil `U = c` on the target, Chau makes `U|_D` finite of degree rM (each `U|_(h_i)` is
a degree `m'_i r` polynomial on `h_i^nu = A^1`) and no component of D is a fibre, so affine
Zariski--van Kampen gives that the rM meridians of one generic fibre GENERATE G, whereas the
ledger has only "meridians normally generate" (`:234`, `:2347`) and
`:261` names exactly this computation as the missing producer. The conclusion is
a numerical inequality among passport entries, hence not a detector. HOSTILE STRENGTHENING found
while screening (PROVED-HERE given (E2)): with
`F_i := sum_(j over h_i) f_j >= 1` and `kappa_i = m_i - F_i`, the bound plus
(E2)'s `sum_i m_i <= mu-1` gives `r*sum_i m'_i (m_i-F_i) >= sum_i m_i`; for
`r = 1` with all `m'_i = 1` that reads `sum_i F_i <= 0`, IMPOSSIBLE. So r = 1
with every nonproper component a graph over the P-direction is excluded for ANY k, where the
packet claimed only (r,k,m'_1) = (1,1,1). HOSTILE LIMIT: the `S_(2e)` control of `:236`
saturates the bound (kappa = e-1, 1, e-1, sum 2e-1 = mu-1), so it is sharp and cannot close JC2
alone, and the (E2)-combined corollaries inherit (E2)'s scope. Both go in the packet header.

Execution task:
1. State and prove the permutation lemma standalone (5 lines).
2. State the geometric input exactly (affine ZvK for a pencil proper over D;
   Chau's `deg_U(h_i) = m'_i r`); cite at theorem level, flag ZvK as imported.
3. Verify the lemma on 10^5 random transitive generating sets of S_mu, mu <= 9;
   mutation control: non-transitive sets may have a smaller sum, and `S_(2e)`
   must saturate for e = 3..8.
4. Re-derive the `r = 1, all m'_i = 1` exclusion, marked conditional on (E2)
   inside (E2)'s scope.
5. Enumerate passports with mu <= 14, k <= 3, r <= 3, m'_i <= 4 obeying (E2) and
   print every one violating `r*sum_i m'_i kappa_i >= mu-1`.
6. Output `A2-generation-bound.md` + script + pasted output + exclusion table;
   header states sharpness and that no blocked inference is contradicted.

### INV-A-topology-5 -- fibre-product descent: EXECUTE

The first two steps are forced and I checked them: F etale makes Delta open in
`X x_T X`, separatedness makes it closed, so `X x_T X = Delta t Z` with Z smooth
affine and `pr_1: Z -> X` etale of degree mu-1; over `a in Sigma` the fibre has at most
`mu-1-m_i < mu-1` points while F is finite over `T - S_F`, so
`S_(pr_1) = Sigma`, and Jelonek makes every component of Sigma uniruled, hence
rational. The naive route ("Sigma -> S_F is a local iso onto a curve with `h_i^nu = A^1`, so g =
0") FAILS because `Sigma_c -> h_i` is itself non-proper and the completed map may ramify over
finite values at punctures, so genus 0 is a genuine new passport entry. Caveats: (i) the
registry has only the C^n form JEL93-T15 (`literature-statements.yaml:20-25`), so the
smooth-affine-source form must be pinned at theorem level or the conclusion stays CONJECTURE;
(ii) uniruled gives rational, NOT one place at infinity; (iii) Z may be reducible.

Execution task:
1. Write the descent: Delta open and closed, Z smooth affine, pr_1 etale of
   degree mu-1, and prove `S_(pr_1) = Sigma` via the fibre-count drop.
2. Pin the Jelonek statement needed (dominant generically finite map from a
   smooth affine variety onto C^n); if only the C^n form can be pinned, mark the
   genus conclusion CONJECTURE.
3. Per-component constraint: `Sigma_c^nu -> h_i^nu = A^1` is unramified over the
   affine part, so `2g-2 = -2d + R_punctures` and g = 0 gives
   `R_punctures = 2d-2`; compare with (E2)'s local excesses eps_q.
4. Controls: positive, the Kulikov surface R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL
   (etale degree 3 onto A^2) -- build Z, its non-proper locus, check
   rationality; mutation, an automorphism gives Z finite and Sigma empty, and
   mu = 2 makes pr_1 an open immersion `Z = A^2 - Sigma` (record what that says,
   possible cheap mu = 2 kill); negative, F_m = (x, xy^m+y) must break the
   Delta-splitting.
5. Output `A5-fibre-product-descent.md` with the filled passport slot "every
   component of Sigma has genus 0" and the constraint of step 3.

### INV-A-topology-3 -- meridian product = Q-pole permutation: MERGE into S02

Correct in substance (Q|_(F_c) unramified by dP ^ dQ, so all ramification is at punctures; delta
is the genuine loop at infinity of `L_c` because `U|_D` is proper), but its content is (ESC)
plus `#cycles(rho(delta)) = number of Q-poles on F_c`, and S02 already owns (ESC); its own test
is a consistency check on a non-Keller control, not an exclusion. Carry into S02: prove
`rho(delta)`'s cycle type is the Q-pole multiset, as a second independent derivation of (ESC).

### INV-A-topology-4 -- local link-group fixed points: MERGE into S04

The premise is right (F a local iso along Sigma gives n_p sheets fixed pointwise by the WHOLE
local group Gamma_p, not just by one meridian) and is stronger than the recorded single-meridian
retained-sheet facts (`:2310`, `:3393`). But the output is one more inequality for the passport
enumerator,
`n_p <= |Fix(rho(Gamma_p))|`, feeding (E1)'s `sum_p (mu-n_p)`: S04's object and
code. Carry into S04: per local type (node, (2,3) cusp, (2,5) cusp, tacnode) enumerate
permutation tuples obeying the local relations with a common fixed sheet, tabulate achievable
n_p, confirm `S_(2e)` survives.

### INV-A-topology-6 -- Libgober divisibility: MERGE into INV-A-topology-1

Same homological idea, weaker form: the source data it tests (singularities and link at infinity
of Sigma) are themselves unknown passport entries, so the divisibility compares unknown with
unknown, and "the source module is A(D) twisted by the permutation module" is asserted, not
proved. Idea 1 is the exact finite version and subsumes the usable part; reopen only if idea 1
finds torsion and a structural explanation is wanted.

### INV-A-topology-7 -- Nori abelianity filter: PARK

Not a detector and not in the ledger, so it passes formally, but it is very probably vacuous:
Nori's is a "few singularities for the degree" criterion, while here every component of D-bar is
rational, so total delta is about d^2/2 by the genus formula with the whole budget at the single
point `p_inf` of Chau's (r,s) cable type. Reopen condition (one computation, not a programme):
pin Nori's exact inequality in the primary source, compute `delta_(p_inf)(r,s,m'_i)` and `sum_p
delta_p = (sM-1)(sM-2)/2 + k - 1`, and exhibit ONE passport satisfying it; if none exists for
`sM <= 30`, record KILL. Also unresolved: Nori is stated for projective complements of
irreducible curves.

### INV-A-topology-8 -- braid factorization at infinity: MERGE into S07

The cheap layer ("compare exponent sums") is not braid theory: it is the plane-curve genus
formula for D-bar, giving the affine budget
`sum_(p in Sp) delta_p = (sM-1)(sM-2)/2 + k - 1 - delta_(p_inf)` (all components
rational), and S07 already names that formula as an input, so it belongs there with no second
owner. The expensive layer (a word search in `B_(rM)`) is what
`:261` calls the next producer and `s6_itself_not_contradiction_same_map_braid`
calls the missing constraint, but it is open-ended with no bounded today-test; park it inside
S07 until INV-A-topology-2's passport list is short enough.
