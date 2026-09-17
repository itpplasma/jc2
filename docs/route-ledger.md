# JC2 route ledger — R23

17 September 2026. Terminal verdict: **OPEN**. The complete pre-R23 ledger is preserved in `docs/history/route-ledger-before-r23-20260917.md`; its falsifiers remain binding.

Read `research/r23-frontier/00-branch-ingest-review.md` for the live-branch reconciliation and `research/r23-frontier/01-terminal-synthesis-and-divisibility.md` for the newest mathematical delta.

## Branch state

All five remaining worker heads are contained in `main`. They are provenance refs, not independent frontiers. Do not merge stale worker `PLAN.md` or proof-graph snapshots back over the canonical R23 state.

## Closed questions

The first shared signed face has a nonzero root. Split and totally ramified subbranches above every nonzero root have finite `Q` limits. Neither question is a current producer lane.

The Chau source-frame caveat is also discharged for the RNS pair by the explicit source shear `(X,Y)->(X+Y,Y)`. At a simple face root (`mu=1`), the survivor consists of `r` index-one source branches whose finite target values form one degree-`r` orbit.

## Active terminal targets

### 1. First inhomogeneous row after the new `p1` restriction

This is the primary producer.

In the primitive `(1,2)` chart, polynomial exactness plus the reviewed simple-cluster target geometry gives the scoped AUTHOR-PROOF theorem

```text
ord_alpha p_j >= max(0,r-floor(j/2)),  1<=j<2r,
```

at every simple nonzero face root. In particular `ord_alpha p1>=r`.

For a maximal-span squarefree face:

- even `u` forces `p1=0` identically;
- odd `u` leaves only `p1=C^r z^(-k)T`, `k=floor((r-1)/2)`, `deg T<=k`.

The next attack must substitute this gain into the exact all-row RNS recurrence and scalar/native-support system. A useful row must increase divisibility again, kill a branch-distinguishing mode by using the Keller equations, reduce target field degree, produce a legal decreasing polynomial move, or yield an exact polynomial survivor. Merely restating half-divisibility or another edge identity is not progress.

### 2. Target monodromy, `mu=1`

The degree-`r` target orbit remains alive. Its minimal polynomial already has

```text
M_p(T)=T^r+b1(p)T^(r-1)+...+br(p),
b_k in C[p],
deg b_k <= floor(k*s/r).
```

These bounds allow the Kummer polynomial `T^r-beta^r p^s`. Target-eliminant polynomiality by itself is therefore no longer a producer target.

A winning mechanism must visibly combine simultaneous original-plane polynomiality with `J(P,Q)=kappa!=0`.

### 3. Scalar Faber with native support

The universal top-form arithmetic filter remains valid:

```text
m<=s*min(u,v)  or  ((u+v)/gcd(u,v)) | m.
```

It is an associated-graded leading-index filter and dimension bound, not automatic coordinatewise erasure in a full scalar combination. The exact `(1,15,2,3)` support-only countercontrol shows that higher Faber modes can force a nonzero forbidden low coefficient through lower homogeneous pieces.

A genuine coordinatewise vanishing band survives:

```text
s*max(u,v)<=m<=s*(u+v),
h not|m  =>  c_m=0,
```

with `h=(u+v)/gcd(u,v)`. Below that band use the complete inhomogeneous support equations.

When evaluating target values on split branches, use Laurent expansions of each Faber mode and impose cancellation of all negative powers in the **full** scalar sum before taking the constant term. Do not exchange limit and sum without individual regularity.

### 4. Exact counterexample construction

Maintain symmetry. If the first low-row systems remain consistent, solve them constructively. A candidate must be an actual `P,Q in C[x,y]` with exact nonzero constant Jacobian and independently checked noninvertibility.

Rational pairs, polynomial-Q/rational-P pairs, formal charts, finite jets, and zero-Jacobian common-power controls are controls, not terminal witnesses.

## Required controls

Keep both complementary Kummer controls alive:

- rational Keller controls with `q^r=p^s`, which violate simultaneous polynomiality;
- simultaneous-polynomial common-power controls `P=H_E^r`, `Q=beta H_E^s`, which realize the target orbit and strongest support/divisibility conditions but have `J=0`.

Also preserve identity and shear automorphisms; `P=x+y^d,Q=y`; Briancon; corrected-pole polynomial-`Q`; D-adic carry falsifier; repeated-root split; composite approximate-root; `(2,5)` row-2 boundary; and `r=1`.

## Parked or refuted without a new producer

Raw high D-adic/Faber-channel vanishing; carry-safe-channel extension; Kaliman-to-RNS transfer; residue-pairing rank; Keller-locus connectivity; simultaneous stripping; edge/row-only closure; fixed-support CAS escalation; support-independent finite dual certificates; generic H9/H10; conductor-only closure; raw branch counting; unrestricted approximate-root Tschirnhausen changes mislabeled as legal polynomial RNS moves.

Target-eliminant polynomiality is also parked as a primary lane because it is already Kummer-compatible.

## Proof boundary

Author proofs, independent reviews and finite computations retain separate labels. Original polynomial-ring membership cannot be replaced by rational, Laurent, formal or integral membership. Every descent needs an actual polynomial move and a strictly decreasing invariant.

The new simple-cluster divisibility theorem is **AUTHOR-PROOF** until a separate hostile review. Its finite audit regressions do not change that label.