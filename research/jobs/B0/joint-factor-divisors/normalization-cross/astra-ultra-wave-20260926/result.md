# B0 normalization-cross: denominator clearing changes marked adjunction

MODE / RESULT: REPAIR / exact narrowing and scoped no-go.
Consumer B0_NEW_GLOBAL_INPUT. Base ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3.
No promotion, source-global sign, or JC2 closure is claimed.

## Exact normalization and source adapter

For any squarefree h=product h_i in C[x,y], the normalization of S/(h)
is the product of the normalizations of S/(h_i), even when the components
intersect. Its total fraction ring is the product of component fields; its
idempotents are integral (e^2-e=0), so integral closure splits accordingly.
The original quotient itself splits only when its component ideals are
pairwise comaximal. Normalization does not discard the conductor: on branch p
of component i its exponent is the component conductor plus the intersection
orders with every other component. Internal branches remain in that first term.

Suppose a rational Keller pair is regular on U=Spec S_g, J(P,Q)=kappa !=0,
and T=Q^r-beta^r P^s=a*h, where a is a unit on U and h is a reduced
polynomial carrier. On the complete normalizations of h=0 set

    alpha_h=dx/h_y, alpha_T=dx/T_y.

These residues are interpreted using the other partial where necessary.
Restriction to h=0 gives T_y=a*h_y, hence the exact correction is

    alpha_T=a^(-1)*alpha_h,
    Delta_target,p=Delta_carrier,p-v_p(a).                 (1)

If h=product h_i, the actual target complement is a*product_{j!=i}h_j;
one must retain a. The correction is not removed by normalization or by
h=0 having no point on the deleted ambient divisor.

Let d=deg h, ell_p the pullback order of the plane line at infinity, and
c_p the total projective conductor exponent. The usual plane residue
formula, proved in the sibling source-cross packet, gives

    Delta_target,p=(d-3)*ell_p-c_p-v_p(a).                 (2)

Thus on the SAME marked finite-target missing set B_fin the faithful
conductor input would be

    sum c_p >= (d-3)*sum ell_p - sum v_p(a).               (3)

Marked divisor equality under denominator clearing holds precisely when
v_p(a)=0 at every marked point. Equality of aggregate defects needs only
sum_Bfin v_p(a)=0. To transfer a carrier upper bound <=0 one-sidedly,
sum_Bfin v_p(a)>=0 suffices. On every complete component, vanishing of
all valuations says a restricts to a nonzero constant. For an actual
polynomial Keller source one uses h=T, so a=1: that is the valid adapter.
A polynomial carrier alone does not construct this ambient regularity.

## First variant: why a deleted affine point is insufficient

On D(x), P=x^2-1,Q=y/(2x), J=1, and

    T=h0/(4x^2), h0=y^2-4x^2*(x^2-1)^3.

The normalization is x^2=z^2+1, y=2xz^3. The missing points x=0,z=+i,-i
have e=2, ord eta_h0=-1, v(a)=-2, and target Delta=1.
But both map to the affine carrier point (0,0); this does not yet test a
claim specifically about the complete affine plane carrier. The repair
below moves these exact missing branches to genuine source infinity.

## Repaired single-source control with complete polynomial carrier

On U=D(x) use the ONE pair

    P=x^2-1, Q=(x^2*y-1)/(2*x^3), J(P,Q)=1,
    T=h/(4*x^6),
    h=(x^2*y-1)^2-4*x^6*(x^2-1)^3, d=12.                 (4)

Because h(0,y)=1, the entire affine polynomial curve h=0 lies in U;
there are no added carrier points outside U. Over C(x), the quadratic in y
is irreducible because (x^2-1)^3 is not a square. Its normalization is

    E=C[x,x^(-1),z]/(x^2-z^2-1), y=2xz^3+x^(-2).         (5)

It is finite over S/(h), since z^2=P and z^3=Q on the curve; conversely
x^(-1) already belongs to S/(h) because h(0,y)=1. The conic is smooth,
so (5) is exactly the normalization, not an unrelated cover.

The target centre (0,0) is in the finite-etale open P!=-1 of this rational
map. Its two cusp preimages x=+1,-1,z=0,y=1 are retained. The normalized
affine conductor is z^2 E. There are exactly four missing points: x=0,
z=+i,-i, each with e=2, and two conic infinity points, each with e=1.
All four map to [0:1:0] on the degree-12 plane carrier. All other normalized
affine points are retained and unramified. No marks are reassigned.

Direct residue and normalization calculations give

    h_y=4*x^5*z^3, eta_h=dx/(4*x^5*z^3),
    a=1/(4*x^6), alpha_T=x*dx/z^3=dz/z^2.

| Branches, each | Mark / target value | ell | ord eta_h | c | v(a) | target Delta |
|---|---|---:|---:|---:|---:|---:|
| x=0,z=+i,-i | missing / finite nonzero | 2 | -5 | 23 | -6 | 1 |
| two conic infinity points | missing / infinity | 4 | 6 | 30 | 6 | 0 |
| x=+1,-1,z=0 | retained / zero | 0 | -2 | 2 | 0 | -2 |
| all other affine points | retained / finite nonzero | 0 | 0 | 0 | 0 | 0 |

The independent local conductor reconstruction is as follows. Write the
plane infinity chart as u=x/y,v=1/y. At x=0,z=z0=+i or -i,

    v=x^2/(1+2*x^3*z^3), u=x*v.

With t^2=v one gets u=t^3+z0^3*t^6+O(t^7). Each branch is a (2,3)
cusp, conductor 2. The two coefficients z0^3 are distinct. In the two
Puiseux conjugates u_+(t),u_+(-t), evaluation along the other branch has
orders 6 and 3 respectively; their intersection is therefore 9.
At a conic infinity point, t=1/x and z=epsilon*t^(-1)*(1+O(t^2)),
so u=(epsilon/2)*t^3+...,v=(epsilon/2)*t^4+... . Each is a (3,4)
cusp, conductor 6. Their leading equations v^3-2*epsilon*u^4 differ,
so mutual intersection is 12. These have tangent v=0, whereas the x=0
branches have tangent u=0; each mixed intersection is 3*2=6.
Consequently the four total conductor orders independently equal

    c_x0=2+9+6+6=23, c_infinity=6+12+6+6=30.

Including the two retained cusp conductors gives 2*23+2*30+2*2=110,
which equals (12-1)(12-2), the genus-zero degree-12 conductor total.
This is a consistency check, not the proof of the individual entries.

## The failed transfer and surviving conditional suffix

On B_fin the carrier conductor sum is 46 and its naive threshold is
(d-3)*sum ell=9*4=36. Thus the carrier inequality passes with room to spare:
sum Delta_carrier=-10. But sum v(a)=-12, so sum Delta_target=2.
The repaired threshold (3) is 48, which fails by exactly 2. At the two
infinity branches the correction has the opposite total, so full divisor
degree hides the failure completely.

Therefore even a complete polynomial carrier, the full retained generic
cusp fibre, and true source-infinity marks do not license replacement of
the target residue by the carrier residue after clearing denominators.
The precise missing hypothesis is control of the marked divisor of the
ambient factor a, or an actual polynomial-source adapter forcing a=1.

If (3) is established for an admitted source, the reviewed adjunction
identity gives R_fin<=0. For a literal polynomial RNS source with mu>=2,
this contradicts the reviewed positive ramification lower bound. That
conditional suffix remains; (4) is rational, not such a source, and has
not been claimed to satisfy literal RNS support.

Next distinct tactic: retain the ambient denominator divisor on a common
resolution and test full polynomial extension of P,Q before transporting
any conductor inequality. Repeating normalization or total genus counts
cannot discharge this obligation. This capsule is ready for fresh Luna
review of the local conductor and correction formulas; no review is claimed.

certificate.py verifies (4), (5), every table entry by a rational conic
parameter, and the correction; it includes a polynomial positive control
and an intentionally omitted-denominator negative control. The local
Puiseux argument above is independent evidence for the conductor entries.
provenance.json freezes inputs, exact base, deliverable hashes and patch.
