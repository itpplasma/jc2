# Full-power correction image: zero-J control and exact remaining block

**Scoped block with a full-power control; no conclusion under nonzero Jacobian.**
Consumer: W16_INTEGRALITY. Capsule: `W16_REFILL/delayed-cohomology-return/correction-to-period-map`.

## Scope retained

Use the selected unchanged q-chart-1 source and target charts

    I = C[s,t] intersect C[u,c],  u=1/s,  c=s^3*t+s,

and a nonpower M=3d profile from the preceding correction-to-period-map
packet, with R having n=2 or n=3 distinct roots:

    deg R=3d, d>=4,  p=2d, q=3d,
    A0=R^2, B0=R^3, w=2d, D=4d, delta=d-1.

All polynomial arrays and source/chart endpoint membership are imposed in the
construction below. For three roots the complete power-plus-membership image
is onto the one-dimensional quotient; for two roots that quotient is zero.
The conclusion is deliberately divided according to the Jacobian condition:
the constructed family has J=0. The image subject to J=kappa!=0 remains
unresolved.

## Exact finite full-power family

For any S in C[s] with deg S<=3(d-2), the monomial-lift construction in the
parent packet supplies V=L_(d-2)(S) in I with t-degree d-2 and leading
coefficient S. It also supplies C0=L_d(R) in I with t-degree d and leading
coefficient R. Define

    U=C0+V,  a^2=-4/3,
    P=U^2+a,  Q=U^3+(3a/2)U.

Then P,Q belong to the literal intersection I, so their full source and
reciprocal-chart arrays (including s=0 and u=0 endpoints) are retained. Their
leading rows are p=2d, q=3d, A0=R^2, B0=R^3. Direct polynomial multiplication,
not a truncated expansion, gives

    Q^2-P^3 = -(3/4)a^2 U^2-a^3 = U^2-a^3.

Thus the complete power identity has w=2d and leading coefficient G0=R^2.
No finite power row is omitted. The t^(d-1) coefficient of U is zero and its
t^(d-2) coefficient is S, so

    A1=0,  Delta A2=2R S;
    B1=0,  Delta B2=3R^2 S.

This is exactly the correction direction from the earlier packet (h=2,
k=3), now integrated into a full finite pair of arrays. The only t-degrees
used for U are d and d-2; its chart membership follows from membership of
C0,V, without dropping lift tails. The lifts exist because deg R=3d and
deg S<=3(d-2), exactly the respective degree ceilings for those t-degrees.

For the first-return map (1) of the parent packet, the differential variation
is

    -T*Delta A2/(p*R^2) ds = -(1/d) S*(T/R) ds = -(1/d) S eta.

On every two-root M=3d stratum the full quotient has dimension n-2=0, so
there is no obstruction coordinate to test. On every three-root M=3d stratum
it is the one-dimensional zero-infinity quotient, and the admissible S range
(deg S<=3(d-2)=N-2) maps onto that coordinate by the already-proved
correction-space spanning result. This exact full-power family therefore
shows surjectivity in the power-plus-membership variety, including its
positive-genus residue-free period class when present.

## Why this does not answer the required nonzero-J image

Both P and Q above are polynomials in U, hence

    J_(s,t)(P,Q)=0.

The construction is not in the locus required by the task, which fixes
kappa!=0. It cannot be used as an exclusion or as a surjectivity proof for the
nonzero-J full-system correction image. Conversely, adding a nonzero-J
rational mate is insufficient: the reviewed all-order rational control fails
source polynomiality at its retained t=0 pole. No pole or endpoint is removed
by the present construction.

The exact unresolved object is the projection to Delta A2 of the *finite*
solution locus of all power rows, all Jacobian rows with fixed nonzero
kappa, both complete I-membership conditions, frozen lower coefficients,
and the fixed leading profile. Its image in the zero-infinity quotient is not
determined by the power-only family above. A tangent-space rank or this
zero-J family cannot establish that this nonlinear finite locus is nonempty
or that its image is onto. This is the first gap; the two-root return remains
retired because its quotient is zero-dimensional, while the three-root
single functional remains live.

## Classification

- Two-root M=3d: exactness is automatic after the source endpoint restriction;
  this return supplies no exclusion, regardless of the unknown full-system
  image.
- Three-root M=3d: the sole zero-infinity functional is spanned under complete
  power compatibility and literal membership when kappa is allowed to be zero.
  Its image with kappa fixed nonzero is **not computed**; no exclusion follows.
- No q=1-to-q>1, source-to-cover, or chart-admission transfer is made.
