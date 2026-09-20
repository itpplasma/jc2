# Independent Luna audit: normalization-filled end

20 September 2026. Independent audit of the frozen packet, with a separate
check of the two subsequent proof-text repairs. No universal JC2 conclusion
is claimed.

## Frozen input and dependency freeze

- Frozen input commit: `a0d1429d37be06d1a2841bc8a28efc0485c280ab`.
- Frozen author packet blob SHA256:
  `c8eeae96f4411ca2cbd32f2eb63c878ef5c7d6cb740dcd8fc8a4551896a18ea9`.
- Current worktree author packet SHA256 after the two proof-text repairs:
  `0ad3c6510bf154b5c16f73513047477d8f5ed40586f0f339eb814abce6cfe302`.
- The cited finite-normalization dependency
  `168-zariski-main-boundary-class-group.md` is unchanged from the frozen
  commit; its frozen and current SHA256 is
  `24be00d41b65d570708943a678882ff9b5681d33fcae56322c39d154cd15e1c6`.
  Its scoped result supplies the Zariski--Main/open-immersion interface only;
  this audit does not use its unsupported mixed-boundary exclusion.
- The checker is unchanged and was run as a control only. It reports 64
  blowup sequences and 544 exact blowups; it does not certify this theorem.
  The concurrent PLAN/proof-graph edits are metadata, not changed cited
  mathematical dependencies.

## Verdict

VERDICT: PASS (scoped to the repaired current packet; the frozen precursor
needed the exact repair recorded below)

REVIEWED SCOPE: algebraization of the finite complement cover; recovery of the
whole missing set from an affine source; compatible target/source resolution;
full retained/missing exceptional labeling, including mixed crossings and
infinity; norm-level plumbing and retained filling; resolution independence;
and identification of the actual plane-source end with the Hopf `S3`.

The construction is a valid canonical source-end adapter under its stated
actual-Keller hypotheses. It does not identify an arbitrary earlier plumbing
with this adapter and does not prove that a nontrivial marked cover has
non-spherical boundary.

## Reconstruction and evidence

1. `V=A2\D` is a nonsingular complex variety. A transitive degree-`mu`
   permutation representation gives a connected finite topological cover.
   Milne, Theorems 3.4 and 21.3, applies exactly to finite covers of a
   nonsingular complex variety, so Riemann existence gives the finite etale
   algebraic cover and a finite field extension `L`. Finiteness of the
   integral closures over `A2` and `P2` follows from the standard excellent
   finite-type-over-`C` normalization theorem.

2. For an actual Keller application one must use `D` so that
   `F^{-1}(V)->V` is the complete finite etale cover represented by `rho`.
   With that scope condition, Zariski--Main gives the source as an open
   immersion in the full finite normalization `Y`. If `U` is this dense
   affine open, remove the codimension-one components of `Y\U`. The residual
   complement has codimension at least two, and normal Hartogs extension gives
   `Gamma(Y0,O)=Gamma(U,O)`. The induced map `Y0->U` and the inclusion
   `U->Y0` are inverse (separatedness and density), so `U=Y0`. Thus
   `U=Y\M`, with no hidden isolated omitted points. Intersections of a
   retained component with `M` are consequently omitted from the source.

3. Resolve the target boundary `Dbar union L_infinity`, normalize in `L`, and
   resolve the resulting normal surface and its boundary without changing the
   cover over `V`. The resulting smooth `X` has an SNC total boundary and a
   proper birational map `a:X->Ybar`. Since
   `B=(Ybar\Y) union closure(M)` is closed, the full divisorial support of
   `a^{-1}(B)` marks every exceptional component over `B` missing. Components
   over points of `Y\M` are retained; all components over target infinity are
   missing. This is the correct label propagation at retained/missing
   crossings, rather than a rule based only on meridian cycle sizes.

4. A Hermitian norm of the section of an effective SNC divisor has local form
   `u product |z_j|^(2 n_j)`, with `u>0` smooth. At any sufficiently small
   nonzero level, a small radial derivative in a vanishing coordinate is
   nonzero; compactness gives one common threshold. Applying this to the
   target boundary and pulling the norm back to `X` gives a collar whose
   complement is exactly the finite cover of a compact `W subset V`. Nested
   regular neighborhoods therefore give
   `K_miss=X\int N(E_miss)` and its boundary. Adding the neighborhoods of
   retained components is precisely the actual normal-disc filling. The local
   charts correctly distinguish retained/retained, retained/missing, and
   missing/missing crossings. For a Keller source, transverse ramification on
   a retained prime is one, so the normal circle is the primitive retained
   meridian and its framing comes from the complex normal bundle.

5. A common point-blowup resolution compares any two choices. Blowups on the
   missing total transform preserve the outer plumbing boundary; blowups away
   from it alter only the compact complement. The surface-factorization
   theorem used here is Stacks 54.17.1 (`0C5R`/`0C5Q`), whose hypotheses are
   met by the smooth proper birational surface maps in this construction.

6. For actual Keller data, `X\E_miss -> A2_source` is proper birational and
   smooth. After resolving the source-coordinate rational map by blowups on
   `E_miss`, let `pi:X'->X`, let `U'=pi^{-1}(X\E_miss)`, and let `V'` be the
   inverse image of `A2_source` in `X'->P2_source`. Then `U'->V'` is an open
   immersion over `A2_source`, and `U'->A2_source` is proper. Since `V'` is
   separated over `A2_source`, the graph is closed in
   `U' x_{A2_source} V'`; projection of that fiber product to `V'` is the
   base change of the proper map `U'->A2_source`. Hence `U'->V'` is proper,
   so its open image is closed. It is also dense in the nonempty open
   irreducible surface `V'`; therefore `U'=V'`. The complement is exactly the
   total transform of the source line at infinity.

   The morphism `X'->P2_source` is proper birational between regular
   surfaces, hence `X'` is obtained from `P2_source` by point blowups. The
   blowups over the line at infinity preserve the outer boundary, while those
   over affine points do not meet it. The line has self-intersection `+1`, so
   its normal disk bundle boundary is the Hopf `S3`. Blowups used to pass
   from `X` to `X'` are supported on the missing boundary and likewise do
   not change that boundary. This proves `Z_can` is oriented-diffeomorphic to
   `S3` and supplies the relative product collar at the source end.

## First gap in the frozen precursor and exact repair

FIRST BAD BRIDGE: In the frozen packet (SHA256 beginning `c8eeae…`), the
sentence asserting that properness of `X\E_miss -> A2_source` makes its
inclusion in the full inverse image both open and closed was unsupported.
It is the first nontrivial gap in the source-end identification, not a
counterexample to the construction.

REPLACEMENT ARGUMENT: The current packet (exact SHA256
`0ad3c6510bf154b5c16f73513047477d8f5ed40586f0f339eb814abce6cfe302`) gives
the graph argument checked in item 6: closed graph by separatedness, proper
projection by base change, then proper open immersion = closed immersion;
density gives equality. The changed blowdown wording is also correct: a
proper birational morphism from a regular surface to `P2` is equivalently a
composition of blowdowns, with the source obtained from `P2` by point
blowups. No further substantive repair remains in the current packet.

CONDITIONAL SUFFIX THAT SURVIVES: The canonical plumbing and all local
crossing controls survive even without actual Keller data. The `S3`
identification survives exactly when the cover and labels arise from an
actual polynomial Keller source satisfying the complete-cover condition over
`V`; it is not an assertion for an arbitrary marked cover.

UNNECESSARY DEPENDENCIES: The class-group/ramification conclusion in the
 cited R30 packet is not used. Determinant or first-homology computations are
 not used to recognize `S3`. The Python checker is only a mutation/control
 oracle for the displayed plumbing rules.

NON-CLAIMS: No universal exclusion of `Z_can=S3` for nontrivial admissible
marked covers; no identification of a previously chosen Dehn filling from
passports alone; no source-independent sphere obstruction; and no JC2
conclusion.

REOPENING CONDITION: Reopen if a proposed application omits the complete
finite-cover condition over `V`, labels only cycle sizes rather than the full
normalization primes, uses a non-primitive retained slope, or changes the
missing-set rule at a mixed crossing. A universal C obstruction still needs a
separate proof.

Output: `research/frontier-global-20260920/C/04b-luna-independent-end-review.md`.
