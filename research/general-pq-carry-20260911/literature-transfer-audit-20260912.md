# Literature transfer audit for the JC2 terminal producer/globalization gap

12 September 2026. This is a **transfer-oriented research audit**, not a historical priority certificate and not a substitute for `LITERATURE.md`. It records what specific pieces of the literature can plausibly help the current terminal gaps, what they do **not** prove, and the exact translation tasks that would be required before they can enter the repository proof graph.

The current repository target remains original unrestricted JC2. External sources are inputs only at their verified scopes.

## 1. Why this audit exists

The live direct route has reached a familiar boundary:

- local/approximate-root equations are very strong;
- many fixed and family-level strata are closed;
- exact formal/Kummer survivors can still evade finite-row tests;
- the missing implication is attachment/globalization back to an **actual polynomial Keller pair in the original plane**.

The literature contains several mature languages for exactly the geometry at infinity—approximate roots, characteristic sequences, meromorphic contact, dicritical series, nonproper value sets, one-place-at-infinity theorems and rational-fibre criteria. The efficient question is not “has someone already proved our theorem?” The answer located in this audit is no. The useful question is which of those languages can expose a new invariant at G0/G1 and which merely rename the same hard core.

## 2. Foundational approximate-root / characteristic-sequence programme

### 2.1 Abhyankar–Moh and Moh

Repository `LITERATURE.md` already records the foundational sources:

- S. S. Abhyankar and T. T. Moh, *Newton-Puiseux expansion and generalized Tschirnhausen transformation I*, J. Reine Angew. Math. 260 (1973), 47–83.
- S. S. Abhyankar and T. T. Moh, Part II, J. Reine Angew. Math. 261 (1973), 29–54.
- S. S. Abhyankar and T. T. Moh, *Embeddings of the line in the plane*, J. Reine Angew. Math. 276 (1975), 148–166.
- T. T. Moh, *On the concept of approximate roots for algebra*, J. Algebra 65 (1980), 347–360.
- T. T. Moh, *On two fundamental theorems for the concept of approximate roots*, J. Math. Soc. Japan 34 (1982), 637–652.
- R. Biggers, T. T. Moh, M. Fried, *On the Jacobian conjecture and the configurations of roots*, J. Reine Angew. Math. 340 (1983), 140–213. DOI: `10.1515/crll.1983.340.140`.

**Transfer value:** high for G0. These works are the right reference for converting approximate-root data into characteristic/root-configuration data at infinity.

**Non-transfer:** the mere existence of an approximate root, a value semigroup, or a conductor formula is classical and cannot be used as a novelty or terminal step.

**Concrete task AM-1:** construct a lemma-level dictionary

    repository D-adic digit state
      -> Puiseux/characteristic sequence of the attached source branch
      -> characteristic-pair count / value semigroup / conductor.

The output must preserve moving `D`, multiple active digits, zero/discriminant strata and the actual source character. A dictionary only for the old beta5 regression cases is insufficient.

### 2.2 Abhyankar et al. 1994 — semigroup conductor and two characteristic pairs

S. S. Abhyankar, M. van der Put, W. Heinzer, A. Sathaye, *Some remarks on the Jacobian question*, Proc. Indian Acad. Sci. Math. Sci. (1994).

The published description states that the notes include the Galois case, some bivariate cases including the two-characteristic-pair case, the Taylor Resultant Formula, and the Semigroup Conductor formula. See:

`https://research.rug.nl/en/publications/some-remarks-on-the-jacobian-question`

**Transfer value:** use the solved low characteristic-pair sectors as a classification target. If the repository’s residual state can be shown to have at most the solved number of characteristic pairs, this is potentially terminal for that branch.

**Non-transfer:** conductor size alone is not enough. The repository already has exact nodal/cuspidal/semigroup controls with the same bookkeeping but no contradiction.

**Concrete task AM-2:** determine whether the source-character finite-support theorem plus the two endpoint order bounds uniformly cap the characteristic-pair count of a G0 survivor. If yes, match the exact hypotheses of the classical theorem. If not, produce an explicit repository state with arbitrarily many admissible pairs and stop using pair count as the invariant.

### 2.3 Abhyankar 2008 Parts I–III

- S. S. Abhyankar, *Some thoughts on the Jacobian Conjecture, Part I*, J. Algebra 319 (2008), 493–548, DOI `10.1016/j.jalgebra.2006.03.051`. The abstract states the two-plus-epsilon characteristic-pair case.
- Part II, J. Algebra 319 (2008), 1154–1248, DOI `10.1016/j.jalgebra.2007.02.056`, develops the Jacobian Method and Degreewise Newton Polygon.
- Part III, J. Algebra 320 (2008), 2720–2826, DOI `10.1016/j.jalgebra.2008.05.025`, develops the three-minus-epsilon preparation.

**Transfer value:** high as a guide for the representation of G0. The repo should classify by characteristic complexity rather than continue a beta/balance case tree once a dictionary exists.

**Concrete task AM-3:** test whether the current “number of active source characters / support width / Newton area” invariant can be proved equivalent or monotonically related to the characteristic-pair complexity used by Abhyankar. A strict decrease would give the recursion that the current row-by-row programme lacks.

## 3. Laurent group actions and mixed leading forms

Y. Chang and L. Wang, *On group structure associated to Jacobian pairs with mixed leading forms*, J. Pure Appl. Algebra 119 (1997), 1–11, DOI `10.1016/S0022-4049(96)00024-2`.

The abstract states that, after Abhyankar’s mixed-leading-form reduction, part of the Laurent-series coefficients become invariants of a group action, and that this recovers several Moh results.

**Transfer value:** potentially high for the source/Kummer character problem. The current repository already has literal character projectors and source actions; the literature suggests some Laurent coefficients may be invariant for structural rather than accidental reasons.

**Concrete task CW-1:** write both actions on the same normalized Laurent/Puiseux coordinate and prove or disprove a dictionary between

    Chang–Wang group-action invariants
    <-> repository source/Kummer projector coefficients.

A citation without this dictionary has no proof value. If the actions differ because one is a source normalization and one a cover deck action, record the exact mismatch.

## 4. Meromorphic contact and Jacobian factorization

S. S. Abhyankar and A. Assi, *Jacobian of meromorphic curves*, arXiv:`math/9901098` (1999). The abstract states that the contact structure of two meromorphic curves gives a factorization of their Jacobian.

**Transfer value:** potentially high for the saturated-balance `Sigma` route and repeated-factor valuations.

The repository currently has:

- exact `Sigma=N^2-HQ` / `Z=NQ-6HR` transport identities;
- scalar-coincidence divisibility;
- a non-scalar one-row gcd obstruction;
- a conditional two-Sigma-order repair forcing `T*rad(T)|D`.

**Concrete task AA-1:** express the exact repository saturated branch as a pair of meromorphic curves in the Abhyankar–Assi framework and compute their contact factors. Determine whether the coefficient called the Sigma resonance is one of the literature contact factors. The desired output is either

1. a theorem producing the missing second independent Sigma order/contact condition, or
2. a proof that the literature factorization is equivalent to the existing one-row gcd statement and gives no new leverage.

Do not keep this lane alive if it only renames `gcd(G,G')|K_rho`.

## 5. Dicritical series and nonproper value sets — primary G1 transfer

Nguyen Van Chau, *Note on the Jacobian condition and the non-proper value set*, Ann. Polon. Math. 84 (2004), 203–210, DOI `10.4064/ap84-3-2`; preprint arXiv:`math/0305088`.

For a nonsingular polynomial map `f=(P,Q):C^2 -> C^2`, the paper proves that if the nonproper-value set is nonempty, it is a curve with one point at infinity. It describes its irreducible components via dicritical Newton–Puiseux series. The paper also records that components can be polynomially parameterized with degree ratio inherited from `deg P : deg Q`.

Primary links:

- `https://arxiv.org/abs/math/0305088`
- `https://doi.org/10.4064/ap84-3-2`

### Why this is directly relevant

The repository’s G1 problem is **not** merely to show that an auxiliary Kummer expression is regular. It is to prove that the complete source-attached retained element belongs to the original plane fixed field. A nontrivial forbidden projector or unavoidable interior pole should therefore be investigated as a possible witness of nonproperness/dicritical behavior of the actual map.

### DISCOVER target NV-1 — dicritical fixed-field bridge

For an actual residual Keller pair and its exact complete retained element `T`:

1. assume one forbidden source/Kummer projector of `T` is nonzero, or an affine pole survives;
2. construct from the **actual attached branch**, not from an arbitrary auxiliary cover, a dicritical series `phi(x,xi)` of `(P,Q)`;
3. identify the induced component of the nonproper set;
4. use the one-place-at-infinity form, inherited degree ratio and both endpoint characteristic data to derive contradiction/degree loss;
5. conclude projector vanishing / `T in C(x,y)`.

The first unsupported implication is step 2. That is where an agent should work. Do not cite the nonproper-set theorem before constructing the actual dicritical series.

### Hostile control requirement

The repository’s Kummer examples show that endpoint power symbols, endpoint regularity and source invariance can hold on auxiliary covers while plane-field membership fails. Any proof of NV-1 that also proves those auxiliary examples is wrong. The actual Keller-map attachment and the polynomial-map nonproper set must enter explicitly.

## 6. One place at infinity and rational-fibre consumers

### 6.1 One place at infinity

Abhyankar–Moh theory implies strong inversion results when a coordinate/fibre has one place at infinity; a modern expository source is L. F. Mello and F. Xavier, *Dynamics, points and places at infinity, and the inversion of polynomial self-maps of R^2*, Expo. Math. 38 (2020), which recalls the complex statement.

**Transfer value:** consumer only. If G1/characteristic analysis proves that the relevant `P`-fibre has one place at infinity in the required sense, use the theorem. Do not assume one-place behavior merely because the nonproper set itself has one point at infinity.

### 6.2 Simple rational polynomials

Lê Dũng Tráng, *Simple Rational Polynomials and the Jacobian Conjecture*, Publ. RIMS 44 (2008), 641–659, DOI `10.2977/PRIMS/1210167339`, proves JC2 under the assumption that one polynomial has generic rational fibres.

Primary link: `https://ems.press/journals/prims/articles/2155`.

### 6.3 Rational pencils

Nguyen Van Chau, *Pencils of irreducible rational curves and plane Jacobian conjecture*, Ann. Polon. Math. 101 (2011), 47–53, DOI `10.4064/ap101-1-5`, gives invertibility criteria from irreducibility/rationality of the pencil curves `aP+bQ=0`.

**Transfer value:** high-end consumer, low producer value. The current generic-fibre node gives useful formulas but no N-free genus-zero bound. Use these theorems only if a new G1 invariant forces rationality/one-place structure; do not create a new lane whose only target is “prove genus zero somehow.”

## 7. Standard pairs / complete chains and the external next frontier

### 7.1 Guccione–Guccione–Valqui / Horruitiner

- J. A. Guccione, J. J. Guccione, C. Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, J. Algebra 471 (2017), 13–74, DOI `10.1016/j.jalgebra.2016.08.039`.
- J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, *Some algorithms related to the Jacobian Conjecture*, arXiv:`1708.07936`.

The algorithm paper constructs admissible complete chains and enumerates possible corners/degree data in bounded regions.

**Transfer value:** front-end/exhaustiveness and stress testing. Do not duplicate complete-chain enumeration inside the D-adic tail programme unless a new invariant can be transported through the chain.

**Concrete task GGV-1:** for a candidate G0/G1 family theorem, state exactly which standard-pair/complete-chain hypotheses imply the repository’s residual two-line inputs. Verify this once. Do not rerun fixed-degree chain enumeration as a substitute for the universal producer.

### 7.2 Public `(75,125)` frontier

W. Strinz, *Carrier degeneration at the degree-(75,125) frontier of the plane Jacobian problem*, draft 22 August 2026:

`https://github.com/wstrinz/plane-jacobian-75-125/blob/main/paper/MANUSCRIPT.md`

The manuscript’s own scope statement is highly relevant: it has exact K3/K4/K5 carrier/root-jet obstructions and an unconditional fixed-degree front-end reduction, but the normalized carrier has **not been attached to the actual standardized pair**; deeper-contact strata remain nonempty and positive-dimensional.

**Transfer value:** this is the best public adversarial comparison for our planning. It independently shows that “strong local carrier equations” and “actual pair attached to carrier” are different theorems.

**Stress rule:** every purported universal G0/G1 theorem should be tested on the `(75,125)` carrier geometry. If it only closes already-small support cells or assumes the missing attachment, it has not advanced unrestricted JC2.

## 8. Historical warning: ramification at infinity is the hard core, not paperwork

L. O. Rodríguez Díaz, *On the origin of the Jacobian conjecture*, Comptes Rendus Mathématique 364 (2026), 363–370, DOI `10.5802/crmath.831`.

The paper identifies the flaw in Kraus’s 1884 attempted proof and states that its root remains the principal obstacle to algebro-geometric approaches: controlling ramification at infinity.

Primary link:

`https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.5802/crmath.831/`

**Planning consequence:** the repository should not judge progress by the number of local obstructions. It should judge whether the actual global ramification/attachment/fixed-field gap is shrinking.

## 9. Why a standalone conductor/semigroup lane is not recommended

The repository already contains exact semigroup/conductor countercontrols showing that canonical degree, conductor and ramification bookkeeping can balance without contradiction. Modern work on Abhyankar–Moh semigroups also illustrates substantial conductor flexibility; for example:

E. R. García Barroso, J. I. García-García, L. J. Santana Sánchez, A. Vigneron-Tenorio, *Conductors of Abhyankar-Moh semigroups of even degrees*, arXiv:`2209.04232`.

**Conclusion:** semigroup/conductor data remain useful as coordinates/invariants inside an actual determinant-one/dicritical argument, but should not receive another independent proof lane unless a new strict inequality tied to the fixed Keller map is produced.

## 10. Literature-to-proof translation queue

This queue is ordered by expected proof leverage, not historical importance.

### L1 — Dicritical fixed-field attachment

Owner: geometry worker.

Deliverable: actual construction or impossibility theorem linking a nonzero complete-tail projector/pole to a dicritical series of the original `(P,Q)`. Sources: Nguyen 2004 + repo Keller/Kummer controls.

### L2 — Characteristic-sequence dictionary

Owner: producer algebra / expansion worker.

Deliverable: exact map from `D,C_h,R_k` and source weights to Puiseux/characteristic data, including moving `D` and discriminant strata. Sources: Abhyankar–Moh, Moh, Biggers–Moh–Fried, Abhyankar 1994/2008.

### L3 — Laurent group-action dictionary

Owner: algebra/geometry bridge worker.

Deliverable: theorem identifying or separating Chang–Wang invariants and repository source/Kummer projectors.

### L4 — Meromorphic contact versus Sigma

Owner: Sigma worker.

Deliverable: either a second independent transport/contact equation or a proof that Abhyankar–Assi gives no more than the existing gcd obstruction.

### L5 — Rational-fibre terminal consumers

Owner: reviewer only after L1/L2 progress.

Deliverable: exact hypothesis check for Lê/Razar/Nguyen pencil theorems; do not activate before actual genus/rationality information exists.

## 11. Source-status discipline

- Classical/published theorem scope must be checked before import.
- Public 2026 repositories/preprints are stress tests and provenance comparisons, not automatically trusted terminal inputs.
- “No exact match found” is not a novelty proof.
- Do not copy proof prose/code/certificates from external repositories unless licensing and provenance are explicitly handled.
- A literature theorem that merely changes vocabulary without supplying a new invariant does not count as a route change under `AGENTS.md`.

## 12. Bottom line

The literature supports a **representation change**, not a shortcut theorem:

    D-adic/source-character producer
      -> characteristic/Puiseux data
      -> actual dicritical/nonproper attachment
      -> source/Kummer fixed-field annihilation
      -> plane-field membership
      -> existing Keller-kernel/pole consumer.

That is the literature-informed route worth testing. If the actual dicritical attachment cannot be constructed, record that exact failure and diversify. Do not compensate by adding more local jet equations.
