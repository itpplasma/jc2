# Singleton exclusion of an admitted q_chart=2, e=1 profile

26 September 2026. Continuation worker result for `W16_SCOPE_ASSEMBLY`.
**Scoped same-source corollary; independent review is required before promotion.**

## Claim and scope

For one unchanged polynomial Keller pair `P,Q in S=C[x,y]` with
`J(P,Q)=kappa in C*`, let `R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, and
`Y=Spec(A)` for the actual finite normalization `A` of literal `R` in `L`.
If the complete actual missing boundary `Y\X` consists of one prime `D`,
then no actually admitted chart at `D` can have `q_chart=2,e_chart=1`.

This is a singleton restriction, not a new proof of the conditional
q=2,e=1 adapter: that adapter is independently reviewed in
`luna-q2-e1-20260926/result.md` and its review. Its same-source conclusion
is that actual admission at a prime `D` with `(q_chart,e_chart)=(2,1)` forces a
*distinct* ramified actual missing prime. With `Y\X={D}`, this contradicts completeness
of the singleton boundary. Thus the q_chart=2,e=1 cell is absent from the
r=1 branch, even though chart parameters by themselves do not prove that
any chart is admitted.

## Carrier and parameter bookkeeping

Keep the same `P,Q`, nonzero constant Jacobian, and all actual missing primes
in `Y`. The chart parameter `q_chart=2` is the exponent in the source chart
relation `u^2=1/x`; it is not the target-output degree or the residue degree
`f(D/Gamma)`. The chart parameter `e_chart=1` is identified by the reviewed
q>1 adapter with actual normal ramification index `e(D/Gamma)=1` at the
original prime `D`; it is not `f`, and it is not an auxiliary deck-orbit
count. The conditional adapter's degree sum retains every prime over
`Gamma=pi(D)` and a distinct retained source prime in that same fibre.

The source inclusion remains `L -> E`, where `E` is the auxiliary Kummer
field used to realize the chart; no identification `L=E` is made. No partner
is inferred from Kummer deck orbits. No assertion about `Aut_K(L)` is needed
for this implication and none is inferred from a Kummer group. The singleton
normalizer restriction `Aut_K(L)=1` from the separate audited singleton
argument remains a distinct fact, not an ingredient here.

The coefficient carrier is still the one full finite pair of source arrays
for this same `P,Q`. Every chart membership row, both endpoints, polynomial
termination, and `J(P,Q)=kappa` remain part of the hypothetical admitted
source. This corollary neither solves a truncated row system nor combines
arrays from different primes. It uses the reviewed actual-source adapter,
which is uniform in the other actual primes and does not require a second
chart to be selected. A singular image curve is allowed; no smooth-image
hypothesis is inserted.

## Contribution and exact boundary

For `r=1`, this removes the actually admitted `(q_chart,e_chart)=(2,1)`
profile. It does not exclude other singleton `(q,e,beta)` profiles, including
`q=1,e>=3` or `q>1,e>=2`, nor prove universal chart admission or that every
source has `r>=2`. For `r>=2`, the already reviewed adapter places any actual
q_chart=2,e_chart=1 prime in that branch, but the conditional multi-prime
coefficient exclusion remains open. This therefore sharpens the singleton
case split without closing `W16_SCOPE_ASSEMBLY`.

It contributes nothing to `W16_INTEGRALITY`. In particular, chart
regularity and the identity `u^2=1/x` do not supply an element integral over
literal `R`; the retained `x=0` pole obstruction and the literal-R reciprocal
problem are unchanged.

**First falsifier for the scoped implication:** an actual singleton source
with an admitted q_chart=2,e_chart=1 prime. Such an example would force an
audit of the reviewed adapter's identification of `e_chart` with the actual
normal ramification index, its retained-prime contribution in the same
`Gamma` fibre, or the actual-normalization ramification theorem. A free
parameter tuple, an auxiliary cover orbit, or a truncated coefficient array
is not a falsifier.

No project state outside this result file is changed.
