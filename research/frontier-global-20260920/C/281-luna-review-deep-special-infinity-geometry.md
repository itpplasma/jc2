# Independent proof audit — deep special-infinity fibre geometry

VERDICT: PASS (scoped to the explicit family `p=t^4+a t`,
`q=t^6+(3/2)a t^3`, `a != 0`, and its actual local-generation source
consumer; not a universal special-infinity theorem)

## REVIEWED SCOPE AND FREEZE

The author packet is
`astra-deep-special-infinity-fibre-control.md`, SHA-256
`987d6232706ed4e78d4d6f02ff6a9113da276f051da604eb6acf00d24dd432ad`.
Its exact checker is
`astra-deep-special-infinity-control-check.py`, SHA-256
`4c219fb7c643386170237780d8addbb9c3d53aba72707ddb810f8cdeaed840f9`.

Frozen inputs used for the source/local-global suffix:

* torsion/35 series definition: `892a710565f9a6963238d83ed0c42e0a076ffd84f148b8f666564ff01c33f2bb`;
* C267 one-fibre review: `7a9ba962565d6cf1e995f9f1ea9766ca0326a34eca7676aaea6df7b425bd0c79`;
* C124 direct monic fibre lemma: `766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9`;
* C126 branch-separation review: `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`;
* C201/C202 actual-source interface and review:
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`,
  `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.

No repository or Git state was changed.

## FIRST BAD BRIDGE

None in the stated family and local-generation criterion. The packet does
not infer a collapsed fibre from deepest infinity; it proves the opposite for
all affine linear directions and supplies a separate based tangency corridor
that generates the fourth puncture from the triple-point local image.

## 1. FINITE BIRATIONAL FAMILY AND EXACT SINGULARITY

Writing `u=t^3`, the identities

    p=t(u+a), q=u^2+(3/2)au,
    u=(8q^2+6a^2q-8p^3)/a^3,
    t=p/(u+a)  (u != -a)

prove `C(p,q)=C(t)` for `a != 0`; monicity of p makes the map finite.
The only multiple-image fibre is `u=-a`, whose three parameters map to
`(0,-a^2/2)`. The derivatives have no common zero, so the normalization is
immersive. At those three parameters the tangent slopes are `t^2/2`, which
are distinct; the unique finite singularity is therefore an ordinary triple
point. The displayed monic degree-four equation is the reduced irreducible
image equation, not a mistaken normalization-degree power.

The infinity expansion after `z=p^(1/4)` has no positive forbidden terms
`z^5,z^3,z^1` and has nonzero first later term of exponent `-3`, matching
exactly the type `(4,6), m'=2` deepest-level series definition. No
nonbirational conclusion is imported from that vanishing.

## 2. EVERY AFFINE LINE HAS MORE THAN ONE IMAGE POINT

The flex Wronskian is

    W=3t(16t^6+4at^3+3a^2).

For `a != 0` all its zeros are simple. Hence an immersed smooth branch has
line contact at most three. At the triple point the branches are nonflexed
with distinct tangents, so any line has total contact at most `2+1+1=4`.

For `L=alpha*p+beta*q`, `beta != 0` gives degree six, while `beta=0` gives
degree four. A fibre consisting of one image point would require every root
of `L(t)-c` to lie over that point, contradicting the contact bounds. In the
vertical case smooth contacts have order at most two and the triple has total
order three. Adding an affine constant does not change this argument, and
every affine target coordinate has exactly this form. Thus no affine target
change produces a collapsed finite fibre.

## 3. REAL TANGENCY CORRIDOR AND BASED CONNECTORS

Scaling by a cube root of `a` reduces the geometry to `a=1`, so the complex
affine equivalence transfers the result back to every nonzero `a`.
For `p=t^4+t`, let `b=4^(-1/3)` and `x_c=-3b/4`. On
`x in (x_c,0)`, p has two real roots `t_-< -b < t_+<0` and two nonreal
conjugate roots. Their q-values satisfy `y_-<y_+`; equality would be an
additional multiple image. The nonreal roots have nonreal q-values, since a
real q-value would identify a conjugate pair. Therefore the real interval
`I_x=[y_-,y_+]` contains exactly its two endpoint punctures throughout the
open corridor. At `x_c` it is a genuine simple vertical tangency
(`q'(-b) != 0`, `p''(-b) != 0`), so `I_x` is an actual transported
vanishing arc, not a braid fingerprint.

Choose `x_0<0` close enough to zero. A small disk `D` around the triple image
contains exactly the three punctures tending to it; the fourth puncture tends
to `(0,0)` and lies outside. A thin disk `E` around `I_(x_0)` contains the
two endpoint punctures and misses the nonreal pair. The thickness can be
chosen so `D intersect E` is a disk containing only the shared puncture, and
`D union E` is a disk containing all four. The basepoint and connectors are
chosen in the overlap, so the shared meridian is literally the same based
loop in both disks.

## 4. LOCAL GROUP SURJECTS GLOBALLY

The packet's uniform lemma applies with `n=4`: `D` supplies the local image
of the rank-three punctured-fibre group. The two-puncture group of E adds a
meridian `beta` for the fourth puncture and shares `alpha` with D. Van Kampen
on the two disks gives the rank-four fibre group. Transporting E along the
actual simple-tangency path puts the curve in the smooth local chart
`x-x_c=z^2`; its two positive normal meridians are equal in the local affine
curve complement. Thus `beta=alpha` in the actual global complement, with no
unstated conjugator, and the whole generic-fibre group lies in the image of
the triple-point local group.

The fixed curve's equation is monic in y. C267's direct one-polynomial
Zariski--van Kampen lemma therefore makes a generic vertical-fibre group
surject onto `pi_1(C^2 minus C)`: bounded x bounds all roots and q-values,
and restoring the finite exceptional x-fibres kills base meridians modulo
fibre words. This is a fixed-member monic argument, not a universal
coefficient-space transfer. Choosing the global fibre basepoint in `D union
E` proves the local triple group surjects onto the whole affine complement.

Consequently, if this curve were the COMPLETE irreducible nonproper divisor
of a Keller map of degree `mu>1`, the global transitive sheet action would
be generated by the triple-point local group. C267's orbitwise C126
missing-branch argument then forbids local transitivity because the complete
component has retained degree strictly below `mu`. This is an actual-source
contradiction, not a permutation fingerprint. Degree one is separately the
birational-Keller case.

## 5. BOUNDED ALGEBRA CHECK AND NONCLAIMS

Running the frozen checker under Python 3.14.7 exits 0. It verifies the
inverse/resultant identities, immersion, squarefree Wronskian, nonflex triple,
infinity expansion, the `a=1` discriminant, and deliberate wrong-coefficient
and `a=0` mutations. It does not certify the corridor or topology.

The result is only this explicit `a != 0` family and the displayed based
corridor criterion. It does not classify all deepest special-infinity
members, restore C119--125 member transfers, cover `a=0`, a component inside
a larger divisor, or prove unrestricted JC2. Reopen if the source loses the
actual tangency path/common basepoint, if the fixed-curve monic ZVK lemma is
replaced by a universal-member assertion, or if completeness/irreducibility
and the C126 actual-source hypotheses are weakened.
