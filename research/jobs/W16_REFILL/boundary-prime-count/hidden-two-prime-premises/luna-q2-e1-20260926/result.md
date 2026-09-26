# Actual q=2, e=1 chart forces a second missing prime

26 September 2026. Worker result for `W16_SCOPE_ASSEMBLY`.
**Conditional proof / genuine narrowing; actual chart admission remains a premise.**

## Claim

Let `S=C[x,y]`, `R=C[P,Q]`, with the unchanged polynomial Keller pair
`J(P,Q)=kappa in C*`, `K=Frac(R)`, and `L=Frac(S)`. Let `A` be the
ordinary finite normalization of `R` in `L`, `Y=Spec(A)`, and
`X=Spec(S) subset Y` the actual source open. Assume the reviewed actual-chart
admission gives an actual missing height-one prime `D` with parameters
`q_D=2`, `e_D=1` (so `n_D=q_D+e_D=3`). Then the complete actual missing
boundary contains a distinct ramified height-one prime. In particular its
actual prime count is at least two.

This is conditional on that chart being admitted for the same source. It does
not assert existence of a source or chart from the abstract parameter cell.

## Proof

Write `mu=[L:K]`. The image curve `Gamma=pi(D)` is irreducible. For a target
equation `h` of `Gamma`, `h(P,Q)` is nonconstant: `P,Q` are algebraically
independent because their Jacobian is nonzero. Thus its zero locus in `X=A2`
contains a curve. The source map is quasi-finite, so each irreducible source
curve in this locus dominates `Gamma`; its closure in `Y` is a retained
height-one prime `C` over `Gamma`, distinct from `D`. At the generic points,
the source map is étale, hence `e(C/Gamma)=1`. The finite-normalization degree
sum over the target DVR gives

```text
mu = sum_(E over Gamma) e(E/Gamma)*f(E/Gamma)
   >= e(D/Gamma)*f(D/Gamma) + f(C/Gamma)
   >= 1 + 1 = 2.
```

The chart's `e_D=1` is the actual normal ramification index, not a Kummer
deck-orbit count: the reviewed q>1 source/chart result explicitly identifies
the exponent `e-1` in
`Jac_(u,c)(A_D,B_D)=-q_D*kappa*u^(e_D-1)` with the normal different at the
original actual prime `D`. Thus this chart has index one there. The same
review keeps the chart intersection inside the image of the original source
ring; it does not replace `L` by the auxiliary Kummer field. For q=2 the
quotient stabilizer parameter also satisfies `g_D | q_D` and
`gcd(g_D,e_D)=1`, hence `g_D=1`, but this auxiliary stabilizer fact is not
used in the prime-count argument.

Since `mu>1`, the independently reviewed actual-normalization theorem forces
some ramified height-one prime of `Y`. The source open `X` is étale over
`Spec(R)` by `J=kappa`, so every such prime lies in the actual missing
boundary. It cannot be `D`, whose actual index is one. It is therefore a
distinct actual missing prime `D'`, with `e(D'/pi(D'))>1`.

## Scope and dependencies

The proof uses the retained prime in the same fiber to establish `mu>1`, then
the ramification-existence theorem to force a different missing prime. It
does not fabricate a partner chart or assume that `q=2` has a second deck
orbit. It neither uses nor infers a statement about `Aut_K(L)` from an
auxiliary Kummer group. It leaves all actual primes and their residue degrees
in the DVR degree sum.

Reviewed inputs: `research/lane-depth/W16/chart-coverage/q-greater-one/result.md`
and `research/lane-depth/W16/chart-coverage/q-greater-one/review-independent/review.md`
for the q>1 source/chart Jacobian, actual ramification index, and quotient adapter;
`research/jobs/W16/normalization-exact-j-defect/integral-generator-derivative-continuation-20260925/addendum.md`
and its independent review for existence of an actual ramified boundary
prime in degree greater than one; `research/jobs/W16/chart-coverage/actual-overlap/result.md`
for the distinction between actual normalizer boundary and auxiliary covers.

No claim is made about a q=1-to-q>1 transfer, universal source coverage, or
the full W16/JC2 theorem. This only closes the prime-count adapter for an
actually admitted `q=2,e=1` chart.
