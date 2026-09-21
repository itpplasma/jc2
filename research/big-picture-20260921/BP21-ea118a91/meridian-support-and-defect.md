# BP21: meridian support, small missing degree, and source-defect capacity

21 September 2026. Author: GPT-6 Astra Pro, in response to the user's request for big-picture ideas and a ledger/plan update.
Source pin: `ea118a912e1cfb950374ce3def51fba4cc0391b9`.
Status: **AUTHOR-PROOF / independent source-applicability review pending**. Elementary deductions are proved below; the indicated geometric applications retain their exact imported hypotheses. No universal JC2 producer or proof-graph node is promoted.
Novelty: **CLASSICAL-REDERIVATION / NOVELTY-UNRESOLVED**, not a claim of a new general group-theoretic theorem.

## 1. Why this direction, and notation

The reviewed source consumers and the open target/core producers currently meet at a finite action. Before computing a whole complement group, extract every obstruction already implied by the small number of sheets a meridian can move.

Let `F: X=C^2 -> T=C^2` be an actual polynomial Keller map. Let `D` be its COMPLETE reduced nonproper divisor, and use its connected degree-`mu` cover over `V=T\D`, with action

    rho: G=pi_1(V,b) -> Sym(Omega),       |Omega|=mu.

For a global irreducible component `C_i` choose a positive meridian `gamma_i` at a generic smooth point and transport it to `b`. The same transport supplies the retained set `R_i`, whose points extend to the original source. Set

    d_i=|R_i|,       e_i=mu-d_i>0,       s_i=|supp(rho(gamma_i))|.

Here `e_i` is the total missing SHEET degree, not the number of missing primes, not a single ramification index, and not the projection degree `N`. The original Keller inverse charts imply

    R_i subset Fix(rho(gamma_i)),        s_i <= e_i.       (1)

Missing unramified one-cycles remain missing. The converse inclusion `Fix(gamma_i) subset R_i` is NOT used.

Source references read at the pin:
- `research/frontier-global-20260920/C/284-heavy-r1-tube-frame-repair.md`, sections 2-4 (blob `5b6ef6cfd829196cf6b0be27109cab67eb2967c1`): retained normal-meridian transport and fixed-set consumer; its independent review is C/285.
- `research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md`, sections 2-4 (blob `0cdd83ccdd375743d361b5ec4d14ff4182b9513d`): literal `e_i=mu-d_i`, local defects, and original-source budget; use only the scope reviewed by C/288, not the unrepaired section-5 argument.
- `research/frontier-prompts-20260921/INFINITY-CORE/review-rational-exceptions-a6faf3ea/review.md`, Track B: for the complete irreducible `delta=31/1728` member, the reviewed residual is exactly `e=mu-d=1, n_y=0`.
- C/126 and C/299 remain the exact local source hypotheses for the branchwise defect application in section 5; their independent source applicability is not replaced by the finite tests here.

## 2. Classical normal-meridian generation: the permitted use

For a reduced complex affine plane curve, one positive meridian per irreducible component normally generates its complement group. For an irreducible curve, one meridian suffices as a NORMAL generator.

For completeness, a loop in the complement bounds a disk in `C^2`. Perturb the disk relative to its boundary to avoid the finite singular locus and meet the smooth curve transversely in finitely many points. Excising small disks at those points expresses the original loop as a product of conjugates of positive or negative smooth meridians. Meridians on one irreducible component are conjugate: its smooth part is connected and a normal tube transports them. This proves the assertion, including arbitrary affine infinity behavior; no generic-infinity hypothesis is needed.

Primary-source checks performed on 21 September 2026:
- J. I. Cogolludo-Agustin and E. Elduque, *The fundamental group of the complement of a generic fiber-type curve*, J. London Math. Soc. 113 (2026), e70547, Lemmas 2.2-2.3, DOI `10.1112/jlms.70547`. The normal-generation/deletion lemmas are stated for a general reduced divisor on a smooth variety; no fiber-type hypothesis is imported into this elementary use. Read at the exact lemma statements: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70547 .
- Stefan Friedl, *Alexander polynomials of plane algebraic curves*, note dated 1 February 2006, Theorem 2.1(1), page 4: https://www.mi.uni-koeln.de/~stfriedl/papers/alg_curv.pdf . The statement and proof were read, including the rendered page. Only its elementary normal-generation assertion is used, not the note's further Alexander-polynomial claims.

This is NOT the retired inference `normal generation => ordinary generation by chosen local subgroups`. If `rho(gamma_i)=1`, every conjugate is also identity, so killing all normal meridian generators kills the entire action. That special inference is valid. If the meridian is nonidentity, normal generation alone says nothing comparable about a chosen common fixed sheet.

## 3. The missing-degree-one gate and the 31/1728 application

**Lemma 3.1 (elementary).** A permutation of a finite set with support of cardinality at most one is identity.

Proof: if `sigma(a)=b!=a` and `sigma(b)=b`, injectivity fails; hence any moved point entails another moved point. QED.

**Theorem 3.2 (author source consequence).** A nontrivial connected actual Keller cover whose COMPLETE nonproper divisor is irreducible cannot have `e=mu-d=1`. More generally, a reducible complete divisor cannot have `e_i<=1` for EVERY component.

Proof: (1) and Lemma 3.1 make every component meridian identity in the permutation action. Section 2 makes the entire action trivial. A trivial transitive action has exactly one sheet, contradicting `mu>1`. In the irreducible case there is only one meridian to kill. QED.

Thus an irreducible actual nonproper divisor with `mu>1` satisfies `e>=2`. This theorem does not require unibranch finite singularities, canonical rigidity, a collapsed projection fibre, T123 cap formulas, or a new purity/analytification theorem.

**Corollary 3.3 (author application; review required).** The literal six-sheet-family member at `delta=31/1728` cannot be the COMPLETE irreducible nonproper divisor of an actual Keller map of degree `mu>1`.

Proof: the independently reviewed Track B cited in section 1 supplies `e=mu-d=1` using its exact finite-birational and C/299+C/126 hypotheses. Theorem 3.2 excludes that state. This is a new composition, not a new claim that the earlier review itself excluded the member. QED.

Keep its repository status OPEN until a fresh reviewer checks this composition, especially the definition of `e`, equation (1), complete irreducibility, normal generation, and connectedness of the actual cover.

**Controls.** An identity action on two sheets is possible if connectedness/transitivity is omitted. Killing only one meridian in a reducible complement does not kill the other meridians. Missing one-cycles are not retained points. A transposition normally generates `S_3` but its ordinary cyclic subgroup fixes a sheet; that control continues to refute the old ordinary-generation shortcut.

## 4. A finite-action capacity lemma

Let `O` be a nonempty finite transitive orbit of a group generated in its action by `m>=1` permutations `sigma_1,...,sigma_m`. Suppose each support has cardinality at most `a`, where `1<=a<=|O|`. Put `r=|O|-a`.

**Lemma 4.1.**

    |O|-1 <= sum_j ind(sigma_j) <= m(a-1),
    r <= (m-1)(a-1).                                      (2)

Here `ind(sigma)=|O|-number_of_cycles(sigma)`, including fixed-point cycles.

Proof: replace each cycle of length `l` by `l-1` edges connecting its vertices. The union multigraph has the same connected components as the generated action. Transitivity makes it connected, so it has at least `|O|-1` edges. The number of edges is the sum of the indices. A permutation supported on at most `a` points has index at most `a-1`; this includes identity and `a=1`. Rearrangement gives (2). QED.

There is also an exact surplus:

    beta = sum_j ind(sigma_j)-|O|+1 >=0,
    r = sum_j ind(sigma_j)-a+1-beta.                       (3)

This is the cycle rank of that labelled edge multigraph. Equality is useful to inspect, but an abstract edge tree is NOT a geometric clean-corridor tree. C/295's basing control must still be passed.

## 5. Source application to local retained defects

This section is an **author-level source adapter**, with the following premises explicit:

(A) C/126 assigns each missing local normal-fibre orbit `O` one distinguished analytic branch `beta`; the other branch-normal groups act trivially, so the transitive orbit action factors through the complement of `beta` alone.
(B) On `O`, the chosen meridian has at least `r_O` retained fixed sheets; `a_O=|O|-r_O>=1` is its actual missing degree contribution.
(C) That branch group admits `m_beta` ordinary based meridional generators conjugate to the chosen meridian.
(D) The actual orbit partition gives `Delta_y=sum_O r_O`, and for each analytic branch of `C_i` at `y`, `sum_(O assigned to beta) a_O=e_i`.

Then (2), separately on each missing orbit, proves

    r_O <= (m_beta-1)(a_O-1).                             (4)

Conjugacy is used only to bound the support size of each of the `m_beta` generators by `a_O`; it does not identify their retained subsets.

Because each analytic branch has at least one assigned missing orbit when `e_i>0`, summing (4) gives

    Delta_y <= sum_(beta at y) (m_beta-1)(e_i(beta)-1).     (5)

For a smooth branch, `m_beta=1` recovers zero phantom-retained defect at this action level. The candidate geometric choice is `m_beta=mult_y(beta)`, via a generic local finite projection and its meridional van Kampen presentation. Review that exact local projection/generation assertion before promoting a multiplicity formulation; a count of branches is NOT `m_beta`, and a first Puiseux pair is not the full germ.

If (A)-(D) hold for all finite singular values, define

    I_i = sum_(finite branches beta of C_i) (m_beta-1).

Smooth branches contribute zero. Combine (5) with the SAME original-source ledger `sum_i e_i+sum_y Delta_y=mu-1` from C/287--288:

    mu <= 1 + sum_i [e_i+(e_i-1) I_i].                    (6)

For a complete irreducible divisor this is `mu<=1+e+(e-1)I`. In particular `e=2` gives `mu<=3+I`. This can justify a finite action search ONLY after the missing degree and meridional profile have themselves been bounded. It is not an all-degree bound when `e` or `I` is unbounded.

Review the full source-to-orbit adapter, not just the arithmetic. Exact finite checks cannot prove (A)-(D). The inequality is deliberately compatible with unbounded retained defect when the actual missing degree grows; it does not repeat the false absolute defect bound for a fixed cusp.

## 6. Imprimitive blocks cost missing support

**Lemma 6.1 (author elementary consequence).** In a transitive actual complement action, a nontrivial invariant block system with blocks of size `b>=2` requires

    max_i e_i >= 2b.                                     (7)

Proof: a permutation acting nontrivially on equal-sized blocks moves at least two whole blocks, hence at least `2b` points. If all `e_i<2b`, equation (1) implies that every component meridian fixes each block setwise. Section 2 then makes the induced action on blocks trivial, contradicting transitivity on more than one block. QED.

For an irreducible complete divisor with `e<=3`, any nontrivial action is therefore primitive. If `e=2`, its meridian is a transposition, and the entire permutation image is `Sym(Omega)`: the normal conjugates of that transposition are edges of a graph whose connected components are the action orbits; connected edge transpositions generate the full symmetric group. This classifies the image, not the complement group and not the source, and alone is no contradiction.

This is a degree-sensitive refinement of the paper's actual source action, not a revival of the retired projection-monodromy taxonomy. The action is on `mu` original Keller sheets, never on `N` projection punctures.

## 7. Overlap credit and a weaker core target

For genuinely based source-point fixed sets `A_j subset Omega`, put `B_j=Omega\A_j`, `c(omega)=# {j: omega in B_j}`, and

    Ovl = sum_(omega in Omega) max(c(omega)-1,0).

**Exact finite identity:**

    |intersection_j A_j| = mu - sum_j |B_j| + Ovl.         (8)

The usual union-bound budget discards `Ovl`. Thus a proved lower bound `Ovl>=L` permits `sum_j |B_j|-L<=mu-1`, provided the sets and groups use the SAME connectors. A cyclic incidence pattern may be affordable even when the old repetition count is too large. The missing geometric theorem is an independently derived lower bound on this actual overlap, not a convenient chosen family of subsets or a quotient-source Euler formula. This concretizes U21-10/U21-11 rather than claiming to solve them.

Likewise, once a consumer forces a common retained fixed sheet, the contrary producer need only prove that the selected actual local images have NO common fixed sheet (or none in the retained set used by the consumer). Full ordinary generation of `G`, equality with `rho(G)`, and even transitivity of their join are stronger sufficient conditions, not necessary conclusions. Example: `<(12),(34)>` on four sheets is intransitive but has no fixed sheet. The requested no-singleton-orbit producer remains OPEN. A nonzero invariant vector in a permutation module is not a substitute: the sum of all basis vectors is always invariant.

## 8. Review and execution contract

Fresh review priorities:
1. Reconstruct Theorem 3.2 and its `31/1728` source composition independently. Return the first unsupported premise if any; do not inherit this note's author verdict.
2. Check Lemma 4.1 and the exact C/126 orbit accounting in (A)-(D); independently prove the proposed local meridional-generator bound before using geometric multiplicity.
3. Check (7)-(8), separating elementary validity from any geometric existence or budget claim.
4. Determine whether any of these source consequences already exists elsewhere; search incompleteness is not novelty evidence.

`check_support.py` was executed locally with Python 3.13.5 and byte-compiled. `checks.json` records 65,051 finite regression assertions across 12 labelled categories. The number is a test count, NOT evidence of universal source coverage. It checks permutations with no singleton support; cycle-rank/defect inequalities for bounded tuples; block movement; exact overlap; and explicit mutation controls. It verifies neither topology, classical theorem imports, source applicability, independent review, nor JC2. The full repository gate and Lean were not run in this connector-based session.

The ledger and PLAN schedule these author claims for review and keep all universal parents OPEN. The two original live documents are preserved by their exact Git blobs in `docs/history/` during the accompanying consolidation. No author proof or numerical probability is an evidence promotion.
