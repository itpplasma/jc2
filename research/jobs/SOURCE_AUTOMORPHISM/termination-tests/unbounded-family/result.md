# Arbitrarily large finite-jet-preserving shears obstruct intrinsic descent

25 September 2026. AUTHOR-PROOF; independent review pending. No graph, queue,
PLAN, or status file is changed.

Review base: `1c36e604b4814b49c79f66441e3394ea443f70bf`; the task context and
cited mathematical inputs were rechecked at this base.

## Claim and scope

Test a proposed well-founded decreasing quantity against the legal upper
shears that preserve a fixed finite jet in the reviewed literal chart. The
result rules out strict descent for every legal shear and rules out treating
raw coordinate degree or support width as an invariant of the source map. It
does not rule out a one-sided canonical normalizer, and it does not preserve a
full formal chart or any additional unverified global mark.

## Exact high-tail family and retained finite jets

Fix an existing polynomial pair `F=(P,Q)` with `J(P,Q)=kappa != 0` and set
`phi_N(x,y)=(x+y^N,y)`, `F_N=F composed with phi_N`. This is a polynomial
automorphism with inverse `phi_{-N}(x,y)=(x-y^N,y)` and determinant one, so
`F_N` is polynomial and `J(F_N)=kappa` exactly. The induced source maps and
their finite target normalizers are isomorphic over the same target. Any
invariant of that source map under source-coordinate isomorphism is therefore
unchanged along this family.

Use the reviewed chart

```text
t=xy, B=x^(m+1)y^m, x=B/t^m, y=t^(m+1)/B,
E: B=c+t*s, M: s=ell+t*w, m>=2, c!=0.
```

Pulling the old coordinates back by `phi_N` gives, exactly,

```text
epsilon = y^N/x = t^L/B^(N+1),   L=(m+1)N+m,
t' = t*(1+epsilon),        B' = B*(1+epsilon)^(m+1).
```

At the specified centre `B=c+O(t)`, this yields

```text
t'/t - 1 = O(t^L),   B'-B = O(t^L),
s'-s = O(t^(L-1)),    w'-w = O(t^(L-2)).
```

Thus for any fixed finite list of the reviewed chart jets, every sufficiently
large `N` retains those jets. In the `m=2` chart, `L=3N+2`, so the first
possible `w` change is at order `3N`; any fixed `w`-jet is retained once `N`
is large enough. More precisely, jets through order `K` in `w` agree if
`L-2>=K+1` (for `m=2`, it suffices that `3N>=K+1`). The full formal chart is
changed: for `h=y^N`, its first
`w`-coefficient defect is `3*c^(-N)*t^(L-2)`, which is nonzero. This agrees
with the separate full-chart audit: pointwise preservation of the whole chart
allows no nonidentity upper shear.

## Exact whole-pair control

Take the polynomial automorphism `F=(x,y+x^2)`. Then for every `N>=2`,

```text
P_N = x+y^N,
Q_N = y+(x+y^N)^2 = x^2+2*x*y^N+y^(2N)+y,
J(P_N,Q_N)=1.
```

Both components have positive `x`-degree. Their subleading-coefficient
quotients are exactly

```text
q_P = a_0/a_1 = y^N,
q_Q = b_1/(2*b_2) = y^N.
```

For a fixed allowed cutoff `M>=2` and `N>=M`, the reviewed joint
normalization chooses the legal shear `h=-T_M(q_P)=-y^N`. It returns the
original pair exactly: `F_N composed with phi_{-N}=F`. Hence this family is a
positive control for the one-sided joint coefficient normalizer, not a
counterexample to that normalizer.

In original coordinates, however,

```text
deg_total(P_N)=N,       deg_total(Q_N)=2N,
W(P_N)=N+1,              W(Q_N)=2N+2,
```

where
`n_plus(T)=max({0} union {i-j : (i,j) in supp(T)})`,
`n_minus(T)=min({0} union {i-j : (i,j) in supp(T)})`, and
`W(T)=n_plus(T)-n_minus(T)`. These equalities follow directly from the
displayed monomials. The capacities
`W(T)-deg T(x,0)-deg T(0,y)` are both zero for every `N`, so the example also
exhibits unbounded coordinate width with stable capacity. This is an actual
polynomial automorphism control; it is not a noninvertible Keller source.

More generally, the reviewed width theorem gives, for any `T` of positive
`x`-degree `d` with leading `x`-coefficient of `y`-degree `r`, and all
sufficiently large `N`,

```text
W(T composed with phi_N)=n_plus(T)+N*d+r.
```

Thus, conditional on any actual pair with positive `x`-degree outputs, both
coordinate widths can be made unbounded while the same fixed finite chart
jets and full Jacobian are retained. This is conditional orbit growth; it
does not construct a split Keller source.

## Termination consequence and exact restriction

The moves `phi_N` and `phi_{-N}` both lie in the same high-tail subgroup when
`N>=M`, and both preserve the same fixed finite jets. They give the exact
two-step cycle `F -> F_N -> F`. Consequently:

1. no source-isomorphism invariant can strictly decrease along these moves;
   it is constant on the source-coordinate orbit;
2. no well-founded quantity can strictly decrease on **every** legal
   finite-jet-preserving shear transition, because the inverse transition is
   also legal; and
3. raw coordinate degree and support width are not bounded on this orbit and
   cannot be promoted to source invariants.

This does not defeat a specified one-sided selection rule. The reviewed joint
lemma supplies a precise restricted repair. Fix a finite-jet cutoff `M>=2`.
For positive `x`-degrees in one of the reviewed cases, the high tails agree:
`T_M(q_P)=T_M(q_Q)`. Define the coordinate-dependent whole-pair tail defect
`delta_M(F)=deg_y(T_M(q_P))`, with `delta_M=0` when the tail vanishes. If
`delta_M>0`, the uniquely selected shear

```text
h = -T_M(q_P) = -T_M(q_Q) in y^M*C[y]
```

sets `delta_M` to zero in one step and preserves the specified finite chart
jets once `M` is chosen large enough. For `(d,e)=(1,1)`, require `M>=2`;
cutoff one fails by the reviewed `P=x, Q=x+y` control. Zero-`x`-degree
cases use their single existing quotient as the definition of `delta_M`, as
in the joint result.

`delta_M` is a defect of a chosen coordinate representative, not a source
invariant. The result proves one-step termination only for this canonical
high-tail coefficient normalization. It proves no strict decrease of total
pair degree, no all-word termination, and no preservation of additional
coordinate-bound marks. Those require an explicit mark set and a separate
check of the selected move.

## Closest reviewed controls and nonclaims

- The marked-shear proof and Luna review establish finite-jet preservation,
  full-`J` transport, width growth, and uniqueness only modulo the specified
  high-tail subgroup.
- The joint-remainders result and Luna review prove the shared quotient tail
  and the one-step subgroup normalizer, including the `(1,1)` cutoff caveat.
- The reviewed row-8c shear-width control is stronger but conditional on an
  actual split Keller source: it transports the same target divisor, active
  support, selected primes, and finite jets while width grows. Its control
  examples do not construct that source.
- The termination audit separates finite jets from the full formal chart;
  the long-cycle audit excludes its stated alternating nonlinear words at
  `D0`, not every automorphism or every selection rule.

The first remaining gap is the exact consumer-required global mark set and a
selection rule preserving it. If that set allows only finite chart jets, the
canonical coefficient-tail defect above survives as a restricted tool. If
the entire pointwise formal chart is required, the upper-shear move set is
trivial. No source existence or JC2 conclusion follows here.
