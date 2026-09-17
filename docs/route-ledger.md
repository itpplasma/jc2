# JC2 route ledger — R23

17 September 2026. Terminal verdict: **OPEN**. The complete pre-R23 ledger is preserved in `docs/history/route-ledger-before-r23-20260917.md`; its falsifiers remain binding.

Read `research/r23-frontier/00-branch-ingest-review.md`, `01-terminal-synthesis-and-divisibility.md`, and `02-preparameter-nonsplitting.md` for the current mathematics.

## Branch state

Every remaining worker ref is contained in `main`, including hostile-referee checkpoint 20. Worker refs are provenance lanes, not dashboards.

## Closed/reviewed questions

The first shared signed face has a nonzero root. Every split or totally ramified subbranch above a nonzero root has finite `Q` limit. The RNS-to-Chau monic-frame adapter is independently reviewed. For a simple face root (`mu=1`) the surviving cluster consists of `r` index-one source branches whose target limits form one degree-`r` orbit.

## New scoped gains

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

## Active terminal targets

### 1. Global native common-root prefix

This is the primary producer. Turn the local statement

```text
z_i(t,p)=z_*(t)+O(t^delta)
```

into original-ring divisibility/support information under literal RNS constraints. The toric recentering is not automatically a legal polynomial source move. Progress requires a controlled polynomial/Laurent approximate-root object, target-degree reduction, or legal decreasing invariant.

### 2. Terminal Newton transverse equation

At

```text
z=z_*(t)+t^delta W
```

derive

```text
P=A(W)+O(t), Q=B(W)+O(t),
deg A=r, deg B=s, C(A,B)=C(W).
```

Because

```text
det d(x,y)/d(t,W)=t^(delta-2)/z,
```

the exact Keller condition becomes

```text
J_(t,W)(P,Q)=kappa*t^(delta-2)/z.
```

After quotienting lower tangent reparametrizations, compute the first nonzero transverse coefficient. A bare polynomial Bezout relation or `gcd(A',B')=1` is only an immersion statement and does not exclude self-intersections; combine it with native support/Faber data or do not claim closure.

### 3. Scalar Faber/native support at the terminal scale

The universal associated-graded filter remains valid but does not erase arbitrary low coefficients. The high-degree vanishing band is AUTHOR-PROOF. Evaluate Faber modes as Laurent series on the terminal branches and impose cancellation in the full scalar sum before taking target limits.

### 4. Exact counterexample construction

Every consistent terminal Newton system should also be solved constructively. Only actual `P,Q in C[x,y]` with exact `J=kappa!=0` and certified noninvertibility count.

## Parked or refuted without a new producer

Raw high D-adic/Faber-channel vanishing; carry-safe-channel extension; Kaliman-to-RNS transfer; residue-pairing rank; Keller-locus connectivity; simultaneous stripping; edge/row-only closure; fixed-support CAS escalation; support-independent finite dual certificates; generic H9/H10; conductor-only closure; raw branch counting; unrestricted approximate-root Tschirnhausen changes mislabeled as legal polynomial RNS moves; target-eliminant polynomiality alone; and raw row-4 continuation after `p1=0`.

## Required controls

Keep both complementary Kummer controls alive: rational Keller controls violate simultaneous polynomiality, while simultaneous-polynomial common-power controls retain the support/divisibility geometry but have zero Jacobian. Also preserve identity/shear automorphisms, `P=x+y^d,Q=y`, Briancon, corrected-pole polynomial-`Q`, D-adic carry, repeated-root split, composite-root, `(2,5)` row, and `r=1` controls.

## Proof boundary

Author proofs, independent reviews, and finite computations retain separate labels. Original polynomial-ring membership cannot be replaced by rational, Laurent, formal, or integral membership. Every descent needs an actual polynomial move and a strictly decreasing invariant.