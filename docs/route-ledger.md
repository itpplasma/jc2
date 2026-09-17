# JC2 route ledger — through R25

17 September 2026. Terminal verdict: **OPEN**. The complete pre-R23 ledger is preserved in `docs/history/route-ledger-before-r23-20260917.md`; its falsifiers remain binding. This file is history and route control. `PLAN.md` is the sole live dashboard.

The R23 synthesis is in `research/r23-frontier/00-branch-ingest-review.md`, `01-terminal-synthesis-and-divisibility.md`, and `02-preparameter-nonsplitting.md`. R24/R25 continuation is recorded in the proof graphs and `research/r25-terminal-algebraization/`.

## Branch state

The four remaining R22 worker refs are strict ancestors of `main`. `worker/r16-c0-terminal-referee-20260916` has one later provenance/referee checkpoint not on `main`, but is far behind current mathematics and changes only its referee bookkeeping files. There is no competing live mathematical worker tip. Worker refs are provenance lanes, not dashboards.

## Closed/reviewed R23 questions

The first shared signed face has a nonzero root. Every split or totally ramified subbranch above a nonzero root has finite `Q` limit. The RNS-to-Chau monic-frame adapter is independently reviewed. For a simple face root (`mu=1`) the surviving cluster consists of `r` index-one source branches whose target limits form one degree-`r` orbit.

## R23 scoped gains retained

**Simple-cluster first-row divisibility — AUTHOR-PROOF.** In the primitive `(1,2)` chart at a simple nonzero root,

```text
ord_alpha p_j >= max(0,r-floor(j/2)), 1<=j<2r.
```

For a maximal-span squarefree face, even `u` gives `p1=0`; odd `u` leaves only the explicitly bounded `C^r` multiple recorded in the synthesis note.

**Pre-parameter nonsplitting — AUTHOR-PROOF.** Put `delta=2v-u`. A genuine source-cluster split at root order `<delta` would occur before the fibre parameter enters, hence would be governed by a characteristic polynomial over `C` and factor the source cluster into proper pieces. Any finite target limit in such a piece would have field degree `<r`, contradicting the reviewed degree-`r` target orbit. Therefore all `r` branches share one complex prefix through order `delta-1`.

This should be mapped to Chau's associated Newton-Puiseux sequence machinery (arXiv:0710.5212) before any novelty claim.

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

The focused checker reports 6/6 exact symbolic identities. Consequently raw row 4 is **not** a producer obstruction.

## R25 route closures added on 17 September

**Target membership of the R24 polynomial approximate root — REFUTED in the strongest R24 sector.** The terminal trace plus Abhyankar-Moh show that `H_+ in C[P,Q]` would force `C[A,B]=C[W]` for coprime `1<r<s`, impossible by degree divisibility. Wang then also excludes `H_+ in C(P,Q)`. The off-diagonal equalizer class is therefore genuinely nonzero, but nonzero `C_off` alone is not a finite-etale contradiction.

**First transverse conductor scalar/residue mismatch — CLOSED-COMPATIBLE.** In the `(2,3)` nodal survivor the selected pullback has exact ramification index `delta-1`, the endpoint identity fixes `a_* b=kappa/((delta-1)alpha)`, and the hypersurface residue pulls back with exactly that ramification factor. The `1/3` interior deformation ratio and first companion layer are compatible. Do not reopen an absolute first-order scalar comparison.

**Target-only extra-component exclusion — REFUTED.** Note `research/r25-terminal-algebraization/12-chau-bezout-node-meeting-control.md` gives

```text
d_0=Y^2-X(X-1)^2,
d_c=(Y+c(X-1))^2-X(X-1)^2,
c != 0,+2,-2.
```

These are distinct rational nodal cubics with `(2,3)` polynomial parametrizations and the same point at infinity. They meet at the selected node on both normalization branches, with

```text
d_c(phi_0(W))=c(W^2-1)^2(2W+c),
I_aff(D_0,D_c)=5,
I_infty(D_0,D_c)=4,
5+4=9=3*3.
```

The full selected conductor degree is simultaneously

```text
deg H_0=7=2*delta(D_0)+I_aff(D_0,D_c)=2+5.
```

Thus Chau-style polynomial parametrization/common infinity, projective Bezout, and the target conductor formula do **not** forbid another component through the node. The family is a target-side control, not a Keller pair. Reopening this route requires genuinely SAME-MAP source-normalization information absent from the control.

## Historical R23 targets, superseded by `PLAN.md`

The following were the R23 frontier before R24/R25. They remain useful provenance, not live instructions.

### 1. Global native common-root prefix

Turn the local statement

```text
z_i(t,p)=z_*(t)+O(t^delta)
```

into original-ring divisibility/support information under literal RNS constraints. The toric recentering is not automatically a legal polynomial source move. R24 subsequently globalized a polynomial approximate root in the strongest sector; R25 showed its target-membership descent branch fails there.

### 2. Terminal Newton transverse equation

At

```text
z=z_*(t)+t^delta W
```

one has

```text
P=A(W)+O(t), Q=B(W)+O(t),
deg A=r, deg B=s, C(A,B)=C(W),
J_(t,W)(P,Q)=kappa*t^(delta-2)/z.
```

A bare polynomial Bezout relation or `gcd(A',B')=1` is only an immersion statement and does not exclude self-intersections. R24/R25 developed the `(2,3)` nodal survivor and its off-diagonal collision instead.

### 3. Scalar Faber/native support at the terminal scale

The universal associated-graded filter remains valid but does not erase arbitrary low coefficients. The named nodal control is discriminated by scalar Faber cancellation, but no universal low-coordinate theorem was obtained.

### 4. Exact counterexample construction

Every consistent terminal system must still be treated constructively. Only actual `P,Q in C[x,y]` with exact `J=kappa!=0` and certified noninvertibility count.

## Parked or refuted without a new producer

Raw high D-adic/Faber-channel vanishing; carry-safe-channel extension; Kaliman-to-RNS transfer; residue-pairing rank; Keller-locus connectivity; simultaneous stripping; edge/row-only closure; fixed-support CAS escalation; support-independent finite dual certificates; generic H9/H10; conductor-only closure; raw branch counting; unrestricted approximate-root Tschirnhausen changes mislabeled as legal polynomial RNS moves; target-eliminant polynomiality alone; raw row-4 continuation after `p1=0`; absolute first companion-scalar mismatch; and target-only exclusion of the R25 node meeting by Chau/common-infinity/Bezout/conductor counting.

## Required controls

Keep both complementary Kummer controls alive: rational Keller controls violate simultaneous polynomiality, while simultaneous-polynomial common-power controls retain the support/divisibility geometry but have zero Jacobian. Also preserve identity/shear automorphisms, `P=x+y^d,Q=y`, Briancon, corrected-pole polynomial-`Q`, D-adic carry, repeated-root split, composite-root, `(2,5)` row, and `r=1` controls.

For every R25 node-meeting argument also preserve the explicit target-side pair `d_0,d_c` above. Any claimed contradiction that uses only component parametrizations, their common infinity point, pairwise projective intersection, or the target conductor degree and also excludes that pair has silently imported an additional premise and must name it.

## Proof boundary

Author proofs, independent reviews, exact controls, and finite computations retain separate labels. Original polynomial-ring membership cannot be replaced by rational, Laurent, formal, or integral membership. Every descent needs an actual polynomial move and a strictly decreasing invariant. A target-curve control is never a polynomial Keller counterexample.
