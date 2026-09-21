# Global E6-contact composition audit

Date: 2026-09-21.  This is a scoped proof audit; no repository or Git files
were changed.

## Frozen inputs

- Packet `/tmp/astra-e6-arbitrary-contact-union-extension.md`:
  SHA-256 `8cb33c3e0c2a4bd4df96098cfe433005e84a17b9f7e1be3254b4232149c3e663`.
- Research source reviewed read-only at commit
  `f1f01004b690dfbdda3fd1ada71b84a79ad0eec1`.
- Generic ordinary/first-E6 core geometry C162/C163:
  `c0a32a71a68b018ea63c831f53a934584ec9731c326e432ae39a62735b24ce6d` /
  `387039c37468286f92fbd9c6e9f7f285688f02f58d192628d6c8256436cee12c`.
- Mutual perturbation geometry C171/C172:
  `677438419c2b3fe15b64c7626b9a68e41a10ea5d1461e933d632a5ce071c06f2` /
  `a1ad04eac6a74c1d4bc053eeee123e7f940258ad2a7858710b39f97a9f8ba92a`.
- Branch-product local/global interfaces C168--170:
  `36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f`,
  `0dfcaff456748fb88667b0c7808bb983f82b553bbb0e3cc1f42630e5dcdf4585`,
  `b5c63a51379828cd3623c87731dbe9cfa8029ba51bfb9422bb56bbb432887374`.
- First-E6 local/core arithmetic C106/C107 and C160/C161:
  `21c554eb30fcbb02274f373b2791a8536522d3a7db2d2ba694c3f583407390b3`,
  `f0f9f75c40102f483db067214666923e9e5bdc03a9e5a696173be75c78c5d372`,
  `ba11b760ba12b200651530ff9793262bfe37211548b529ecc1d859bfb8be9f3b`,
  `e253559a4d5049c05fa030d9ec27a78c42922e18955fd802b961eb13f7754472`.
- Nonmonic adapter C175/C176:
  `7313ca1048c8f21e05bd742be964fb69c6d15965feb6dd4f96a1766fe6b938d2` /
  `a27abe543e33cad082f2b8784700bb2721d6f05876ac247184492219f31bbd33`.

The local knot-kernel/retention, triple-test, and Euler correctness are not
re-audited here; their imports remain conditional on the separate review.

## Verdict

**PASS, scoped to the global geometry/composition interface and conditional
on those local/source contracts.**  I found no unsupported global bridge in
the stated scope.  The packet does not claim—and this report does not grant—
an unconditional source or full singular-union isotopy.

## Common collar and individual E6 branch transport

The perturbation chooses a small shift in the finite-good locus while the
straight segment stays in the coincidence-free `T_0`; full-union transport
through finite bad strata is not used.  The resolved infinity family is
constant on this segment, and the selected balls contain every original
intrinsic or mutual point.  Compactness therefore leaves the exterior
smooth and disjoint.

On each boundary sphere the analytic branch links are labelled, smooth, and
disjoint.  One common collar isotopy is chosen first.  For each individual
branch, including a first-E6 branch, the packet then uses literal vertical
translation near the singular point, a branch-tangent field on the smooth
annulus, and the prescribed common field on the collar.  Partition-of-unity
patching gives a pair isotopy agreeing with that same collar.  An E6 has one
analytic branch; its two slice meridians are later tests, not separate link
components.  This is an individual branch-pair identification, not an
isotopy of the mutually singular union.

For the E6 germ the inner map is literal translation and the root marking
obeys

    nu_epsilon(a,b) = nu_0(a,b-epsilon_i).

Thus the local knot-group identification intertwines the literal root
epimorphism onto the standard B4 image.  Collar interpolation outside the
inner germ changes only the chosen connector/basepoint paths (simultaneous
conjugation); it does not replace this root marking by an abstract B4
isomorphism.  The C171/C172 exterior flow, including the resolved infinity
boundary and normal bundles, supplies the matching global connectors.

## Action and retained-label composition

With the local quotient/retention theorem accepted at its stated C126
interface, C168--170 gives the perturbed representation
`rho_epsilon:G_epsilon -> Sym(Omega)` with image equal to the original
source image.  The E6 factor is transported as a knot-group action first;
only then is the generic B4 root image used.  Since the generic E6 local
image lies in its genuine marked component core and C106/C107 supplies the
literal B4 root image, the original E6 factor also annihilates the root
kernel.  No global tuple-root factorization is inferred.

The actual E6 triple test is formed from three lifted standard half twists
of that B4 image in the original local frame.  The common deletion diagrams
and peripheral retention identify it with the generic core's triple test.
Other branch factors preserve it.  This is the exact input needed by
C160/C161 and C164/C165; no equality of mere cardinalities is substituted.

## Generic jointly generating cores

C162/C163 supplies a sufficiently generic shifted union with actual marked
`B_(n_i)` cores, full own-centralizer loops, all ordinary/E6 local paths,
and a common monic-fibre lollipop system jointly generating the generic
complement.  The ordinary different-shape prerequisite is now discharged
by C156/C157 (SHA-256 `78b4c9...` / `76a919...`), while the first-E6
root/peripheral contracts remain the explicit C129--139 imports.  The
transport uses these target cores only to form representation-level maps

    B_(n_i) -> G_epsilon -> Sym(Omega).

Their images jointly generate the original transitive source image by the
global image equality.  No `B_(n_i)` subgroup of the original complement is
claimed, and no source cover is transported to the generic target.

## Nonmonic coefficients

For one component `f_i=a_i g_i`, target dilation sends `D_(f_i)` to
`D_(g_i)` and divides `f_i(t)+xt+y` by `a_i`, leaving its literal roots
unchanged.  This preserves the first-E6 germ, root image, centralizer data,
and triple tests for that individual witness.  The dilation is never applied
simultaneously to the union.  C175/C176 independently establish the common
coordinate infinity ledger, no-escape, separated-core, and normalized
common-fibre arguments for nonzero leading coefficients; those arguments
use degree/leading data and fixed finite germs, so the first-E6 extension
adds no new infinity term.  Hence the packet's nonmonic scope is valid at
the stated individual/common-coordinate boundary.

## Composition boundary and first unsupported claim

The construction does not establish the local knot quotient, longitude
retention, E6 triple orbit inequality, or original-source Euler ledger; all
are imported conditionally from the separate C168/C169 and C164/C165 lines.
It also does not construct a Keller source over the generic perturbation.
The only geometry supplied here is the common exterior/collar and separate
individual-branch data needed to transport the action and labels.

If the packet were read as claiming geometry for arbitrary perturbations
without those local/source imports, that would be the first unsupported
bridge. Under the explicit contracts, the remaining C160--165 calculation
stays on the original source: its `Omega`, `mu`, intrinsic tests, and mutual
corrections are not replaced by generic-target Euler data.

## Conditional suffix / non-claims

Conditional on the local knot-kernel/retention and Euler reviews, the packet
extends the exclusion to mixtures of ordinary and exact first-E6 components,
including E6-on-E6 finite contacts and nonzero leading coefficients, at the
stated actual-source interface. It does not cover multiple E6 points on one
component, higher intrinsic profiles, non-graph-dual components, a global
tuple-root factorization, or unrestricted JC2.

Reopen if the E6 individual pair map cannot be made collar-compatible while
fixing the inner root marking, if generic E6 cores lack the full local image
or joint generation, if nonmonic scaling changes the marked tests, or if the
separate local/Euler contracts fail.
