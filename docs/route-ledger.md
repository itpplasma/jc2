# JC2 route ledger — through R25 global-monodromy pivot

17 September 2026. Terminal verdict: **OPEN**. The complete pre-R23 ledger is preserved in `docs/history/route-ledger-before-r23-20260917.md`; its falsifiers remain binding. This file is history and route control. `PLAN.md` is the sole live dashboard.

R23 synthesis is in `research/r23-frontier/00-branch-ingest-review.md`, `01-terminal-synthesis-and-divisibility.md`, and `02-preparameter-nonsplitting.md`. R24/R25 continuation is recorded in the proof graphs and `research/r25-terminal-algebraization/`. The current R25 override graph is `docs/proof-graph-r25-global.yaml`.

## Branch state

The four remaining R22 worker refs are strict ancestors of `main`. `worker/r16-c0-terminal-referee-20260916` has one later provenance/referee checkpoint not on `main`, but is far behind current mathematics and changes only its referee bookkeeping files. There is no competing live mathematical worker tip. Worker refs are provenance lanes, not dashboards.

## Closed/reviewed R23 questions

The first shared signed face has a nonzero root. Every split or totally ramified subbranch above a nonzero root has finite `Q` limit. The RNS-to-Chau monic-frame adapter is independently reviewed. For a simple face root (`mu=1` in the local multiplicity notation) the surviving cluster consists of `r` index-one source branches whose target limits form one degree-`r` orbit.

## R23 scoped gains retained

**Simple-cluster first-row divisibility — AUTHOR-PROOF.** In the primitive `(1,2)` chart at a simple nonzero root,

```text
ord_alpha p_j >= max(0,r-floor(j/2)), 1<=j<2r.
```

For a maximal-span squarefree face, even `u` gives `p1=0`; odd `u` leaves only the explicitly bounded `C^r` multiple recorded in the synthesis note.

**Pre-parameter nonsplitting — AUTHOR-PROOF.** Put `delta=2v-u`. A genuine source-cluster split at root order `<delta` would occur before the fibre parameter enters, hence would be governed by a characteristic polynomial over `C` and factor the source cluster into proper pieces. Any finite target limit in such a piece would have field degree `<r`, contradicting the reviewed degree-`r` target orbit. Therefore all `r` branches share one complex prefix through order `delta-1`.

This should be mapped to Chau's associated Newton-Puiseux sequence machinery before any novelty claim.

**Low rows reconstruct a common root — AUTHOR-PROOF.** In the even-`u` `p1=0` sector:

```text
q1=0,
q2=(s/r) beta C^(s-r)p2.
```

Writing locally `p2=C^(r-1)h`, row 4 has the exact common-root particular solution

```text
D4=beta*s*(s-r)/(2r) C^(s-2)h^2,
D4=rq4-s beta C^(s-r)p4.
```

The focused checker reports 6/6 exact symbolic identities. Raw row 4 is not a producer obstruction.

## R24/R25 route closures

**Global polynomial approximate root — AUTHOR-PROOF.** R24 globalizes the common prefix in the strongest primitive `(1,2)`, maximal-span squarefree, even-`u` sector and constructs an actual polynomial `H_+ in C[x,y]` with lower-degree residual `P-H_+^r`. This does not make `H_+` a target coordinate.

**Target membership of `H_+` — REFUTED in the strongest R24 sector.** The terminal trace plus Abhyankar-Moh show that `H_+ in C[P,Q]` would force `C[A,B]=C[W]` for coprime `1<r<s`, impossible by degree divisibility. Wang then also excludes `H_+ in C(P,Q)`. The off-diagonal equalizer class is genuinely nonzero, but nonzero `C_off` alone is not a finite-etale contradiction.

**Raw first native cokernel — CLOSED-COMPATIBLE.** The literal polynomial raw-origin `(2,3)` control has a native correction that kills the first centered obstruction. Fixed local support/cokernel arithmetic is not a universal contradiction.

**First transverse conductor scalar/residue mismatch — CLOSED-COMPATIBLE.** In the `(2,3)` nodal survivor the selected pullback has exact ramification index `delta-1`, the endpoint identity fixes `a_* b=kappa/((delta-1)alpha)`, and the hypersurface residue pulls back with exactly that ramification factor. The `1/3` interior deformation ratio and first companion layer are compatible. Do not reopen an absolute first-order scalar comparison.

**Target-only extra-component exclusion — REFUTED.** Note 12 supplies distinct rational nodal cubics with `(2,3)` polynomial parametrizations, the same point at infinity, simultaneous two-branch node meeting, exact projective Bezout, and the correct full target conductor degree. Therefore these target data do not forbid another component through the selected node.

**Local finite-flat node rank/contact — CLOSED-COMPATIBLE.** Note 13 gives normal cyclic completed local models realizing arbitrary smooth target branch germs with prescribed ramification indices. Fiber length is exactly the sum of the indices and retained companion contact is exactly target intersection multiplicity. The selected two node branches cost `2(delta-1)` local sheets but create no local surplus. Reopening fiber-length counting requires genuinely global same-map information.

**Selected nodal cubic as sole branch component — EXCLUDED, AUTHOR-PROOF and hostile-rechecked.** The selected nodal cubic has affine complement fundamental group `Z`. If it were the whole branch locus, the connected finite-etale complement cover would have transitive cyclic monodromy, so a generic meridian would be a `mu`-cycle. The entire-boundary support theorem gives support at most `mu-1`. Hence an actual noninvertible survivor has at least one additional irreducible branch component.

**Existence of another component does not force affine meeting — EXACT TARGET CONTROL.** Note 14 constructs an affine-disjoint rational nodal `(2,3)` cubic with the same infinity branch; all projective intersection with the selected cubic occurs at infinity. Thus both meeting and isolated-node target geometries are possible abstractly.

**Finite isolated-node unit-companion jets — CLOSED-LOCAL.** Note 15 observes that at an ordinary node the completed nodal ring maps to

```text
C[[r]] x_C C[[s]].
```

If `d_rest` is a unit at the node, any two finite unit jets on the normalization branches with the same constant are restrictions of a polynomial target unit jet. Beyond `K(+omega)=K(-omega)`, no finite local comparison of `K'/K`, higher logarithmic derivatives, or branchwise companion jets can be a contradiction without a new global constraint on the same polynomial `d_rest`.

**Abelian sheet monodromy — EXCLUDED.** Generic branch meridians normally generate the sheet monodromy, while `sum_D w_D<=mu-1`. If their images commuted, one sheet outside the union of their supports would be fixed by the whole group, contradicting transitivity. A noninvertible same-map monodromy must therefore be nonabelian.

**Pure support/conjugacy monodromy closure — REFUTED BY ABSTRACT CONTROL.** For every `e>=3`, with `mu=2e`,

```text
a=(1 ... e),
c=(e+1 ... 2e),
b=(e,e+1)
```

generate `S_(2e)`. The selected cycles are disjoint conjugate `e`-cycles, the other-component transposition normally generates their switch relation, and `e+2<=2e-1=mu-1`. The residual exact numerical correction `B=e-3` is nonnegative. This is not a Keller map; it proves only that transitivity, nonabelianity, node-switch normal closure and the support budget are jointly consistent at abstract permutation level.

## Current live route

The first unsaturated layer is now the **specific global braid/fundamental-group relation of the complete branch divisor produced by the same Keller normalization**.

The missing information must simultaneously retain:

```text
polynomial target normalizations with the Keller degree ratio,
one common point at infinity,
polynomial maps E_j=A^1 -> D_j^nu=A^1,
ramification/residue degrees e_j,f_j,
selected node ramification e=delta-1,
and mu=1+M+B.
```

Generic plane-curve topology is too flexible: neither pairwise target intersection data nor abstract permutation support determines the needed relation. The next producer is an actual Zariski--van Kampen/braid-at-infinity computation specialized to the same-map branch divisor, followed by its image in the finite-cover monodromy.

## Historical R23 targets, superseded by `PLAN.md`

### Global native common-root prefix

R24 subsequently globalized a polynomial approximate root in the strongest sector; R25 showed its target-membership descent branch fails there.

### Terminal Newton transverse equation

R24/R25 developed the `(2,3)` nodal survivor and its off-diagonal collision. A bare polynomial Bezout relation or `gcd(A',B')=1` remains only an immersion statement.

### Scalar Faber/native support

The universal associated-graded filter remains valid but does not erase arbitrary low coefficients. No universal low-coordinate theorem was obtained.

### Exact counterexample construction

Every consistent terminal system must still be treated constructively. Only actual `P,Q in C[x,y]` with exact `J=kappa!=0` and certified noninvertibility count.

## Parked or refuted without a new producer

Raw high D-adic/Faber-channel vanishing; carry-safe-channel extension; Kaliman-to-RNS transfer; residue-pairing rank; Keller-locus connectivity; simultaneous stripping; edge/row-only closure; fixed-support CAS escalation; support-independent finite dual certificates; generic H9/H10; conductor-only closure; raw branch counting; unrestricted approximate-root Tschirnhausen changes mislabeled as legal polynomial RNS moves; target-eliminant polynomiality alone; raw row-4 continuation after `p1=0`; absolute first companion-scalar mismatch; target-only exclusion of the R25 node meeting; local finite-flat node fiber counting; finite isolated-node unit `K` jets; and pure abstract support/conjugacy monodromy.

## Required controls

Keep both complementary Kummer controls alive: rational Keller controls violate simultaneous polynomiality, while simultaneous-polynomial common-power controls retain the support/divisibility geometry but have zero Jacobian. Preserve identity/shear automorphisms, `P=x+y^d,Q=y`, Briancon, corrected-pole polynomial-`Q`, D-adic carry, repeated-root split, composite-root, `(2,5)` row, `r=1`, the node-meeting target pair, the affine-disjoint nodal pair, the local cyclic finite-flat model, and the `S_(2e)` abstract monodromy family.

Any claimed contradiction that also eliminates one of these controls using only the properties it was designed to preserve has silently imported an additional premise and must name it.

## Proof boundary

Author proofs, hostile rechecks, exact controls, finite computations and literature theorems retain separate labels. Original polynomial-ring membership cannot be replaced by rational, Laurent, formal or integral membership. Every descent needs an actual polynomial move and a strictly decreasing invariant. A target-curve or permutation control is never a polynomial Keller counterexample.
