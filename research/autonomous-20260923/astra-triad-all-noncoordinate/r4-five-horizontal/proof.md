# The five horizontal boundary curves in the actual R4 r=4 source

23 September 2026. Owner: `astra_triad_all_noncoordinate`.
Base: `45b3fd8d73c77e7577536949998fcc677f58bed7`.
**AUTHOR-PROOF of an actual-source adapter. Fresh independent review is
required. The R4 r=4 carrier is not excluded.**

## Exact carrier and conclusion

Let `F:A2_(a,b) -> A2_(x,y)` be an actual plane Keller map of field
degree eleven. In the reviewed R4 frame its complete nonproper divisor
is `D union D'`, with `D={x^2=y^3}`. Its full finite normalization has
exactly two missing primes:

```
E over D:    (normal index, residue degree)=(3,2),
E' over D':  (normal index, residue degree)=(2,1).
```

The normalization of `D'` is `A1` and `deg(y|D'^nu)=4`. Put
`u=y o F`, `v=x o F`, `X=A2_(a,b)`, and `k=C(u)`. Use the reviewed
actual-source three-polar residue adapter, with its original polynomials
`A,B`, to set

```
W=B-A,       (A,B)=C[a,b],       ABW!=0,
t=B/W,       C(u,t)=C(a,b),
B Jac(u,A)-A Jac(u,B)=ABW.
```

Denote the birational morphism to the new ruled target by

```
phi=(u,[B:W]): X -> T=A1_U x P1_t.
```

Let `Xi=V(ABW)` in the original plane, `V=X-Xi`, and `O=phi(V)`.
Then the following conclusions hold.

1. `V -> O` is an isomorphism onto an open subset of `T`.
2. The horizontal codimension-one components of `T-O` are exactly
   `t=0`, `t=1`, `t=infinity`, and two further **distinct irreducible**
   curves `H_E,H_E'`. Their degrees over `A1_U` are respectively
   `1,1,1,4,4`. The last two cannot be constant `t`-sections.
3. Any other codimension-one component of `T-O` is a complete vertical
   fibre `U=c`. If their number is `s`, and `Xi` has `n` irreducible
   components, then `n=4+s`. No assertion `s=0` is made.
4. On the same generic complete source curve `P1_k`, the mate `v` has
   pole orders `alpha,beta,gamma>0` at `t=0,1,infinity`, with
   `alpha+beta+gamma=11`. The two finite omitted points have residue
   degrees four over `k`, with ramification indices three and two for
   the map defined by the actual mate.

Thus the complete horizontal boundary has five irreducible curves,
not eleven sections. The two four-point geometric sets retain their
original missing-prime markings. This is a source-specific statement;
it is not a consequence of the generic triad hypotheses alone.

The consumer is a global boundary-incidence or marked-mate argument for
the actual R4 `r=4` carrier. The first checkpoint is the same-field
transport of these two missing primes. A merger of them, an additional
horizontal curve, or any altered projection degree would invalidate
this adapter. The proof below rules out all three possibilities.

## 1. The same complete generic curve

The separately frozen R4 `r=4` source reduction now has a fresh Luna
scope pass in `../../campaign-r4-f2-highr/review-luna/review.md`.
Its directional calculation uses both actual missing primes:

```
R_y=(3-1)*2*2+(2-1)*1*4=12.
```

Riemann--Hurwitz gives `2g+k_polar=3`; the reviewed elliptic one-polar
exclusion leaves `(g,k_polar)=(0,3)`. There are eight additional finite
omitted geometric points, four from each of the two missing primes.
No smooth-branch assumption on `D'` is used.

Let `N` be the actual finite normalization of `A2_(u,v)` in
`L=C(a,b)`. Let `Z` normalize `A1_U x P1_v` in the **same** field `L`.
The finite-`v` chart of `Z` is exactly `N`, because integral closure
commutes with localization. The original specified `X` is unchanged.

The reviewed polar-section construction, in its three-polar scope,
gives three disjoint degree-one polar sections on `Z`. On the generic
fibre they give three distinct `k`-rational points. The normal proper
generic curve `Z_k` is smooth in characteristic zero and has genus
zero, so these points identify it with `P1_k`. The residue adapter's
coordinate `t` is precisely the coordinate sending them to `0,1,infinity`.

The generic source open `X_k` differs from `Z_k` at exactly those three
polar points and the generic points of the two finite missing primes.
Indeed the finite-`v` chart is the actual finite normalization, whose
missing divisor has precisely `E,E'`. Possible isolated missing points
or vertical phenomena disappear upon passage to the generic `u`-fibre.
No horizontal prime can disappear in that localization.

## 2. Missing-prime transport with residue fields preserved

Both finite missing primes dominate the `u`-line. At their generic points
the degree towers are

```
[C(E):C(u)]  = [C(E):C(D)] [C(D):C(y)]  = 2*2=4,
[C(E'):C(u)] = [C(E'):C(D')] [C(D'):C(y)] = 1*4=4.
```

Here `C(D)=C(D^nu)` and similarly for `D'`. These are residue degrees
and projection degrees, not the normal indices three and two. The cusp
normalization `(x,y)=(z^3,z^2)` gives the first projection degree two.
The second degree four is the stipulated actual `r=4` hypothesis.

An irreducible horizontal prime on a normal surface over `A1_U` becomes
one closed point of its normal generic curve. Its residue field is the
same function field as that of the prime. Thus `E` and `E'` become
distinct degree-four closed points `p_E,p_E'` of `Z_k`.

There is no need to assert that the rational map from the entire surface
`Z` to `T` is a morphism at every special-fibre point. On their complete
generic curves it is the **isomorphism**

```
Z_k -> P1_k
```

induced by the same field coordinate `t`. An isomorphism of normal
proper curves preserves individual closed points and their residue
fields. Therefore `p_E,p_E'` remain distinct degree-four closed points
in `P1_k`. They cannot merge with each other or with a polar point.

Let `H_E,H_E'` be their closures in `T`. The closure of an integral
generic point is irreducible. Its function field and degree over
`C(U)` are unchanged, so both horizontal curves have degree four.
They are distinct from each other and from the three marked sections.
A constant `t`-section has degree one over `U`, so neither is such a
section. This also proves that the eight geometric finite omissions
form exactly two irreducible four-point orbits over `k`.

## 3. The actual birational open image

For completeness, the source-to-open-image step is explicit. The
unit ideal makes `[B:W]` a morphism on all of `X`. As in the reviewed
marked-component calculation, comaximality and the exact identity make
every component of `Xi` vertical for `u`. Thus passing from `X` to `V`
does not change the generic `u`-fibre.

On `V`, the coordinate `t` is finite and avoids `0,1`, and

```
Jac_(a,b)(u,t)=AB/W
```

is a regular unit. Consequently `phi|V` is etale. It is also
birational, because `C(u,t)=L`. The birational etale morphism lemma
(equivalently, the birational separated quasi-finite case of Zariski's
Main Theorem with normal target) makes it an open immersion. This
proves conclusion 1 without asserting that the full `phi` is finite.

After localization at the generic base point, `O_k` is exactly the
image of `X_k` under the isomorphism of complete curves from Section 2.
Its complement is exactly

```
{0,1,infinity,p_E,p_E'}
```

as a set of closed points over `k`. Horizontal prime divisors of a
closed subset of `T` correspond to the closed points of its generic
fibre. Sections 1--2 therefore exhaust the horizontal codimension-one
complement of `O`. An additional horizontal component would give an
additional generic omitted point, contrary to the complete same-source
description. This proves conclusion 2.

A vertical irreducible curve in `A1_U x P1_t` is a whole fibre `U=c`.
The closed complement has only finitely many irreducible components,
so the remaining divisorial complement is a finite list of such fibres.
There may also be finitely many isolated complement points; they do not
enter the divisor count below.

## 4. Vertical omissions are retained

The previously recorded general rank balance is included here only to
specialize it to the five proved horizontal curves, not as a new
universal obstruction.

The group `Cl(T)` is `Z`, and each section has class a generator. If
the complement has `q=5+s` prime divisors, divisor localization gives

```
0 -> O(O)^*/C* -> Z^q -> Cl(T) -> Cl(O) -> 0.
```

On the source side,

```
O ≅ Spec C[a,b,1/(ABW)].
```

This is a UFD, and its units modulo constants form a free abelian group
on the `n` distinct irreducible factors of `ABW`. The three sections
already make `Z^q -> Cl(T)` surjective. Taking ranks gives

```
n=q-1=4+s.
```

No finite-degree bound in the `t` direction or bound on `s` follows.
In particular `n=4` is licensed only after a separate proof that no
vertical fibre is omitted. For a given `c`, its vertical fibre is
omitted from `O` precisely when every irreducible component of the
original smooth fibre `u=c` belongs to `Xi`. The generic-fibre argument
does not exclude this degeneration.

## 5. The actual mate and an exact generic dictionary

Let `alpha,beta,gamma` be the positive pole orders of the actual mate
`v` at `t=0,1,infinity`. Its map on the complete generic source curve
has degree eleven, so

```
alpha+beta+gamma=11.
```

The two transported degree-four points are disjoint from these poles.
They have ramification indices three and two, respectively, for the
actual map to `P1_v`. This follows either from generic transverse
base change of the original tame finite-normalizer maps, or from the
same discrete valuations after localization over `C(u)`. Since the
characteristic is zero, the vanishing orders of `dv` there are two and
one. On the retained source `X_k`, the Keller equation makes `dv`
nowhere zero. Thus

```
div(dv)=2[p_E]+[p_E']
        -(alpha+1)[0]-(beta+1)[1]-(gamma+1)[infinity].
```

The degree check is `2*4+4-(11+3)=-2`, as required on `P1`.
The rational differential divisor keeps the same original mate; an
arbitrary rational function of degree eleven is not substituted.

Equivalently, let `R(t),S(t)` be the monic irreducible quartics over
`k` defining `p_E,p_E'` in the finite `t` chart. They are distinct and
coprime, and `R(0)R(1)S(0)S(1)!=0`. Then for some `lambda in k*`,

```
dv/dt = lambda R(t)^2 S(t) /
                 [t^(alpha+1)(t-1)^(beta+1)].
```

The power at infinity is `gamma-1`, as follows from the degree of this
displayed quotient. No coefficient has been asserted polynomial in
`u`; all lie in `k=C(u)` at this stage. This dictionary is a consequence
of the actual-source adapter and supplies no additional exclusion by
itself. The Sol marked-passport task may use it without changing carriers.

## Scope, closest controls, and first gap

The abstract degree-eleven branch-cycle control in the reviewed R4
reduction verifies a cover of a line; it has neither this original
plane embedding nor these two global irreducible degree-four boundary
curves. Conversely the old generic triad controls do not carry the
actual pair of finite missing primes. Those are the extra data used
here; the number five cannot be inferred from a generic triad.

The degree-nine submersion countercontrol in `../proof.md` has only
one rational puncture and a cubic multisection. It explicitly fails
this five-horizontal contract. The three-hyperbola control has an
additional contracted line and a different complete missing divisor;
it likewise supplies no realization of this source-specific contract.

The remaining implication is a global exclusion or construction of
the original plane with these five horizontal curves, all vertical
omissions, the exact source triad identity, and its actual polynomial
mate. This adapter does not resolve that implication, rule out `r=4`,
cover `r>=5`, or address `mu>=12`. The dimension-two step is the
isomorphism of complete one-dimensional generic curves and the
correspondence between horizontal prime divisors and their closed
points. It is inapplicable to the three-dimensional control.

No finite search or CAS inference is used. Review should reconstruct
the localization, the residue-field towers, exhaustiveness of the
horizontal complement, and the explicit retention of vertical
omissions. Exact base and dependency digests are in `freeze.json`.
The worker changes no authority file, index, commit, or remote branch.
