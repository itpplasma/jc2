# Independent terminal-sector composition audit

VERDICT: PASS (scoped to the stated complete pairwise-disjoint sector)

REVIEWED SCOPE:

I froze and reviewed the composition
`codex-final-pairwise-disjoint-union.md`, SHA-256
`5cebb0dc8f526a6c8085c11d11366d1e1b5e4d6809aa8a5890177d400d0900af`.
The consumed review/source hashes are:

* C242 coordinate/component reduction:
  `5510541acde863babfbc1cca3ade5269a7a9b6b35ef61c5eb40efea9f37c8fee`;
* C234 actual common-pencil/nodal monodromy:
  `7dd1c905944a8e365ba77a10c5917402b505f8685242b98bcfae20f82774c61b`;
* C250 actual noncoordinate ADE template:
  `e3c9c4622166043ee85d61347d4879dfcdd4d966c7c2ba29223f964b4f3e2f73`;
* C253/C254 uniform actual based adapter and review:
  `1878a71585d28f500ce4ea0a8a6b783bdeb305ccae5ab4dc6e276b02779d6f3c`,
  `418cf616615ea8c43b97e4dce84e59942e75f27b96a444e5a25ffe81288cf052`;
* C270/C272 A-even consumer and composition:
  `26539e0205c83d52bafe08bd31506d1195f05596cb1fa62c0aaef56bb2cf695e`,
  `59fd7aff967370bd56558de0eab9fd0f31f0ea713293041e6ba00fea0e161a38`;
* C255/C257 corrected E8 producer and review:
  `30f0fd62c28318c02f16fd45296c66707c7bf682372d2904647b97a45e0ec996`,
  `f839680944f25142945d1b2d64802ae7950db3985fd4061978419179d397fc7f`;
* C261 E8 source composition:
  `cb79373b95954350188dda39de4f1f6ee1f6c0ce00ee7d3caf654a3bb640f438`.

FIRST BAD BRIDGE: none in the claimed sector.

CASE AUDIT:

1. If `h>=3`, C242 applies to the complete reduced nonproper set itself,
not to a selected subunion. Pairwise disjoint A1 normalizations force all
components to distinct fibers of one polynomial `H`; its reviewed
all-translates-reduced/one-place argument makes the three-or-more case a
coordinate pencil. C242’s first clause then applies because, after the
polynomial target-coordinate automorphism with first coordinate `H`, the
complete nonproper set is contained in a finite union `{p in E}`. The
proper-over-the-complement hypothesis is precisely the complete-nonproper
hypothesis used there, and gives degree one, contradicting `mu>1`.

2. For `h=2`, C234 supplies the actual common pencil and its exhaustive
coordinate/noncoordinate alternative. In the coordinate alternative, the
same target-coordinate change puts both nonproper fibers in finitely many
`p`-fibers. This is exactly C242 §1; no `h>=3` premise is being reused.

3. In the noncoordinate alternative, C250 is an actual geometric theorem:
the two selected fibers have `N` nodes each and their actual vanishing
systems are one connected `A_(2N)`, `E6` (only `N=3`), or `E8` (only
`N=4`) template. It supplies the complete one-ended page and actual
configuration required by the three consumers; it is not an abstract graph
promotion.

4. The A-even branch is covered for every `N>=1`. C270’s ribbon calculation
and C272’s reviewed adapter give a common based frame, literal same-colour
positive branch pairs, and the original-source Euler identity
`d0+d1=mu+1`, while endpoint support gives
`d0+d1 <= |Fix(s)|+|Fix(t)| = mu`. The `N=1`/`A2` endpoint is explicitly
handled by the two endpoint relations; it does not require an internal
vertex or four distinct nodes. C201/C202 and C31/C126 are consumed on the
actual complete source, so this is the required contradiction for `mu>1`.

5. C253/C254 transfer the literal common section/tail frame to every actual
E6 template; C235--C241’s reviewed E6 support/Euler consumer therefore
applies with `N=3` and yields the same `d0+d1=mu+1` versus `<=mu`
contradiction. The consumer explicitly does not rely on the special quartic
equation after the actual ribbon adapter.

6. C255/C257’s repaired finite-action carrier theorem applies to the actual
E8 frame supplied by C253/C254, and C261 recomputes the source ledger for
`N=4`: `chi(complement)=7`, `chi(D_i^smooth)=-7`, four nodes on each, so
`1=d0+d1-mu`. Its corrected carrier result gives
`|Fix(s)|=|Fix(t)|=mu/2`; hence `d0+d1<=mu`, contradiction. The complete
support hypothesis is used exactly here to invoke the original C31/C126
retained labels and source Euler identity.

The alternatives are therefore exhaustive: `h>=3`; or `h=2` coordinate;
or `h=2` noncoordinate followed by exactly one of A-even/E6/E8. Every
noncoordinate consumer is conditional on the same actual complete pair and
source interfaces supplied by C250/C253/C254/C201/C202; no selected-subunion
or reconstructed-source shortcut is used.

CONDITIONAL SUFFIX THAT SURVIVES:

The result is the terminal exclusion of a complete reduced nonproper divisor
of a Keller map of degree `mu>1` when it has at least two pairwise disjoint
irreducible A1-normalized components. The proof does not produce a universal
classification of arbitrary curve pairs.

NON-CLAIMS:

This does not cover one irreducible component, intersecting components,
components not normalized by A1, a disjoint subunion of a larger divisor,
or unrestricted JC2. It also does not infer target group/source records from
an abstract ADE graph. Degree-one maps are outside the theorem’s `mu>1`
hypothesis (the imported consumers separately handle that edge where used).

UNNECESSARY DEPENDENCIES:

The terminal packet needs no C255/E8 checker as a proof premise beyond the
reviewed finite-action theorem; its exact checker is regression evidence only.
Likewise the C270 checker is bounded evidence for the all-N ribbon formulas,
not the all-N proof itself.

REOPENING CONDITION:

Reopen if “complete nonproper divisor” is weakened to a selected subunion,
if C242’s coordinate-fiber properness input is unavailable, or if C250 gives
only an abstract incidence graph rather than the actual connected template.
No repository or Git state was changed by this review.
