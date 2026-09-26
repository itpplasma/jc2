# W16 chart selector: uniform retained-reciprocal consumer

25 September 2026. Scoped author derivation. This packet isolates and spells
out a consumer uniform in every admitted chart parameter; it does not prove
the selected-cell selector or the required chart integrality theorem. The
same consumer is already present in the existing coverage and q>1 packets,
so this is consolidation, not a new mathematical advance. No graph, queue,
plan, or promotion state was changed.

## Claim and scope

Let an actual plane Keller pair have original source ring

```text
S = C[x,y],   K_source = Frac(S),   R = C[P,Q] subset S.
```

For any actual missing prime and any admitted retained chart from the reviewed
source adapter, write its original-source coordinates as `(x_i,y_i)` (a
polynomial coordinate frame of the same source), and its chart coordinate as
`u_i`, so that

```text
u_i^(q_i) = 1/x_i,   q_i >= 1,
K_source subset K_cover,i,
R = C[A_i,B_i] under chart pullback.
```

Here `A_i=P o lambda_i`, `B_i=Q o lambda_i`; the equality of literal output
rings means the pullback identifies `C[P,Q]` with `C[A_i,B_i]`. It follows
from algebraic independence of `P,Q` and dominance of the admitted chart.

**Uniform consumer.** If `u_i` is integral over the literal ring
`C[A_i,B_i]` in `K_cover,i`, then no such actual Keller source exists. More
weakly, it suffices directly that `1/x_i` be integral over `C[A_i,B_i]`.
This holds for every `q_i,e_i,beta_i`, for smooth or singular partial
normalizers, and separately for every actual missing prime to which the
adapter applies.

## Proof

Suppose `u_i` is integral over `R`. Then it satisfies a monic equation

```text
u_i^N + r_(N-1) u_i^(N-1) + ... + r_0 = 0,    r_j in R.
```

Integral elements over a ring form a ring, so `u_i^(q_i)` is integral over
`R`. By the actual chart relation, this power is `1/x_i`, which belongs to
`K_source` even if `u_i` itself belongs only to the Kummer extension
`K_cover,i`. A monic equation for `u_i^(q_i)` over `R` therefore holds in
`K_source`. Since `R subset S`, the same equation makes `1/x_i` integral
over `S`. But `S=C[x_i,y_i]` is integrally closed in `K_source`, so it would
force `1/x_i in S`; this is impossible for a polynomial coordinate `x_i`.
The direct weaker hypothesis, integrality of `1/x_i` over `R`, gives the same
last contradiction immediately.

This does not descend `u_i` from `K_cover,i` to `K_source`. It only uses its
power, which lies in the original source field. No identification of the
cover with a new Keller source is made. The residue degree `f_i` of the
finite target map and the stabilizer/tangential degree `g_i` of the chart
cover are different data and do not enter this normality argument; in
particular no equality or comparison between them is assumed. The argument
also does not combine different missing primes: it applies to each actual
prime's own chart and coordinate.

## What this resolves, and what it does not

This proves the “uniform consumer” side of the task in the following precise
sense: a future chart theorem need not select `q=1,e=2,beta(w)=w` if it
proves literal `C[A_i,B_i]`-integrality of `u_i` (or just `u_i^(q_i)`) for a
chart arising from an actual source. It works uniformly over arbitrary
admitted parameters and correctly handles `K_source` versus `K_cover`.

This implication is not new: `coverage-alternatives/result.md:42-43` already
states `iota_i(1/x_i)=u_i^q_i` and the normality consumer; the reviewed q>1
packet `research/lane-depth/W16/chart-coverage/q-greater-one/result.md:192-197`
explicitly uses `u^q` to preserve the field distinction. The present capsule
expands that implication as a standalone proof. It does not close the queue
task's original-source selector or add a new W16 result.

It is not itself a universal W16 exclusion. The source-admission theorem
supplies the chart and exact Jacobian, not integrality. The q=1 exact-J
terminal key-form case remains open; for q>1, the source/chart intersection
criterion is in the cover and does not prove integrality over the literal
output ring. No result here shows that any actual hypothetical source has
the selected q=1 cell, or that all admitted cells have the needed
integrality.

**First remaining gap:** prove `u_i` or `u_i^(q_i)` integral over the literal
`C[A_i,B_i]` for at least one admitted chart of every hypothetical source,
or independently exclude every chart parameter class. Existing q=1
coefficient work stops at the nondividing key form; q>1 remains a distinct
Kummer-field algebra problem.

**Falsifier:** an actual admitted Keller chart with a verified monic equation
for `u_i` over the literal output ring would contradict normality of its
original source. Such an alleged example must therefore reveal a failed
source-ring identification, a non-original coordinate, or a failure of the
admission hypotheses. A chart-only pair or a finite-jet model is not a
falsifier.

## Frozen evidence

Task-start base: `638e6689db33b17fec5a14e9947e5e32feec6b5d`. The current
source-to-chart partition and its independent review establish the actual
per-prime admission with arbitrary `q,e,beta`, and explicitly distinguish
`f` from `g` and `K_source` from `K_cover`. The q>1 intersection audit
independently records `u^q=1/x` in the source field and not `u` itself.
Input digests are recorded in `freeze.json`. A fresh independent Luna audit
is pending.
