# JC2 — R23 canonical frontier

17 September 2026. **OPEN.** Work directly on `main`; do not create another worker branch for the current frontier.

## Direct-main reconciliation checkpoint

Rechecked against every live GitHub ref immediately before this update with `main` at `048d7ae4510e5cffbd5c9009ab3ca20103a4360d`. Every remaining worker head is a strict ancestor of `main` with `ahead_by=0`; there is no mathematical delta left to merge and no redundant merge commit should be manufactured:

- `worker/r16-c0-terminal-referee-20260916` — `bd51012164073da43622d562796cf91ae9506ddb`, 37 commits behind;
- `worker/r22-coupled-repair-luna-20260917` — `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b`, 31 commits behind;
- `worker/r22-low-digits-luna-20260917` — `961d55701526920d4316a4fbd4688de90e4dd375`, 25 commits behind;
- `worker/r22-split-cluster-sol-20260917` — `c209b79407654e58c3c1cdae44de76f63ab55626`, 29 commits behind;
- `worker/r22-zero-root-sol-20260917` — `e40decb0f37822121254073da448972c53ad28c6`, 36 commits behind.

Branch ingestion is no longer the frontier. The canonical next producer is `R23_GLOBAL_COMMON_ROOT_PREFIX`, followed immediately by `R23_TERMINAL_NEWTON_TRANSVERSE` if the globalization succeeds.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa!=0`, either prove a polynomial inverse `A,B` with all four identities

```text
A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V,
```

or give an explicit characteristic-zero polynomial Keller counterexample with independently checkable noninvertibility. No reduction, finite computation, author proof, formal/Laurent construction, or target-curve classification is terminal success.

## Canonical state

All five remaining worker refs are contained in `main`; none has an unmerged commit at this dashboard revision. The latest hostile referee checkpoint is merged by ancestry. Do not merge stale worker dashboards over this file.

Read, in order:

- `research/r23-frontier/00-branch-ingest-review.md` — complete live-branch reconciliation, split-limit review, coupled-proof repair, Chau adapter, and associated-graded Faber scope guard;
- `research/r23-frontier/01-terminal-synthesis-and-divisibility.md` — corrected toric residue, Faber support falsifier, high-degree vanishing band, and simple-cluster first-row divisibility;
- `research/r23-frontier/02-preparameter-nonsplitting.md` — pre-parameter nonsplitting lemma, exact low-row common-root identities, and terminal Newton scaling;
- `docs/proof-graph-r23.yaml` — current dependency graph and blocked inferences;
- `docs/route-ledger.md` — active versus parked mechanisms;
- `docs/proof-graph.yaml` — retained historical graph.

New claims in the second and third R23 synthesis notes remain **AUTHOR-PROOF** unless an independent review node says otherwise.

## Terminal normal form

The positive route remains the literal RNS residual

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` inside their native exponent rectangles. Excluding every such polynomial solution closes the positive route; one genuine polynomial solution with verified noninvertibility is a counterexample.

## Established frontier

**Zero-root gap closed.** Under the exact signed-face hypotheses the first shared face has a nonzero complex root. A zero or repeated root may coexist with it.

**Split finiteness closed.** Every normalized split subbranch over a nonzero root has finite `Q` limit. Do not repeat branchwise finiteness.

**Simple-root target orbit identified.** The determinant-one source shear `(X,Y)->(X+Y,Y)` supplies Chau's monic frame without changing the target nonproper set. For `mu=1`, the local cluster has exactly `r` index-one source branches and their finite target values form one irreducible degree-`r` orbit.

**Repaired `(2,3)` coupled gain.** In the primitive `B-A=1` sector at a simple nonzero root,

```text
p1(alpha)=p1'(alpha)=0.
```

The proof must retain the allowed row-1 kernel and use cluster trace on the degenerate stratum.

**Scalar-Faber top filter.** With

```text
h=(u+v)/gcd(u,v),
c=s*min(u,v),
```

the highest homogeneous piece of `Phi_m(P)` fits the native `Q` rectangle iff

```text
m<=c  or  h|m.
```

This is a leading-index/dimension filter, not automatic coordinatewise erasure. The exact `(1,15,2,3)` support-only control shows why. A genuine high-degree coordinatewise band does hold:

```text
s*max(u,v) <= m <= s(u+v),  h not|m  =>  c_m=0.
```

**Simple-cluster first-row divisibility — AUTHOR-PROOF.** In the primitive `(1,2)` chart with `v>u>0`, at a simple nonzero face root,

```text
ord_alpha p_j >= max(0,r-floor(j/2)),  1<=j<2r.
```

In particular `ord_alpha p1>=r`. For a maximal-span squarefree face:

- even `u`: `p1=0` identically;
- odd `u`: `p1=C^r z^(-k)T`, `k=floor((r-1)/2)`, `deg T<=k`.

**Pre-parameter nonsplitting — AUTHOR-PROOF.** Put `delta=2v-u` in the primitive `(1,2)` chart and assume `mu=1`. Since the fibre parameter enters the local source equation only as `-p t^(r delta)`, any genuine source-cluster split at root order `nu<delta` would be governed by a characteristic polynomial over `C`. It would factor the degree-`r` source cluster into proper subclusters of degree `<r`, forcing the corresponding finite target-limit field degree below `r`, contradicting the reviewed target orbit. Therefore

```text
z_i(t,p)=z_*(t)+O(t^delta),  i=1,...,r,
```

with a common prefix `z_*(t)` having complex coefficients through order `delta-1`.

This mechanism overlaps Chau's Newton-Puiseux associated-sequence machinery (arXiv:0710.5212); the RNS/native adapter is the relevant task, not a novelty claim about associated sequences.

## Why raw low-row continuation is no longer primary

In the strongest even-`u` sector `p1=0`. The exact toric recurrence gives:

```text
q1=0,
q2=(s/r) beta C^(s-r)p2.
```

Locally write `p2=C^(r-1)h`. At row 4 the nonlinear `(2,2)` forcing has the exact particular solution

```text
D4_part = beta*s*(s-r)/(2r) * C^(s-2) h^2,
D4 = r q4 - s beta C^(s-r) p4.
```

Thus row 4 reconstructs the quadratic binomial correction of a common approximate root; it does not force `p2=0`. A raw staircase of homogeneous rows risks reproducing common-power algebra rather than shrinking the survivor.

The exact symbolic checker `research/r23-frontier/check_preparameter_prefix.py` reports 6/6 PASS for these identities and the coordinate Jacobians. This is scoped algebraic verification only.

## Exact surviving target configuration

The target minimal polynomial

```text
M_p(T)=prod_i(T-q_i(p))
      =T^r+b1(p)T^(r-1)+...+br(p)
```

already satisfies

```text
b_k(p) in C[p],
deg b_k <= floor(k*s/r).
```

The Kummer polynomial `T^r-beta^r p^s` satisfies these bounds. Target-eliminant polynomiality is therefore not a producer by itself.

The simultaneous-polynomial common-power control retains literal support, scalarity, the strong simple-root divisibility, and degree-`r` Kummer behavior but has `J=0`; rational Kummer controls retain exact nonzero bracket but lose simultaneous polynomiality. Any terminal mechanism must use the intersection of original polynomiality and `kappa!=0`.

## Ranked next work

### 1. Globalize the pre-parameter common prefix — highest priority

Work first in

```text
mu=1,
primitive normal (1,2),
maximal-span squarefree face,
even u,
p1=0.
```

Use the local nonsplitting theorem at every simple nonzero face root. Prove that the shared coefficients through root order `delta-1` assemble under literal native RNS support into a globally controlled approximate-root object in the original polynomial/Laurent coordinate algebra.

The critical distinction is legality: the toric recentering `z->z-z_*(t)` is not automatically a polynomial source automorphism. A successful theorem must translate the common prefix into polynomial-ring divisibility/support information or a legal decreasing move.

Before claiming novelty, map this prefix explicitly to Chau's associated Newton-Puiseux sequence and separate prior-art sequence facts from the new RNS adapter.

### 2. Derive the terminal Newton pair and transverse Keller equation

At the first possible splitting scale set

```text
z=z_*(t)+t^delta W.
```

The surviving normalization has

```text
P=A(W)+O(t),
Q=B(W)+O(t),
deg A=r,
deg B=s,
C(A,B)=C(W).
```

The source coordinate determinant is

```text
det d(x,y)/d(t,W) = t^(delta-2)/z,
```

so

```text
J_(t,W)(P,Q)=kappa*t^(delta-2)/z.
```

Quotient the lower tangent reparametrizations and compute the first nonzero transverse coefficient at order `t^(delta-2)`. It should produce a polynomial Bezout-type equation involving `A'(W),B'(W)` and the transverse corrections.

A result that only proves `gcd(A',B')=1` is **not terminal**: it excludes cusp-type Kummer normalization but still permits immersed self-intersections. The winning step must additionally use native support/Faber restrictions to rule out the remaining polynomial normalization or lower its target degree.

### 3. Laurent Faber evaluation on the terminal branches

For each split branch expand

```text
Phi_m(P)|gamma_i = sum_nu a_(i,nu,m)(p) sigma^nu.
```

Impose cancellation of every negative power in the complete scalar sum before taking the constant term

```text
q_i(p)=sum_m c_m a_(i,0,m)(p).
```

Use this only after the common prefix/terminal scale is fixed. The goal is an exact restriction on `A(W),B(W)` or on the degree-`r` target orbit, not another support-only coefficient count.

### 4. Generalize only after the strongest sector is consumed

Then extend in order to odd `u`, shorter squarefree `(1,2)` faces, repeated nonzero roots, and finally other primitive slopes `(A,B)`.

### 5. Counterexample symmetry

At every consistent terminal Newton system solve constructively as well as obstructively. A candidate counts only if `P,Q in C[x,y]`, `J(P,Q)=kappa!=0` exactly, and noninvertibility has an independent certificate.

## Immediate frontier-model target

Do not start another branch-audit or broad RNS scan. The next frontier run should first hostile-review the three load-bearing AUTHOR-PROOF nodes `R23_SIMPLE_CLUSTER_P1_DIVISIBILITY`, `R23_PREPARAMETER_NONSPLITTING`, and `R23_LOW_ROWS_COMMON_ROOT_PREFIX`, then attack `R23_GLOBAL_COMMON_ROOT_PREFIX` directly on `main`. If that globalization succeeds, continue immediately to `R23_TERMINAL_NEWTON_TRANSVERSE` in the same run. Stop and report OPEN if the calculation only reconstructs another common-power/approximate-root identity without original-ring divisibility, a legal decreasing move, target-degree drop, or exact polynomial counterexample.

## Parked routes

Do not reopen without a genuinely new producer: raw high D-adic/Faber-channel vanishing; carry-safe-channel extension; Kaliman-to-RNS transfer; residue-pairing rank; Keller-locus connectivity; simultaneous stripping; edge/row-only closure; fixed-support CAS escalation; support-independent finite dual certificates; generic H9/H10; conductor as an engine; raw branch counting; unrestricted approximate-root Tschirnhausen changes mislabeled as legal RNS moves; target-eliminant polynomiality alone; and raw row-4 continuation after `p1=0`.

## Required controls

Keep identity and shear automorphisms; `P=x+y^d,Q=y`; Briancon; rational bracket-one common-power controls; simultaneous-polynomial zero-Jacobian common-power control; corrected-pole polynomial-`Q`; D-adic carry falsifier; repeated-root split; composite approximate-root; target Kummer monodromy; `(2,5)` row-2 boundary; and `r=1`.

## Evidence state

The branch-ingest reconciliation reports coupled `22/22`, split `4741/4741` plus independent `79/79`, Faber direct/census checks, and ingestion `474/474`. The additional R23 audit reports `251/251` exact finite assertions. The focused common-prefix checker reports `6/6` exact symbolic identities. None is a repository-wide formal proof.

New mathematical claims remain **AUTHOR-PROOF** until separate hostile review. Terminal verdict: **OPEN**.
