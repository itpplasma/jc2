# Full collision exactness survives: the polynomial-source boundary is essential

**AUTHOR-LEVEL — pending fresh independent Astra xhigh review.**
Consumer: `W16_SCOPE_ASSEMBLY`. Mode: DISCOVER/FALSIFY. 26 September 2026.
No source exclusion, authoritative promotion, commit, or push is claimed.

## Result and scope

The suggested curve `c=u^2+u^(-2), delta=u` survives all its infinity
points and its involution. More strongly, it is the **entire equal-x
collision curve of one explicit exact symplectic etale map** on
`X0=A1_x x Gm_y`. Its full off-diagonal relation has two etale source
projections, and the exact source primitive exists on all of X0.
The equal-x collision pencil is finite free of rank four with constant
separation norm. None of its fibres is empty.

This is an exact falsifier to an obstruction using just those properties.
It is **not** a polynomial Keller source on A2: Q and the source primitive
have poles on the omitted line y=0. This adapter failure is exhibited,
not hidden. Polynomial approximations satisfy the prescribed collision
curve and J=1 to every finite order along it; they still fail globally.

A different conditional consumer survives: use the **projective pencil
of source lines through one point**. Properness of its collision incidence
forces emptiness, since that incidence is affine and cannot contain a
complete curve. Properness of this object is not established here.

## 1. What the same polynomial source actually supplies

Keep `S=C[x,y]`, `R=C[P,Q]`, `J(P,Q)=kappa != 0`, `X=Spec S`,
`T=Spec R`. The normalizer, when used, is the integral closure A of R in
Frac(S); no chart field is substituted. Put

```
Z=(X x_T X) \ diagonal,
xi=x1-x2, delta=y1-y2, a=(x1+x2)/2, b=(y1+y2)/2.
```

The diagonal is open (etaleness) and closed (separatedness); hence Z is
affine, smooth of pure dimension two if nonempty, with etale projections
to X. The simultaneous vanishing of xi and delta is excluded.

The polynomial closed form `P dQ-kappa*x dy` has a polynomial primitive
H, by coefficientwise integration on A2. Set `G=H2-H1`. On Z,

```
dG/kappa = x1 dy1-x2 dy2 = a ddelta+xi db,
S_Z = a*delta-G/kappa,
dS_Z = delta da-xi db.                                  (1)
```

Swapping the two source points negates G, xi, delta, and S_Z. These are
identities of regular differential forms on the entire incidence, not
residue identities on a selected branch. On `W=Z intersect V(xi)`,
with `c=x1=x2`, they specialize to

```
dG = kappa*c ddelta,
dA = delta dc,       A=c*delta-G/kappa.                 (2)
```

Here delta is a unit on W. Identity (2) includes all components and pulls
back to their normalizations; it makes no smoothness assumption on W.
It does not imply that dc is nonvanishing or that a collision fibre is empty.

## 2. One full-incidence control, with no source pieces spliced together

On the single source `X0=Spec C[x,y,y^(-1)]`, define

```
B(y)=4*y^2+1/(4*y^2),     f=16*y^4-4*x*y^2+1,
P0=y^2,                  Q0=(B(y)-x)/(2*y)=f/(8*y^3),
H0=-x*y/2+2*y^3/3+3/(8*y).
```

Direct differentiation gives `J(P0,Q0)=1` and
`P0 dQ0-x dy=dH0` on all of X0. The map is finite etale of degree two
onto the open target `P0 != 0`. Its full nonidentity relation is the graph
of the free involution

```
iota(x,y)=(2*B(y)-x,-y).                                (3)
```

Indeed, equal P0 gives `y2=y1` or `y2=-y1`. In the first case equal Q0
forces the diagonal; in the second it forces (3). The two cases are
disjoint because y is invertible. Thus there are no suppressed incidence
components or nonreduced extras. Both projections of Z0 are isomorphisms
to X0. The entire exact identity is

```
H0(iota(x,y))-H0(x,y)=8*y^3/3-1/(2*y),
x1 dy1-x2 dy2=(8*y^2+1/(2*y^2))dy.
```

The second expression is the differential of the first.
This is a full source/collision construction, not merely a curve with
an assigned differential. Its finite normalizer is `Spec C[y,Q0]`, with
map `(y,Q0) -> (y^2,Q0)`; X0 is its open subset y!=0.

### The whole equal-x curve and every endpoint

Equal x in (3) means `x=B(y)`. With `u=2y=delta`, this is

```
W0=Gm_u,  c=u^2+u^(-2),  tau(u)=-u,
G=u^3/3-u^(-1),  A=2*u^3/3+2*u^(-1),  dA=u dc.
C[W0]=C[c,u]/(u^4-c*u^2+1),  u^(-1)=c*u-u^3.
```

This algebra is free of rank four over C[c], and `Norm(u)=1`.
Every fibre has length four. The fibres at c=2 and c=-2 each have two
double points; all others have four simple points. Tau is free at every
affine point, including those in the ramified fibres, and A is anti-invariant.

The smooth completion is P1_u with precisely two missing points:

| Point | ord(c) | ord(delta) | ord(A) | pole order of delta dc |
| --- | ---: | ---: | ---: | ---: |
| u=0 | -2 | +1 | -1 | 2 |
| u=infinity | -2 | -1 | -3 | 4 |

Both points are fixed by the extended involution and both lie over
c=infinity. Neither is to be discarded. The differential
`delta dc=(2*u^2-2*u^(-2))du` has zero residues and the displayed global
primitive; its four finite zeros are `u^4=1`. Thus boundary completeness,
involution, exactness, and constant norm all coexist with positive rank.
In the source completion P1_x x P1_y the boundary is x=infinity, y=0,
and y=infinity; the normalized closure of W0 meets it only at the two
points listed above. Resolving the graph of (3) does not delete either branch.

This is a family, not an accidental cancellation. For integers r,s>=1,
`c=u^(2r)+u^(-2s), delta=u` has finite rank 2r+2s, norm 1, and primitive

```
A=2r/(2r+1)*u^(2r+1)+2s/(2s-1)*u^(-(2s-1)).
```

For any even Laurent polynomial B with poles at zero and infinity, the
same construction `P0=y^2, Q0=(B(y)-x)/(2y)` gives J=1, involution (3),
and a regular Laurent primitive: integrate `(y*B'(y)-B(y))/2` and subtract
xy/2. No exponent -1 occurs in that integrand, by parity.

## 3. Exact source-adapter failure and an all-orders falsifier

X0 is not A2: y is a nonconstant unit. Q0 has a pole of order three on
y=0 and H0 a pole of order one. Keeping P0=y^2, a polynomial Q cannot
satisfy J=1, because `J(y^2,Q)=-2y*Q_x` vanishes on y=0. The omitted
divisor, not a lost infinity point on W0, is the missing source hypothesis.

Even requiring a polynomial ambient extension of the curve primitive
does not fix this: on f=0,

```
1/y=4xy-16y^3,
H0|_(f=0)=(xy-16*y^3/3)|_(f=0).
```

As a separate control, the polynomial pair `(y^2, y*f)` is immersive on
every x-line and has exactly W0 as its ordered collision pencil. Its
Jacobian is `8y^4`, not a nonzero constant. These facts are not combined
with the rational control to claim a synthetic polynomial Keller source.

There is a stronger all-orders limitation. Write `r0=4xy-16y^3`, so
`y*r0=1-f`. For each integer N>=1 define the polynomial

```
Q_N = f*r0^3/8 * sum_(j=0)^(N-1) binomial(j+2,2)*f^j.    (4)
```

In the f-adic completion, y is invertible and
`(1-f)^(-3)=sum_(j>=0) binomial(j+2,2) f^j`. Consequently

```
Q_N-Q0 in (f^(N+1)),
J(y^2,Q_N)-1 in (f^N),
Q_N|_(f=0)=0,           J(y^2,Q_N)|_(y=0)=0.             (5)
```

Differentiation lowers f-adic order by at most one, proving the middle
assertion. These statements hold for every N; a finite computation is
not their proof. Thus every finite normal-thickening test along this
collision curve can pass while the global polynomial Jacobian fails.
Additional collision components of Q_N are not being suppressed or
claimed absent. Only the retained prescribed curve and its jets are asserted.

## 4. A different object with a genuine rank-zero consumer

For an actual polynomial Keller source and a fixed source point z, let

```
E_z={ (p,q) in Z : det(p-z,q-z)=0 },
theta_z:E_z -> P1,      (p,q) |-> [x1-x2:y1-y2].         (6)
```

**Conditional lemma.** If theta_z is proper, E_z is empty. Consequently
every source line through z has empty ordered collision fibre.

Proof: E_z is a closed affine subscheme of the smooth surface Z. Each
nonempty irreducible component has dimension at least one, since one
equation cuts it out. Every fibre of theta_z is finite: a polynomial
Keller map restricted to an actual affine source line is an immersion,
finite onto its image and its normalization, hence has only finitely
many distinct collisions (the frozen source-line proof supplies this).
Thus E_z has dimension at most one and theta_z is quasi-finite. If proper,
E_z is proper over C because P1 is proper. A scheme both affine and proper
over C is finite, contradicting positive-dimensional components. Hence
E_z is empty. This argument also handles components containing a pair
with p=z or q=z, and it does not require E_z to be reduced.

The projective parameter is essential: the reviewed parallel pencil has
affine parameter A1 and permits rank four. No source line singled out by
resonance is asserted injective here. The new task is a boundary test on
(6), including the direction omitted by either affine slope chart.

## 5. Three executable refill capsules

All have consumer `W16_SCOPE_ASSEMBLY`; all conclusions remain author-level
until independent review. Each is a proposed capsule, not a queue edit.

**A. RADIAL_DIRECTION_BOUNDARY.** Input: the unchanged polynomial arrays
P,Q and a generic center z; the full ideal of Z and equation (6).
Consequence: empty boundary of E_z over P1 proves properness and then
empty source-line collision fibres by Section 4. Next test: compactify
both source points in P2 and keep the P1 direction; saturate by affine
charts and the diagonal before intersecting the two source-infinity
divisors. Compute both direction charts, including their overlap.
Hostile control: Section 2 at z=(0,0). E_z has four A1 components with
`B(y)=0`; their missing endpoints lie in the horizontal direction.
Any calculation declaring that incidence proper has dropped that direction.
Return an exact excluded-boundary lemma or a surviving endpoint with its
valuation and direction, not another parallel-pencil norm.

**B. COLLISION_CURVE_POLYNOMIAL_COMPLETION.** Input: f and the prescribed
source restriction `P mod f=y^2, Q mod f=0`. Seek polynomials
`P=y^2+f*U, Q=f*V` with the global identity J(P,Q)=1.
Consequence: a universal obstruction would exclude this particular
full-incidence control from polynomial admission; it would not exclude
all Keller collision curves. Next test: derive the exact normal equation
`V mod f=1/(8y^3)` and the global equations on y=0 with U allowed to vary;
start from its polynomial representative `V0=2*x^2*y-8*x*y^3-2*y`,
then test polynomial U,V of total degree <=6 by exact coefficient ideals.
Treat bounded inconsistency only as bounded evidence; seek a degree-free
pole obstruction or return the first deformation that defeats it.
Hostile control: (4)-(5), which defeats every fixed-order f-adic exclusion
with U=0. No successful jet calculation is a polynomial termination proof.

**C. FULL_SOURCE_PROJECTION_PROPERNESS.** Input: the actual full Z and
all actual missing primes in the finite normalizer Y. Construct the finite
completion `X x_T Y`; its diagonal X is an open-and-closed component,
and the complement completes Z with boundary `X x_T (Y\X)`.
Consequence to prove independently: properness of `pr1:Z -> X` forces
Z empty. Next test: reconstruct the finite-etale splitting over simply
connected A2; its nonidentity sections must form a finite group acting
freely on X, impossible since chi_c(A2)=1. Audit the group closure and
the entire boundary base change, not merely selected missing primes.
Hostile control: Section 2 has proper pr1 (an isomorphism) and nonempty
Z0; its source has chi_c(X0)=0. The source topology is indispensable.
Return the conditional proof plus the first actual missing-prime component
preventing its application; do not relabel whole-map properness as established.

## Evidence and first remaining gap

`verify.py` checks exact rational identities, the complete two-branch
collision description, the rank-four determinant, the polynomial control,
and instances of the all-orders formula. A deliberate Laurent mutation
preserves J=1 but introduces a nonzero source residue, testing that the
primitive check is substantive. `evidence.json` records the results.

The first gap is **global admission to the one polynomial A2 source**,
or a proof of properness for the projective-pencil object (6). Neither
exactness, involution, constant norm, nor all finite collision-curve jets
supplies that admission. Retire only that proposed inference. The frozen
properness result and the reviewed empty-line consumer remain intact.
