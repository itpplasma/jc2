# Provenance and novelty boundary — general p,q carry programme

11 September 2026. This file records the mathematical and computational
lineage of the current programme. It deliberately separates inherited prior
art, repository derivations, computational conjecture mining, and novelty
status. It is not an independent review and not a historical novelty proof.
See `LITERATURE.md` for the scoped bibliography.

## 1. Inherited mathematical inputs

The following are prior art and must not be presented as repository novelty:

* approximate roots, generalized Tschirnhausen transformations and
  Newton-Puiseux/root-configuration methods (Abhyankar--Moh, Moh, Russell);
* degree reduction and valuation/root-configuration techniques in the plane
  Jacobian problem (Moh and successors);
* reduction of the plane Jacobian problem to canonical polynomial systems and
  analysis of those systems (Guccione--Guccione--Valqui);
* the modern degree-pair frontier and the `(72,108)` residual sector
  (Guccione--Guccione--Horruitiner--Valqui);
* Groebner/exact-algebra analysis of special canonical systems
  (Ramirez--Valqui);
* exact certificate and computer-assisted exclusion culture for the 2026
  `(72,108)` frontier (Helali and independent contemporary implementations).

The repository uses these as context and upstream constraints, not as evidence
that any new identity below is historically novel.

## 2. Repository derivation lineage

All statements in this section are AUTHOR PROOFS unless a separate independent
review record says otherwise.

### Universal block structure

The normalized expansion

    A = D^p + L D + E,
    S = sum_r a_r A^(r/p)

was reorganized into block numerators `F_k`, with monomials indexed by

    k = (p-1)i + p j - r.

This all-column rule is a direct binomial derivation; the repository does not
claim that the formula itself is historically new.

The following exact structures were then derived in this repository:

* `generating-function.md`: one formal Laurent generating function packages all
  normalized blocks;
* `differential-chain.md`: `partial_L F_k = partial_E F_(k+1)`;
* `proof.md`: the p,q-independent boundary syzygy
  `F_p = -(L/p) F_1`;
* `ladder-operator.md`: a mixed higher differential/block-shift operator that
  contains the previous differential relations as low-order cases;
* `order-lower-bound.md`: a safe actual-Laurent first-tail lower-bound theorem,
  written specifically to avoid the false leading-degree proxy recorded in
  `actual-first-orders.md`;
* `quotient-hankel.md`: the Euclidean quotient chain and degree drop for Hankel
  defects of consecutive quotient polynomials.

Relevant reachable commits on the current lineage include:

* `0eccb012570f9eb758cd9f023eed3298bcb14df2` — package the universal block
  generating function;
* `65070248d8571c74e6f202f0292fa0e1c2d3a88f` — extract the Euclidean
  quotient-Hankel skeleton;
* `74db43ce1a3e95b2391d606dc58a484b5a8c9581` — prove the universal mixed
  block ladder operator;
* `38e0375c368d0eb3d83bdd9ee5598e69128f9474` — prove the safe p,q first-tail
  lower bound;
* `0d6a6d0a524eb6ba6647c93488cf48904704b035` — exact replay for the ladder
  and safe-order theorem.

### Current p=6,q=9 frontier

The later hard-coded `6,9` work is retained as a testbed, not confused with the
universal theorem. The current sequence is:

* `d0c81b2b43db868a2cb317f771eccdd987ebe5e0` — derive the first genuinely new
  remainder equation beyond the redundant quotient boundary;
* `91a22304ade3ce538c3dfc757f3f6c14a1d81c45` — exact replay of the relevant
  block identities;
* `ff0a3149af4ef409739b1d740cfe143830bb9386` — isolate the third Euclidean
  remainder `R3=LN-DQ` as the only new state at that stage and prove a
  tail-forced sub-beta degree drop;
* `3a04df03d21870c0dc0df1b2fdc7f13745ce6dc0` — record the dual-track frontier
  and guardrails.

The key scoped conclusion is NOT a JC2 theorem. It is that, at the current
`(beta,s)=(9,7)` frontier, the quotient state has collapsed to

    Pi, N, Q + one new remainder R3,

and the tail equations force an additional degree drop unavailable from
ordinary Euclidean division alone.

## 3. Computational-data provenance

The finite-field block-pattern searches are conjecture-mining only.

The completed pilot retained 33,408 sampled systems over prime 1009, with full
rank and no modularly consistent tail relation in the sampled grid. The raw
campaign artifacts are receipt/hash controlled. Its purpose is to identify
candidate order patterns and exceptional strata, not to prove
characteristic-zero exclusions.

The larger 4,089,600-system campaign completed on scluster job 2617935 and
acluster job 21750374. All 1,704 compressed artifacts passed sidecar/hash
verification. The merged bounded summary is committed in
`search/massive-summary-20260911.json`; raw order vectors remain at the
cluster roots recorded in `search/massive-launch.json`. The reducer found two
modularly consistent records, both in the same sparse beta=3 family. The exact
replay checks their finite search rows and then finds the first omitted
negative-tail coefficient at order 25, \(-7/384\), for every exact test value
of \(c\). They are therefore truncated-tail controls, not full scalar
survivors; no source-descent branch remains to test. No finite-field result is
promoted to characteristic-zero or JC2 evidence.

The repository explicitly preserves the false leading-degree proxy in
`actual-first-orders.md` as a refutation control. That failure is binding:
negative powers of nonmonomial `D` have infinite Laurent tails, so nonnegative
leading t-degree does not imply absence of earlier negative coefficients.

## 4. Targeted novelty audit performed 11 September 2026

A targeted search was performed against:

* Abhyankar--Moh and Moh approximate-root/root-configuration literature;
* Russell and later approximate-root treatments;
* Guccione--Guccione--Valqui canonical-system papers;
* Guccione--Guccione--Horruitiner--Valqui degree-frontier work;
* Ramirez--Valqui Groebner analysis;
* the 2026 `(72,108)` exact-exclusion literature/artifacts.

No exact published match was located in those sources for the combined package

    universal block generating function
      + differential chain
      + mixed ladder operator
      + Euclidean Hankel defect recursion
      + tail-forced extra remainder degree drop.

Nor was an exact match located for the current statement that `R3=LN-DQ` is
the only new Euclidean state at the specified `6,9` boundary together with the
specific tail-forced sub-beta drop.

This finding must be reported only as:

> No exact match was located in the scoped literature search performed on
> 11 September 2026.

It must NOT be promoted to:

> This is historically new.

Before publication, the load-bearing identities require a lemma-by-lemma audit
against the full Moh 1980--83 papers and adjacent approximate-root literature,
preferably by a human expert independent of the derivation.

## 5. Claim-status table

| Object | Status in this repository | Prior-art boundary |
|---|---|---|
| Approximate-root decomposition | inherited/classical | Abhyankar--Moh, Moh |
| Canonical scalar polynomial system | inherited | Guccione--Guccione--Valqui |
| Block rule `k=(p-1)i+pj-r` | independently rederived | elementary expansion; no novelty claim |
| Universal block generating function packaging | author proof | no exact match located in scoped search |
| Differential block chain | author proof | no exact match located in scoped JC search |
| `F_p=-(L/p)F_1` block syzygy | author proof | no exact match located in scoped search |
| Mixed ladder operator | author proof + exact replay | no exact match located in scoped search |
| Euclidean quotient/Hankel degree-drop framework | author proof | generic Euclidean identities are elementary; JC packaging no exact match located |
| Safe p,q tail-order theorem | author proof + refutation control | specifically replaces a false proxy |
| `R3`-only current state and tail-forced extra drop | scoped author proof | no exact match located in scoped search |
| Universal JC2 consequence | NOT proved | original problem remains open |

## 6. Authorship, automation and verification boundary

The research was developed in repository-owner-directed AI-assisted sessions and
committed through the connected GitHub workflow. AI assistance does not count as
independent mathematical review. Exact symbolic or rational checkers are
self-replay unless explicitly authored and audited independently from the proof
source.

Unsigned Git commits are transport/provenance records, not cryptographic proof
of mathematical authorship. The commit graph, source hashes, checker outputs and
frozen countercontrols are retained so that a later paper can reconstruct which
claims existed at which point.

## 7. Copyright and source-use rule

External papers and repositories may be read and cited. Their proof prose,
source code, tables and copyrighted manuscript material must not be copied into
this repository unless the applicable license explicitly permits the intended
reuse and attribution is recorded. Mathematical facts may be independently
rederived and cited to their original sources. Public computational artifacts
are controls unless their licensed code is deliberately imported with a clear
license/provenance record.
