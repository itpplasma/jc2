# Omitted strata in the actual covering carrier

**Disposition: scoped narrowing; no source exclusion or parent status is promoted.**

## Carrier and conclusion

Fix one actual Keller pair (F=(P,Q)), and its single carrier
\(Y=\operatorname{Spec}(A)\xrightarrow{\pi}\mathbb A^2_{P,Q}\),
\(U=\mathbb A^2_{x,y}\subset Y\), \(M=Y\setminus U\), and
\(D=(\pi(M))_{\rm red}\). For every actual component \(E_j\subset M\),
retain its own \(e_j,f_j,\psi_j:\mathbb A^1\to D_j^\nu\), its individual
normalization points and selected analytic branches, and the local data
\(\ell_j(t),k_j(t),b_j(t)=\ell_j(t)-e_jk_j(t)\). A generic-fibre ledger
records \(e_jf_j\) but by itself does not record the exceptional point
corrections, how distinct image branches meet, or how affine boundary pieces
attach to infinity.

The exact finite budget is
\[
 \mu=1+\sum_j e_jf_j+\sum_{j,t}b_j(t).
\]
This formula is proved input in the project boundary-budget argument (its
author proof remains independently review-pending). It counts the finite
strata, with a correction at each exceptional normalization point. It is not
a license to infer unknown incidences or projective infinity data. The needed
consumer argument at all three omitted-stratum types is an evaluation of the
same local finite map and complete support, including every point over the
stratum, rather than a splice of compatible ledgers from different carriers.

## (i) A cusp of an image divisor

At a cusp point \(v\in D_j\), the normalization parameter can map to the
same plane point through one singular analytic branch (and at other special
points potentially through several normalization points/branches). The
ledger must retain which normalization point selects which intrinsic branch,
the local residue multiplicity \(k_j(t)\), the full local fibre length
\(\ell_j(t)\), and hence the retained-sheet correction \(b_j(t)\). The
generic term \(e_jf_j\) does not contain that pointwise correction. At a
multibranch point one must compute the branch-selected contributions and the
complete fibre over \(v\); counting the plane point once or summing an
unbranched generic count loses the branch data.

What is established conditionally: for an actual \((e,f)=(3,2)\) component,
the e3-f2 packet fixes \(\psi(t)=t^2\), one finite critical value, its
pointwise marks on that component, and same-image aggregates for other
index-three components under its hypotheses. The cusp branch marks stated
there are conditional source deductions. They do not enumerate other
components, other image curves, all local branches of \(D\), or the same
source's complete fibre and infinity record. The universal boundary budget
also establishes that the image curves may be singular and requires the
branch-selected \(b_j(t)\) at exceptional points.

Required at this stratum: identify every normalization point over the cusp,
the intrinsic analytic branch it selects, every component above it, the
pointwise \((e,f,k,\ell,b)\) data, and the retained sheets in that local
fibre, all on the unchanged \(Y\). If a divisor-level consumer uses a cusp
invariant, prove its hypotheses for these actual branches and preserve its
specified branch convention. If no such data are supplied, the incidence
and the consumer outcome remain unknown; the cusp cannot be declared absent
or filled by the e3-f2 model.

## (ii) An intersection \(D_i\cap D_j\)

For distinct image curves meeting at \(v\), separate generic ledgers only
give their contributions away from \(v\). At \(v\), branches of both curves
share one target fibre. One must account for every point of \(\pi^{-1}(v)\),
including all omitted points and retained points, and match each omitted
point to its source prime and to the branch on each image curve it lies
over. Record local lengths and branch-specific corrections without counting
the same point twice. The identity \(\sum_{z\in\pi^{-1}(v)}\ell(z)=\mu\)
applies to the complete fibre; it does not determine its decomposition from
the generic \(e_if_i\) and \(e_jf_j\) terms. Pairwise disjointness of the
actual omitted components in \(Y\) does not imply disjointness of their
images in the target.

Required at this stratum: compute the actual image-curve intersection and
its analytic branches; list the complete preimage fibre with its retained/
missing marking, local lengths, ramification and residue maps; and reconcile
the branch-local counts with the one finite-flat fibre total. Then recheck
the divisor-level consumer with these shared-point data. Independent
per-prime applications that each assume a separate complete fibre are not a
valid same-source argument. The named inputs provide no universal incidence
table for intersections of distinct \(D_i\); absent one, such incidences and
consumer outcomes stay unknown.

## (iii) Attachments at infinity

The affine polynomial \(\psi_j\) and finite normalization ledger do not
specify the full plane-curve germ at infinity, how the strict transforms of
image branches attach to the target line at infinity, or the marked
incidence of the corresponding source boundary pieces. The finite budget's
projective resolution result supplies a general shape: the actual resolved
source boundary is an SNC tree, the inverse image of target infinity is a
connected subtree, and each affine boundary forest component has one
dicritical root attached to it. For a finite-normalizer prime the root's
punctured projective completion is \(\mathbb A^1\). These universal facts do
not provide the incidence graph, attachment points, multiplicities,
exceptional curves, or infinity germs of a particular surviving carrier.

The e3-f2 input completes the projective residue-cover map and records its
single ramified point over infinity. It explicitly does not determine the
plane branch's full infinity germ or other components' infinity marks.
The singular-resolution input likewise gives universal resolution identities
but no specialized exceptional incidence/discrepancy/attachment data for a
singular surviving carrier. The Stein-trace input says an actual oriented
trace, framing, and Chern pairing are absent; generic peripheral data alone
do not supply them.

Required at this stratum: on the same source, resolve the actual map and
record the complete boundary tree, every exceptional curve and its Jacobian
order, all intersections of strict transforms with each other and with the
infinity subtree, every attachment point and multiplicity, and the map of
each marked component to target infinity. Retain all finite primes and
selected branches on that same graph. A consumer using depth, separated ends,
peripheral relations, or Stein adjunction must then verify its precise
incidence and framing hypotheses there. Until specialized data and that
adapter are supplied, end-sharing, attachment identity, and such consumer
admission remain unknown.

## Scope and source status

These are missing-data requirements and consequences of the finite-fibre and
resolution bookkeeping, not a claim that any of the three incidence types
occurs in a hypothetical noninverse Keller source. No actual source realizing
the conditional e3-f2 ledger or the degree-eleven carrier is supplied by the
named packets. The first unsupported bridge is the production of a complete
same-source incidence record; until then no divisor-level consumer depending
on these omitted strata can be applied. Generic-fibre ledgers alone therefore
do not discharge the capsule's falsifier.

## Frozen inputs

Base commit: `8f80d6be36f361b5f86190bea776a5c936a6eca6` (detached clean
worktree at start). SHA-256 of relevant inputs at that base:

| Input | SHA-256 |
|---|---|
| `research/jobs/COVERING_GLOBAL/source-geometry-imports/singular-resolution/result.md` | `a845aeb243c9a5063116ea12963af19377d826be01cf734ecf3193cc1a39000a` |
| `research/jobs/COVERING_GLOBAL/source-geometry-imports/stein-trace/result.md` | `252a2261145ffe7ac2ef4a280d8d712826bcc8b7fb68ebd5ade649d80bf6f6e5` |
| `research/jobs/COVERING_GLOBAL/r4-residue/e3-f2-source/result.md` | `b9cc60b7fc23748110b79930779de567ab8fc740fe920409b83e86c982ea94ee` |
| `docs/normalization-boundary-budget.md` | `c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74` |
| `docs/plane-boundary-and-fibers.md` | `4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d` |
| `docs/agent/mathematical-contract.md` | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `docs/target.md` | `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab` |
| `research/coord-20260926/proof-paths/covering-assembly.md` | `e8224d984f6ab1519afe539e2f6a7dbf3e44907a83cdbde15dddf44eaa6d5db1` |

Exact route: `COVERING_GLOBAL -> research/coord-20260926/proof-paths/covering-assembly.md`.
The route requires the whole unchanged actual carrier and explicitly bars
transfers from local maps or compatible abstract ledgers.
