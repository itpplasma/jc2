# Singleton actual-field restriction and residual chart cells

26 September 2026. Worker continuation for `W16_SCOPE_ASSEMBLY`.
**Outcome: q=2,e=1 singleton excluded; remaining numerical cells classified as necessary possibilities, not realized charts.**

## Fixed source and exclusion

Keep one unchanged polynomial pair `P,Q in S=C[x,y]` with
`J(P,Q)=kappa in C*`, literal target `R=C[P,Q]`, `K=Frac(R)`,
`L=Frac(S)`, and the actual finite normalization `A` of `R` in `L`.
Let `Y=Spec(A)`, `X=Spec(S)`, and assume the complete actual missing
height-one boundary is the singleton `{D}`. For an actually admitted chart at
`D`, write its own parameters `(q,e)` and retain its actual target image
`Gamma`, residue degree `f=f(D/Gamma)`, and extension degree `mu=[L:K]`.
No auxiliary Kummer field is identified with `L`.

The reviewed singleton purity/ramification argument implies that some
height-one ramification occurs in `Y`; every retained height-one prime lies
in the etale source open `X`, so is unramified. Since `D` is the only missing
prime, it must carry that ramification. Thus its actual normal ramification
index satisfies `e>=2`. In the q>1 adapter, chart `e` is identified with
this actual index at the original prime. Consequently an actually admitted
singleton `(q,e)=(2,1)` is impossible. Separately, the reviewed same-source
q=2,e=1 adapter forces a distinct actual ramified missing prime, also
contradicting a complete singleton boundary. Neither route derives chart
admission from parameters.

## What actual-field deck rigidity says

For this singleton normalization, the reviewed rigidity theorem is
`Aut_K(L)=1`, where the group is for the literal extension `L/K`. Its
source-side bridge is essential: an automorphism fixes `R`, preserves its
integral closure `A`, and preserves ramification indices. Because `D` is the
unique ramified height-one prime, it fixes `D`, hence preserves
`X=Y\\D`; its restriction is a polynomial automorphism of `S` fixing both
`P` and `Q`. The nonzero Jacobian makes this restriction the identity
(locally at a fixed point, then globally). This conclusion concerns the
actual source field only. It supplies no nontrivial stabilizer or orbit
count in an auxiliary Kummer cover and, by itself, gives no further
inequality on the chart exponent `q`.

The reviewed actual-image degree accounting also retains all primes over
`Gamma`: at least one retained prime lies over `Gamma`, and therefore
`mu=e*f+sum_(C retained over Gamma) f_C >= e*f+1`.
Together with `e>=2`, this gives `mu>=3` and
`1<=f<=floor((mu-1)/e)`. These are necessary bounds only; no residue degree
is silently set to one and no statement about another actual missing prime
is used on the singleton branch.

## Residual singleton split

The source-side facts above leave these admitted chart parameter cells:

- `q=1,e=2` (the selected profile; its full same-pair coefficient consumer
  remains unresolved);
- `q=1,e>=3` (the complete same-array membership, endpoint, and exact-J
  system remains unresolved);
- `q>=2,e>=2` (including `q=2,e>=2`; same-source full-array exclusion or
  actual realization remains unresolved).

This is only a classification by necessary `(q,e)` restrictions. It neither
proves that an admitted chart exists in any listed cell nor excludes any of
them. In particular, singleton triviality of `Aut_K(L)` cannot be replaced
by a Kummer deck-group argument to discard q>1. All actual boundary primes
are still the complete singleton list `{D}`; all coefficient arrays, if a
profile is pursued, must be the full arrays of this same `P,Q` and include
both endpoints, literal source membership, termination, and exact nonzero
Jacobian.

**Disposition:** scoped exclusion and classification, no source witness and
no universal prime-count result. Reopening requires either a new reviewed
same-source restriction on the residual cells or a complete actual Keller
source realizing one of them.
