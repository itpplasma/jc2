# Exact generic R4 mate control

24 September 2026. AUTHOR-PROOF; independent review required.
Base: `0a1a239997ab16068ce03f3622cc853ceff9be40`.

## Claim and scope

Over k=C(u), the simultaneous generic conditions of the reviewed R4
five-horizontal adapter, including the cusp critical values, admit the
following degree-eleven rational mate. Thus those conditions alone cannot
exclude the six-passport original-plane carrier. This is not an original
plane Keller map, a family extending across any of the six passports, or
a control satisfying the required polynomial normalization of D'.

Set

```
R=t^4-u,
S=9t^4-10t^3+2ut-u,
D=t(t-1),
N=-(3t^11+ut^8-10ut^7-6u^2t^4+15u^2t^3-3u^3)/(8u),
v=N/D.
```

Then v has degree eleven and poles of orders (1,1,9) at 0,1,infinity.
Its only finite critical closed points are the distinct irreducible
quartics R and S, of ramification indices three and two respectively.
On R its value satisfies v^2=u^3 and induces the quadratic cusp field
C(u,sqrt(u)), with residue degree two. The S-point has residue degree
one over its image and projection degree four. All claims concern the
same field C(u,t), with three k-rational poles.

## Verification

Direct differentiation gives

```
dv/dt = -3 R^2 S / (8u t^2(t-1)^2).
```

R is irreducible over C(u) by Eisenstein at u in C[u][t]. S is
irreducible in C[t,u]: it is linear in u, with coprime coefficients
2t-1 and t^3(9t-10). Gauss's lemma gives irreducibility over C(u).
Characteristic zero gives separability. They are distinct, since their
monic coefficients differ. Neither has 0 or 1 as a root over k.
N(0)=3u^2/8 and N(1)=3(u-1)^3/(8u) are nonzero in k, and deg N=11.
This proves the pole assertions and the critical orders.

Modulo R, one has v=u t^2, so v^2=u^3. The quartic field C(u)[t]/R
contains C(u,t^2)=C(u,sqrt(u)) with degree two. The stronger congruence
R^3 | (N^2-u^3D^2) also holds. One derivation is Hermite interpolation:
put Q=t^2(1-R/(2u)+3R^2/(8u^2)); then Q^2=u modulo R^3 and N is
the remainder of uQD modulo R^3. This constructs the constant cusp
value to second derivative order without a numerical search.

The S-curve is rational with parameter t and coordinates

```
U=t^3(10-9t)/(2t-1),
V=-t^5(3t^4+146t^3-1472t^2+2450t-1125)
  /(2(2t-1)^2(9t-10)).
```

These generate C(t). Indeed U vanishes only at t=0 and t=10/9;
V is finite at 0 and has a simple pole at 10/9. In the finite map
P1_t to the normalization of the image, the place with U=0 and V
infinite therefore has exactly one preimage and ramification index one
(the V pole is simple). Its fibre degree is one, proving birationality.
Consequently the S prime has degree four over C(u), and degree one over
its target image. This retains the same mate rather than separately
choosing two branch maps.

## The exact global failure

The normalization of the affine image D' of (U,V) is P1 minus the poles
of U or V. They are exactly t=1/2, 10/9, infinity. Thus it is a
three-punctured projective line, not A1. In particular U has two poles,
which already conflicts with a polynomial projection on the required
A1 normalization. This control fails a known global R4 hypothesis
before any special-fibre extension is attempted.

The remaining useful target is therefore the same rational mate with
the residual critical curve polynomially parametrized on A1, followed
by original-plane extension across the six incidence passports. No
claim that this strengthened target is impossible is made. A computation
at a fixed complex u would lose precisely this global restriction.

## Provenance and novelty

Inputs: the reviewed R4 five-horizontal adapter at
`research/autonomous-20260923/astra-triad-all-noncoordinate/r4-five-horizontal/`
and the reviewed six-passport packet at
`research/coord-20260924/r4-joint-triad-incidence/`. The older degree-eleven
branch-cycle control establishes only complex line covers. The new control
is an explicit rational family over C(u) with two irreducible quartic
critical points, the exact cusp values and rational marked poles.
The registry and route ledger contain no matching rational formula.
The result does not assert novelty beyond this project-specific interface.
It makes no universal JC2 argument and has no three-dimensional transfer.
