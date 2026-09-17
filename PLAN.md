# JC2 — R23 canonical frontier

17 September 2026. **OPEN.** Work directly on `main`; do not create another worker branch for the current frontier.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa!=0`, either prove a polynomial inverse `A,B` with all four identities

```text
A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V,
```

or give an explicit characteristic-zero polynomial Keller counterexample with independently checkable noninvertibility. No reduction, finite computation, author proof, or formal/Laurent construction is terminal success.

## Canonical state and branch reconciliation

Current `main` already contains every mathematical commit from the five remaining worker refs. At the R23 reconciliation point all five worker heads were strict ancestors of `main`; there is no unmerged worker mathematics to consume mechanically. Do not merge stale worker dashboards back over this file.

Read, in order:

- `research/r23-frontier/00-branch-ingest-review.md` — complete live-branch reconciliation, split-limit review, coupled-proof repair, Chau adapter, and associated-graded Faber scope guard;
- `research/r23-frontier/01-terminal-synthesis-and-divisibility.md` — additional R23 synthesis: corrected toric residue, support-only Faber falsifier, actual high-degree Faber vanishing band, and the new simple-cluster divisibility theorem;
- `docs/proof-graph-r23.yaml` — current R23 dependency graph and blocked inferences;
- `docs/route-ledger.md` — active versus parked mechanisms;
- `docs/proof-graph.yaml` — retained historical graph.

Evidence labels remain literal. In particular the new arbitrary-`r` divisibility theorem below is **AUTHOR-PROOF** pending independent hostile review.

## Terminal normal form

The positive route remains the literal RNS residual

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U,
Q=beta H^s+V,
H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa,
```

with `U,V` inside their native exponent rectangles. Excluding every such polynomial solution closes the positive route; one genuine polynomial solution with verified noninvertibility is a counterexample. This is not a finite bounded problem.

## Established R23 frontier

**Zero-root gap closed.** Under the exact signed-face hypotheses the first shared face contains a nonzero complex root. A zero or repeated root may coexist with it, but the old “only zero root” escape is closed.

**Split finiteness closed.** Every normalized split subbranch over a nonzero root has finite `Q` limit. In `x=tau^A X, y=tau^(-B)` the reviewed full-polar/contact argument gives

```text
q >= (Bv-Au)/mu > B-A,
ord_sigma(dQ/dsigma)=e(q+A-B)-1 >= 0.
```

Do not spend another run proving branchwise finiteness.

**Simple-root target orbit identified.** The explicit source shear `(X,Y)->(X+Y,Y)` supplies Chau's monic frame without changing the target nonproper set. For `mu=1`, the local cluster has `r` index-one source branches and their finite target values form one irreducible degree-`r` orbit.

**Repaired `(2,3)` coupled gain.** In the primitive `B-A=1` sector at a simple nonzero root,

```text
p1(alpha)=p1'(alpha)=0.
```

The proof must retain the allowed homogeneous row-1 kernel and use the cluster trace on the degenerate `p1(alpha)=0` stratum. The `(2,5)` row remains a negative control.

**Universal scalar-Faber top filter.** With

```text
h=(u+v)/gcd(u,v),
c=s*min(u,v),
```

the highest homogeneous piece of `Phi_m(P)` fits the native `Q` rectangle iff

```text
m<=c  or  h|m.
```

This gives a filtered dimension bound, not coordinatewise erasure in a full scalar sum. The exact `(u,v,r,s)=(1,15,2,3)` support-only countercontrol shows that a forbidden low coefficient can be nonzero because lower homogeneous pieces of higher Faber modes cancel it.

A genuine coordinatewise band does hold:

```text
s*max(u,v) <= m <= s(u+v),  h not| m  =>  c_m=0.
```

Below that band keep the full inhomogeneous triangular support equations.

**New simple-cluster first-row divisibility — AUTHOR-PROOF.** In the primitive `(1,2)` chart, assume `v>u>0`, a simple nonzero face root `alpha`, and consume the reviewed split/Chau conclusions. Original-plane polynomial exactness gives zero individual residues on all `r` index-one source branches. Therefore

```text
ord_alpha p_j >= max(0, r-floor(j/2)),  1<=j<2r,
```

and in particular

```text
ord_alpha p1 >= r.
```

For a maximal-span squarefree face the native row-1 degree bound yields:

- even `u`: `p1=0` identically;
- odd `u`: `p1=C^r z^(-k) T(z)`, `k=floor((r-1)/2)`, `deg T<=k`.

Repeated roots, shorter faces, the zero root, and other primitive slopes remain outside this stronger global conclusion.

## Exact surviving configuration

The target minimal polynomial

```text
M_p(T)=prod_i (T-q_i(p))
      =T^r+b_1(p)T^(r-1)+...+b_r(p)
```

already satisfies

```text
b_k(p) in C[p],
deg b_k <= floor(k*s/r).
```

This is not enough: the Kummer polynomial

```text
T^r-beta^r p^s
```

satisfies these bounds.

Likewise, simultaneous polynomiality plus scalarity, literal support, maximal squarefree `(1,2)` face, and even the new `p1=0` restriction are compatible with the common-power control

```text
P=H_E^r, Q=beta H_E^s,
```

whose target orbit is Kummer but whose Jacobian is zero. The rational Kummer controls keep `J=kappa` but lose simultaneous original-plane polynomiality. A terminal argument must use the intersection of those two missing hypotheses, not either one alone.

## Ranked next work

### 1. First inhomogeneous row after `p1=0` — highest priority

Start with the strongest symbolic sector already exposed:

```text
mu=1,
primitive normal (1,2),
maximal-span squarefree face,
even u,
p1=0.
```

Substitute `p1=0` into the exact all-row RNS recurrence and find the **first row at which the nonzero Jacobian endpoint genuinely enters**. Compute that row simultaneously with the scalar-Faber/native-support equations.

A row counts as progress only if it does at least one of:

1. forces the next native coefficient to a strictly higher root-divisibility order;
2. kills a branch-distinguishing scalar Faber mode for a reason using the Keller equations;
3. forces `[C(p,q_i):C(p)]<r`;
4. produces a legal polynomial subtraction with a strictly decreasing invariant;
5. or constructs an exact polynomial survivor suitable for counterexample testing.

If it reproduces only old half-divisibility, an associated-graded support condition, or another necessary identity with no shrinkage, stop that row and switch mechanisms.

### 2. Target values via Laurent Faber evaluation

For each split branch do **not** assume individual Faber modes have finite limits. Expand

```text
Phi_m(P)|gamma_i = sum_nu a_{i,nu,m}(p) sigma^nu.
```

Impose cancellation of every negative power in the complete scalar sum and define

```text
q_i(p)=sum_m c_m a_{i,0,m}(p).
```

Combine these equations with native support and the low coupled rows. The target is an exact relation among the `q_i` that forces a proper subfield or factorization of `M_p(T)`.

### 3. Generalize the divisibility theorem only after the strongest sector is consumed

After the even-`u`, maximal-squarefree `(1,2)` sector is tested, extend in this order:

1. odd `u`, where `p1=C^r z^(-k)T` leaves only `k+1` parameters;
2. shorter squarefree `(1,2)` faces;
3. repeated nonzero roots, with valuation-theoretic control;
4. other primitive slopes `(A,B)`.

Do not jump immediately to arbitrary slopes if the exact `(1,2)` low-row system has not been exhausted.

### 4. Counterexample symmetry

At every surviving low-row system, solve it as a construction problem as well as an obstruction problem. A candidate counts only if `P,Q in C[x,y]`, `J(P,Q)=kappa!=0` exactly, and noninvertibility has an independent certificate. Rational pairs, pole-carrying formal solutions, finite jets, and zero-Jacobian common-power controls are not candidates.

## Parked routes

Do not reopen without a genuinely new producer: raw high D-adic/Faber-channel vanishing; carry-safe-channel extension; Kaliman-to-RNS transfer; residue-pairing rank; Keller-locus connectivity; simultaneous stripping; edge/row-only closure; fixed-support CAS escalation; support-independent finite dual certificates; generic H9/H10; conductor as an engine; raw branch counting; unrestricted approximate-root Tschirnhausen changes mislabeled as legal RNS moves.

Target eliminant polynomiality is also no longer a target by itself: it is already available and Kummer-compatible.

## Required controls

Keep the identity map; triangular/shear automorphisms; `P=x+y^d,Q=y`; Briancon; rational bracket-one common-power controls; simultaneous-polynomial zero-Jacobian common-power control; corrected-pole polynomial-`Q` control; D-adic carry falsifier; repeated-root split control; composite approximate-root control; target Kummer monodromy; `(2,5)` row-2 boundary; and `r=1` boundary.

A proposed universal argument that also kills an honest automorphism, ignores the Kummer controls, or survives unchanged at a boundary where the obstruction disappears is not ready for promotion.

## Evidence state

The branch-ingest replays on the reconciliation commit reported coupled `22/22`, split `4741/4741` plus independent `79/79`, Faber direct/census checks, and R23 ingestion `474/474`. The additional terminal-synthesis audit reports `251/251` exact assertions. These are scoped computational checks, not a repository-wide formal proof. Full repository fast gate and formal build have not been asserted here.

New mathematical claims remain **AUTHOR-PROOF** until a separate independent review. Terminal verdict: **OPEN**.