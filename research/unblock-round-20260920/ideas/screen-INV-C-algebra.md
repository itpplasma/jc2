# Hostile screen — family INV-C-algebra (7 proposals)

Opus hostile screener, 20 September 2026. Repository `/home/ert/proj/jc2` read only. Verdicts: 2 EXECUTE,
3 MERGE, 2 PARK, 0 idea-level KILL (one KILL *inside* idea 3).

## 0. Greps I re-ran myself (not taken from the packet)

Commands run in `/home/ert/proj/jc2`:

    grep -ni 'discrepanc' ; 'blow.\?up tree|blowup tree|point-blowup|log discrepancy|log canonical' ;
    'abhyankar' ; 'semigroup' ; 'dicritical' ; 'every fibre|mu = sum|sum_C|deg(Q|_C)'
      on docs/route-ledger.md, docs/proof-graph.yaml, docs/literature.md, docs/literature-statements.yaml
    grep -n -A4/-A12 on: inequality_z_e_z_1_applies_divisors, local_finite_flat_fiber_length_plus_companion,
      R30_Y2_TARGET_PULLBACK_NORM_MATRIX, R30_Y2_TARGET_SLICE_INTERSECTION_DEFECT  (docs/proof-graph.yaml)

**The packet's central ledger claim is false.** It asserts "no birational-discrepancy or blow-up-tree language
anywhere". Three live records use exactly that mechanism:

* `R25_SOURCE_INFINITY_DISCREPANCY` (graph 2290, AUTHOR-PROOF, review pending): *"Keller gives
  `k_Z-3a_Z=-2e_Z-1` ... Point-blowup induction gives `k_Z>=a_Z`, hence `a_Z>=e_Z+1`"*, for divisors `Z`
  dominating the **generic target line at infinity**.
* `R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` (graph 2360ff) + blocked `pair_only_source_discrepancy_data_k_insufficient`
  (7841): explicit point-blowup trees realize `(1,1),(2,2),...,(18,18)` and a free `(18,19)` branch simultaneously,
  so *"any terminal source-resolution contradiction must retain map decorations ... rather than only `(a,k)`"*.
* Route-ledger 3808 "Dicritical terminality control": *"tree topology and the Keller identity do not force
  terminality"*.

This does **not** kill idea 1 — it relocates it. `k_Z-3a_Z=-2e_Z-1` is the *same* identity, evaluated over target
**infinity** (`div_T(dP^dQ) = -3L'_inf`, so `(e-1)-3e = -2e-1`); over an **affine** `h_j`, `div_T(dP^dQ)=0` and the
same computation gives `e_j-1`. Blocked inference `inequality_z_e_z_1_applies_divisors` (7845) says verbatim: *"The
inequality `a_Z>=e_Z+1` applies to divisors dominating the generic target line at infinity. It is **not** asserted
for affine dicritical boundary divisors."* Idea 1 is exactly the missing affine-boundary row. That is its value,
and the packet does not state it in those terms.

## 1. Idea-by-idea

### INV-C-algebra-1 — discrepancy `v_{E_j}(dx^dy) = e_j - 1` — **EXECUTE**

Proof audited and it is correct, but it is three routine lines, not a theorem: `O_{T,h_j} -> O_{Y,E_j}` is a
tame DVR extension in char 0 with separable residue extension, different exponent `e_j-1`; codim-1 ramification
of `pi` is confined to `∪E_j` because `pi|_{A^2}` is etale; `div_T(dP^dQ)=0` on the affine target; Keller
identifies `pi^*(dP^dQ)` with `dx^dy`. Filter (a)/(b)/(c)/(d): passes. Not a detector: `e_j >= 1` always, so
`a(v_j) >= 0` is not a vanishing criterion, and the statement is an equality, not an implication towards `mu=1`.

Hostile caveats for the execution: (i) the `F_m` control has `v_E(J)=0` at the tested divisor, so it tests the
*general* identity and never the Keller step — a mutation with `v_E(J)>0` is mandatory; (ii) `P|_{E_j}`
nonconstant and `v_j(Q)=0` need Chau (`deg_P h_i = m'_i r >= 1`); (iii) the honest novelty claim is
"affine-boundary row of R25", never "new mechanism".

### INV-C-algebra-3 — centres lie over the zeros of `G` — **MERGE into INV-C-algebra-1**

The lemma is correct and cheap: `v_j(P) >= 0` (S1); centre `p` on `{Z=0}` (S2); if `G(p) != 0` then
`P_h(p)=alpha G(p)^r != 0`, so `v_j(P) = -Kr·v_j(Z) < 0`, contradiction. It is one paragraph and it is about the
same objects as idea 1 (the centre and the decorations of `v_{E_j}` on the `P^2` blow-up tree); splitting it into
its own packet is make-work.

**KILL inside idea 3: the corollary (c), "bounded enumeration of blow-up trees of depth <= 8 with `0 <= a <= 6`".**
Refuted twice over: `R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` shows undecorated `(a,k)` tree data admit the
coexistence the enumeration would have to exclude, and ledger 3808 shows tree topology alone is not Keller-forced.
It is also exactly the fixed-depth/fixed-jet shape that framework §4 kills via the r24 note-09 shadow family: the
set of divisors at infinity with `0 <= a <= mu-2` is infinite (from `a_{L_inf}=-3`, satellite steps at
`L_inf ∩ E` keep `a` negative for arbitrarily long, then one free chain enters the `a>=0` region at any depth),
so "depth <= 8" is an arbitrary truncation with no source-forcing content.

### INV-C-algebra-5 — pole orders of the mixed potential `R` — **MERGE into INV-C-algebra-1**

The self-rejection of `R ∈ C[P,Q]` (detector, `R30_B0_EULER_POTENTIAL_MEMBERSHIP`) is correct and honest. What
survives is `v_{E_j}(R) = v_j(x) + v_j(y)` under `v_j(x)+v_j(y) < 0`, `v_j(y) != 0`, `v_j(Q)=0`. Hostile reading:
the "new passport vector" `(v_j(x), v_j(y))_j` is *not* produced by this idea — it is the ordinary decoration of a
divisorial valuation at infinity, and `v_j(R)` is then a **corollary** of the two numbers it claims to gain, so the
potential `R` contributes nothing that the decorations do not already contain. It is also precisely the decoration
that `R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` demands ("at least valuations `nu_E(P)`, `nu_E(Q)`, residue degree
and center/incidence data"). So: fold `(v_j(x), v_j(y), v_j(P), v_j(Q), f_j, e_j, centre)` into the idea-1
decorated record as one row per missing divisor, and drop `R` unless a *constraint* on `(v_j(x),v_j(y))` appears.
Unjustified steps to repair if kept: `ord_{E_j}(dP)=0` needs `P|_{E_j}` nonconstant (Chau, as above) and
`v(dg)=v(g)-1` needs `g|_E` constant — state both.

### INV-C-algebra-6 — norm ledger — **EXECUTE** (the strongest item in the family)

Part (i) is the one genuinely new and genuinely useful statement in the packet, and the packet undersells it.
For `g = P-c ∈ A`, `N_{L/K}(g) = g^mu`, and the repository's own (N4)
(`R30_Y2_TARGET_PULLBACK_NORM_MATRIX`, INDEPENDENT-PASS-WITH-SCOPE, graph 4657) gives
`ord_{D'} N(g) = Σ f(q/D') ord_q(g)`. The divisors of `Y` over the target line `{P=c}` are exactly the closures
of the components `C` of `{P=c} ∩ A^2` (multiplicity 1, since `dP != 0`), the `E_j` contributing `0` as soon as
`P|_{E_j} != c`. Hence

    mu = Σ_{C ⊆ {P=c}} deg(Q|_C)   for every c with no h_i equal to the line {P=c}.

For a Keller **counterexample** the side condition is automatic for **every** `c`: Chau gives
`deg_P(h_i) = m'_i r >= 1`, so no `h_i` is a `P`-line. Consequence, with (FIB): `mu = chi(F_c) + E(c)` for every
`c`, with **no singular-point correction** — that is the `corr` term the framework (§3, ESC/E1) leaves open, and
it is the missing rigorous input of seeds **S02-escape-identity** and **S05-kaliman-escape-bound** (in Kaliman
form `chi(F_c) <= 1` then gives `E(c) >= mu - 1` for every `c`, unconditionally rather than generically).

Two hostile findings the execution must fix:

* **The packet's own control row is wrong.** It states "`(x, y+x^N)` and `(x, y^3+xy)`: `mu=1`, `deg(Q|_C)=1`".
  For `(x, y^3+xy)`, `y^3+xy-d` is linear in `d` with unit content, hence irreducible over `C(x,d)`, so
  `mu = 3`. EXACT-COMPUTATION, `screen_invC_norm.py` (sympy 1.14.0), verbatim output:

         pair | mu=deg_y(Q-d) over C(x,d) | deg_y(Q(c,y)) generic c | deg at c=0
         (x, y^2)           | mu = 2 | deg Q|_(x=c) = 2 | at c=0: 2
         (x, y+x^3)         | mu = 1 | deg Q|_(x=c) = 1 | at c=0: 1
         (x, y^3+x*y)       | mu = 3 | deg Q|_(x=c) = 3 | at c=0: 3
         F_3=(x, x*y^3+y)   | mu = 3 | deg Q|_(x=c) = 3 | at c=0: 1

  Identity (i) holds on all four rows, and `F_3` at `c=0` is the sharp mutation control (`1 != 3`, and there
  `{P=0}` *is* `h`).
* Part (ii) is a direct rewrite of (N4)/(N5) of note 169 and must be **cited, not reclaimed** — the packet says so
  and the execution must keep that wording. Part (iii) is a construction remark of unproven usefulness; keep it as
  an appendix, do not let it grow into a second task.

### INV-C-algebra-2 — escape filtration `B_n = H^0(Y, O(nE))` — **PARK**

The algebra is sound (audited): `B_n` reflexive rank 1 over `Cbar` ⇒ second syzygy ⇒ `depth >= 2` ⇒
Auslander–Buchsbaum over `A = C[P,Q]` ⇒ free of rank `mu`; `Y` affine kills `H^1`, so
`B_n/B_{n-1} ≅ H^0(E, O(nE)|_E)`, a torsion `A`-module of generic rank `f_j` over each `h_i`, giving
`div(det N_n) = Σ_i F_i[h_i]` with `F_i = Σ_{j/i} f_j`, independent of `n`.

Why parked, not executed: the advertised payoff is tautological. `m_i = F_i + ord_{h_i}(Δ_e)` is true by the
definitions `m_i = Σ e_j f_j`, `ord Δ_e = Σ f_j(e_j-1)`; "`F_i = m_i` iff every `E_j/h_i` is unramified" is the
same tautology. `F_i` is a genuinely independent passport coordinate (`Σ e_j f_j` does not determine `Σ f_j`), but
the idea produces **no inequality on it** — only a representation theorem and a way to compute it on examples we
can already compute directly. Against medium cost and a crowded e-weighted trace/codifferent lane (graph 5428,
5522, 6766, 7010; ledger 4142/4153), not worth a slot this round.

**Reopen condition (precise):** an effective upper bound on `deg_{P,Q}(det N_1)`, i.e. an inequality of the form
`Σ_i F_i · deg h_i <= (explicit function of deg P, deg Q, mu)`. That would convert `F_i` from a definition into a
constraint and would immediately bound the number of missing divisors. Absent that bound, do not re-propose.

### INV-C-algebra-4 — `mu >= K'·f_inf` from the degree group — **MERGE into seed S07-degree-arithmetic**

Correct as stated: `v_inf = -deg = ord_{L_inf}` on `L`, `w = v_inf|_K` has value group `K'Z` with `K' | K`,
`e(v_inf/w) = K'`, and the fundamental identity `Σ_{v|w} e f = [L:K] = mu` is available (DVR, char 0, `L/K`
finite separable, excellent). Sanity check by hand on the non-Keller `(x^2, y^2)`: `K=K'=2`, `f_inf=2`, `mu=4`,
`2·2 = 4` — the identity is not vacuous in principle.

Not its own EXECUTE: the nonvacuous branch is almost certainly empty. `P_top = αG^r`, `Q_top = βG^s` make
`β^r P^s - α^s Q^r` cancel in top degree, so a degree drop below `Krs` **always exists**; the dichotomy survives
only if *every* drop degree stays in `KZ` — exactly the Abhyankar–Moh remainder-degree bookkeeping that
`docs/literature.md:35` records as **stalled** here. The packet's own control confirms it: `Q-P^2 = y`, `K'=1`,
bound `mu >= 1`. And `mu >= K >= 16` is weaker than degree-sector bounds already carried
(`R25_IMPORTED_DEGREE_RESET_G36`: `mu` intervals `[46,98]` etc.). Merge as one line of the S07 chain, carry the
blocked caution `approximate_root_frame_is_an_rns_descent`, compute `K'` on the standing controls there.

### INV-C-algebra-7 — flat fibre length and the (ESC) correction — **PARK**

The proved part is `R30_Y2_TARGET_SLICE_INTERSECTION_DEFECT` (graph 4669, INDEPENDENT-PASS-WITH-SCOPE):
"finite-flat normalization length equals the retained source intersection length plus a nonnegative missing-fiber
defect `beta_h(d)`". The packet concedes this. What remains is C7, and C7 is not new either: its generic case is
`R30_Y2_BETA_K_THEORY_PROFILE` (graph 4681) — "the missing-slice module has generic rank weighted by ramification
and residue degree" is exactly `Σ_{j/i} e_j f_j = m_i` — whose recorded boundary is conductor torsion and the
non-generic strata. So C7's actual new content is only "no jump at special smooth points of `h_i`", i.e. another
phrasing of the ledger's own open terminal implication `beta_h(d)=0`, and blocked
`local_finite_flat_fiber_length_plus_companion` already records that the length count alone yields no
contradiction ("the cyclic semilocal model realizes it"). Re-proposing it under new words is the repackaging the
project instructions forbid.

**Reopen condition (precise):** an explicit quasi-finite non-Keller pair whose `S_F` has a nodal or cuspidal
component, together with a computed boundary length that **jumps** at a smooth point of `h_i`. That refutes C7,
retires the hope `Sp ⊆ Sing(S_F)`, and is a reusable control — it is worth doing, but as a *refutation* attempt,
not as a proof task, and only after the idea-1 and idea-6 tasks land.

## 2. Execution tasks (<= 12 lines each)

### T-C1 — affine-boundary discrepancy and the decorated missing-divisor record

1. Prove, with full hypotheses (char 0, `Y` normal, `pi` finite, `pi|_{A^2}` etale, tame + separable residue
   extension): for every missing divisor `E_j`, `v_{E_j}(dx^dy) = e_j - 1`, and generally
   `v_Z(J) + v_Z(dx^dy) = e_Z - 1` at any codim-1 `Z` of `Y` over an **affine** target divisor.
2. Translate into the repository's own `(a,k)` coordinates on a resolution over `P^2`: `k_j - 3a_j = e_j - 1`.
   State explicitly that this is the affine-boundary row that blocked inference
   `inequality_z_e_z_1_applies_divisors` (graph 7845) leaves open, and check consistency with
   `R25_SOURCE_INFINITY_DISCREPANCY`'s `k_Z - 3a_Z = -2e_Z - 1` over target infinity (same computation,
   `div_T(dP^dQ) = 0` versus `-3L'_inf`).
3. Prove the centre-localization lemma (idea 3): the centre of `v_{E_j}` on `P^2` is a zero of `G` on `L_inf`.
4. Emit one decorated row per missing divisor: `(centre, a_j, k_j, e_j, f_j, v_j(x), v_j(y), v_j(P), v_j(Q))`,
   which is what `R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` says a terminal argument must retain.
5. Controls: `F_m` for `m = 2..6, 9` (rerun, paste output); a **mutation with `v_E(J) > 0`** (the existing control
   has `v_E(J)=0` and therefore never exercises the Keller step); `(x,y^2)` positive control; shear `(x,y+x^N)`
   vacuous control. Output: packet + scripts + the decorated-row table.
6. Do **not** attempt any bounded blow-up-tree enumeration (killed above). Do not claim a new mechanism.

### T-C6 — the every-fibre norm identity and the removal of the (ESC) correction

1. Prove `mu = Σ_{C ⊆ {P=c}} deg(Q|_C)` for every `c` such that no `h_i` equals the line `{P=c}`, citing (N4) of
   `research/.../169-target-pullback-norm-matrix.md` (`R30_Y2_TARGET_PULLBACK_NORM_MATRIX`) for
   `div_T N(g) = pi_* div_Y(g)`; justify multiplicity 1 (`dP != 0`) and `v_j(P-c) = 0` separately.
2. Prove that for a Keller counterexample the side condition holds for **every** `c`, from Chau
   `deg_P(h_i) = m'_i r >= 1`. Mark the Chau import at theorem level.
3. Deduce `mu = chi(F_c) + E(c)` for every `c` **without singular-point correction**, using (FIB); state exactly
   which part of the framework's `corr` this removes and which part (the local formula
   `E(c) = Σ_i m_i nu_i(c)` at singular points of `S_F`) it does **not**.
4. Deduce, in Kaliman form, `E(c) >= mu - 1` for every `c` unconditionally; hand this to seeds S02 and S05 as
   their rigorous input and say so in the packet header.
5. Restate (ii) as a corollary of (N4)/(N5), explicitly not reclaimed. Keep (iii) as a one-paragraph appendix.
6. Controls: rerun `screen_invC_norm.py` and extend it — `(x,y^2)`, `(x,y+x^3)`, `(x,y^3+xy)` (packet's table says
   `mu=1`; true value `mu=3` — correct it), `F_m` at generic `c` and at `c=0` (sharp mutation: `1 != mu`).
   Paste verbatim output. Output: packet + script.
