# Independent Luna audit: two-chart completion control

22 September 2026.  This is a fresh proof audit of the frozen two-file
packet.  I read `AGENTS.md`, `PLAN.md`, the frontier context, the complete
`proof-audit` skill, and the two closest D0 controls cited by the packet.  I
did not edit the candidate, `PLAN.md`, the graph, the route ledger, or status
state.

## Freeze and verdict

The review input is base revision
`6c96fd02c796b0ed6b586826d9a04dfbea4644c5`; the canonical sorted
`/dev/null` two-file patch digest is
`4e48658b46d978bd0add55f1053571796f01f876758e3a934f5bf718e81577d1`.
The individual input hashes are:

```text
proof.md   37dd1f0410374a4a835d6bc1a53d1ffa80babf733675253d550825605c2a99f7
check.sage 474a4506b753ded051eb9e2aa8cfac76e77f30a8d31179ba9a87ae448e9deed7
```

VERDICT: PASS (scoped)

REVIEWED SCOPE: the two plane charts and their symplectic transition; the
conditional completion lemma under (BD); the complete polynomial presentation
of `Z'`, absence of extra components, the global open immersion, smoothness,
the exact primitive and canonical divisor, and the fibration/boundary claims;
the degree `delta>=4` companion and its conditional cubic decoding bound.

FIRST BAD BRIDGE: none within the stated claims.  (BD) remains an explicit,
unverified hypothesis: the quoted 2024 source is not a substitute for the
unretrieved Gurjar--Miyanishi primary theorem.

## Evidence

### Source charts and degree control

The two substitutions satisfy `x^2w=v(v-a)` and have Jacobian `x^2` in
their respective `(x,u)` and `(x,q)` coordinates.  Their images are exactly
`Y-M_a` and `Y-M_0`; the transition is `q=u-a/x^2`, and both pullbacks of
`dx wedge dv/x^2` are the standard plane form.  This also independently gives
the displayed Poisson brackets.  The form is regular at `x=0` because

```text
dv/x = (2w dx+x dw)/(2v-a),
```

where the denominator is a unit on both zero-fibre components.  The
two-chart Mayer--Vietoris calculation and the difference `-a dx/x` of the
`x Omega` primitives support the stated `H^2_dR(Y)=C` warning; exactness of
`Omega` is not being confused with vanishing cohomology.

For a bracket-one pair, both chart compositions are polynomial Keller maps
of geometric degree
`[C(x,v):C(F,G)]=delta`, since each chart is birational.  If `delta=1`,
Zariski Main gives an open immersion `A2 -> A2`; a divisorial complement is
impossible by pullback of its defining polynomial, and a finite complement
is impossible because an affine open with the same regular-function ring is
the whole `A2`.  This would force `u` into the proper chart subring `B`,
although `u=v/x^2` has a pole along `M_a`.  Orevkov's primary Theorem 1.1
states directly that a locally invertible polynomial map of `C2` has neither
generic multiplicity two nor three, with no one-boundary-component condition.
Thus `delta>=4` is valid.  The stated decoded bound `>=12` is conditional on
the separately reviewed degree-three decoder and therefore on its fixed
retained-pole parameter `a=-4/27`; it is not asserted for arbitrary `a`.

### Conditional completion lemma

Assuming (BD), `Z-j_0(A2)` meets `Y` in `M_a`.  This is an open subset of one
of the disjoint `A1` components in (BD), and an `A1` open subset isomorphic to
`A1` cannot omit a point (its units would then be nonconstant).  Hence `M_a`
is the entire closed component; the other chart does the same for `M_0`.
All components of `D=Z-Y` are therefore mutually disjoint affine lines and
are disjoint from both retained lines.

The positive and negative height-one supports of `div_Z(x)` cannot meet.  At
each codimension-two point, normality and the local Krull intersection put
either `x` or `1/x` in the local ring, so the two affine charts to `P1` glue
to a morphism `rho`.  A boundary component with nonzero order maps to zero or
infinity.  With order zero, `x` restricts to a unit on `A1` (any zero or pole
would create a forbidden intersecting divisor), hence is constant.  Thus all
boundary components are vertical and the generic fibre remains the original
`A1`.  The finite normalization is etale on `Y`; at a boundary DVR in
characteristic zero the different/ramification coefficient is nonnegative
(`e-1` in the tame situation), so `pi^*(dX wedge dY)` has an effective
canonical divisor supported on `D`.  No smoothness of `Z`, no assertion that
all boundary components ramify, and no theorem about BD has been imported.

### Explicit affine extension

For `f=x^2(x-1)^2` and `g=a(x-1)^2+x^2`, the hypersurface
`fr=z(z-g)` is smooth: away from `x=0,1`, `F_r=f` is nonzero; at those two
values the roots `0,g` are simple because `g=a,1`.  The two standard charts
`z=fu` and `z=g+fq` cover it and glue `dx wedge dz/f` to a nowhere-zero
regular form `Omega_0`.

The map
`(x,v,w) -> (x,(x-1)^2v,(x-1)^2w-v)` lands in this hypersurface.  On
`D(x-1)` its inverse is `v=z/(x-1)^2`, `w=(r+v)/(x-1)^2`; near the retained
branch `x=1,z=0`, use `v=x^2r/(z-g)` and `w=v(v-a)/x^2`, where `x` and `z-g`
are units.  These opens cover the complement of
`C_1={x=1,z=1}`, proving `Z_0-C_1 ~= Y`, not merely a birational statement.

For the modification, let `t=zr/(x-1)`.  The displayed three polynomial
relations define the same ring.  A surjection from their quotient to
`A_0[t]` is an isomorphism after each of the principal localizations

```text
D(x-1):  t=zr/(x-1),
D(z-g):  t=x^2(x-1)r^2/(z-g),
D(z):    r=(x-1)t/z,
```

and these opens cover: at `x=1`, the relation gives `z=0` or `z=1`, while
`z-g` is a unit in the first case and `z` in the second.  The `D(z)` chart is
exactly `z^2(z-g)=x^2(x-1)^3t`.  This localization proof excludes hidden
components and embedded artefacts over `x=1`; it is stronger than checking
only the displayed parametrization.

The only locus not mapping isomorphically to `Z_0` is forced by
`x=1,z=g=1`, where the second relation gives `r=0` and leaves `t` free:
`E ~= A1_t`.  On the `D(z)` chart,
`C_z=z(3z-2g)=1` along `E`, so the chart is smooth there; elsewhere the map
is an isomorphism to the smooth `Z_0`.  Consequently `Z'` is smooth and
`Z'-E ~= Y` as an open immersion.

Implicit differentiation gives

```text
Omega' = (x-1)/(z(3z-2g)) dx wedge dt.
```

Since `C_z` is a unit along `E` and `x-1` is a local equation of `E`, the
zero has exactly order one.  There are no other zeros because the modification
is an isomorphism over `Y` and `Omega_0` is symplectic there.  The primitive
calculation is also exact: `R' = g/f` and `c g/f-ell=R`, so the two chart
one-forms have zero transition defect and differentiate to `Omega_0`.
Pullback gives `Omega'=d(beta^*alpha)` and `Omega'|Y=Omega`.

The `x`-fibres are two reduced lines over zero, a line plus the disjoint `E`
over one, and one affine line elsewhere.  The complement of either retained
plane chart is the other retained line together with `E`.  This realizes the
geometric obstruction-control exactly, while making no finite map to `A2`.

## Independent behavioral oracle

I wrote and ran
`review-luna/independent_oracle.sage` (SHA-256
`2d7a08f1e1f4fb07399359a6e69663216518b823ef87d403910e9f4b589f762f`).  It
uses one rational function field in independent parameters `aa,bb`, with
`bb` moving the added center away from 1.  It checks the original charts,
the full three-relation inclusion, the Jacobian smoothness strata, the
principal-open presentation cover and its elimination identities, both
inverse charts, the exceptional-line derivative and exact divisor order, the
generalized primitive gluing, and concrete mutations
`(aa,bb)=(2,1),(-3,2),(5,-1),(7,3)`.  It also has negative controls for
`aa=0`, `bb=0`, and the wrong sign in `r`.

```text
sage review-luna/independent_oracle.sage
PASS: independent two-parameter charts, presentation cover, inverse, divisor, primitive, and mutations
```

The frozen author checker independently returns its stated PASS.  Neither
checker is evidence for a finite `Z' -> A2` map: no such pair `F,G` is
constructed, and existence or nonexistence of one remains tied to the open
bracket-one problem on `Y`.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the completion/fibration/canonical-divisor
deduction survives exactly under (BD); the explicit smooth affine control and
its exact form are unconditional for `a != 0`.  The cubic decoded bound is
conditional on the fixed `a=-4/27` decoder.

UNNECESSARY DEPENDENCIES: no smoothness or multiplicity conclusion from the
unretrieved GM08 theorem is used.  The historical Dubouloz abstract and the
closest D0 exclusions are scope controls, not proof inputs.

NON-CLAIMS: this is not a finite normalization of a plane map, not a new
Keller counterexample, not a proof of nonexistence of a finite pair on `Z'`,
and not an unrestricted JC2 result.

REOPENING CONDITION: retrieve and verify the primary BD theorem if an
unconditional completion theorem is needed, or supply an actual finite pair
`(F,G)` on `Z'` with `dF wedge dG=Omega'` before using this control against a
finite-map obstruction.
