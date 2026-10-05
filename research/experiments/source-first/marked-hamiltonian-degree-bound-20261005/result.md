# A marked Hamiltonian degree bound and a finite boundary host

2026-10-05. Author argument; independent audit is recorded separately.
Read base: `7c76643bcb148429e947f08e734544de4d11a15a`.
JC2 remains OPEN. No shared claim, queue or strategy is promoted here.

## 1. The implication being tested

Keep `S=C[x,y]`, `R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, and the full
normalization `A` of R in L. For an actual Keller pair, the two target
derivations preserve S. The proposed source comparison is between the pole
growth of an original coordinate at an actual missing prime and the ordinary
degrees of its Hamiltonian derivatives. Can that comparison exclude the prime?

The nearest failures are the boundary-lattice calculation in
`research/jobs/W16/normalization-exact-j-defect/derivation-boundary-lattice/`
and the pole-growth calculation in
`research/jobs/B0/source-global-sol-20261002/euler-family/all-source-audit-20261003/`.
They already establish that polynomial derivatives can have increasing poles.
Neither commutation nor polynomial regularity on S extends the derivations to A.
The new calculation connects that growth to ordinary source degree. It yields
a bound, not the proposed exclusion; in fact its first derivative suffices.

The host in `research/connector-20260923/y-normalizer-constraints/y_fibration_scope.md`
already supplies the whole polynomial source and exact regular volume. Section 3
below supplies an explicit finite map on THAT host. The map is not Keller.
No novelty beyond this repository search is claimed.

## 2. A direct source-degree inequality

Work at the generic point of a divisor E on a normal surface with function
field L. In a completed smooth chart write

    dx wedge dy = u^k sigma du wedge dz,     sigma a unit,
    M=max(0,-v_E(x),-v_E(y))>0.                         (1)

Let G be an actual polynomial in S, regular at E, with nonconstant residue.
Then `v_E(G)=0` and `G_z` is a unit: the residue extension is separable over C.
Put `d=deg G` and `H_G=G_y partial_x-G_x partial_y`. Contraction with (1) gives

    H_G=u^(-k) sigma^(-1)(G_z partial_u-G_u partial_z).  (2)

Choose f among x,y with `v_E(f)=-M`. Its leading term is `b(z)u^(-M)`.
The normal term of (2) has nonzero leading coefficient
`-M b G_z/sigma`; the tangential term has strictly greater order. Hence

    v_E(H_G f)=-M-k-1.                                 (3)

On the whole polynomial source, `deg H_G f<=d-1`. Every polynomial h satisfies
`v_E(h)>=-M deg h`, directly from its monomials. Combining these facts proves

    k+1 <= M(d-2).                                     (4)

This argument retains actual source coordinates and actual polynomial G. It
does not require a mate, commutation, a degree cutoff or an all-order limit.
If k>=0, the same leading-term argument gives, for all n>=0,

    v_E(H_G^n f)=-M-n(k+1).

Degree growth `deg H_G^n f<=1+n(d-2)` repeats (4) without strengthening it.
For d=1, polynomial differentiation already kills the coordinate's second
iterate; the asserted pole growth with k>=0 rules that case out. For d=2,
(4) rules it out immediately.

For an ACTUAL missing prime of a Keller normalization, at least one original
coordinate has a pole, and the boundary-lattice calculation gives `k=e_E-1`.
Consequently each of P,Q whose residue on E is nonconstant obeys

    e_E <= M_E(deg G-2).                               (5)

At least one output has nonconstant residue because E maps dominantly to a
target curve. When both residues vary, (5) holds for each, possibly with
different degrees on its right side. Commutation is not used. Any constant
target linear combination can be treated at its actual source degree.
Formula (5) allows e_E>1 and does NOT supply the desired exclusion.

## 3. The old host now has a full finite normalization map

Fix any integer a>=2 and put, on the original source,

    r=1+x^a y,       p=x^a r=x^a+x^(2a)y,       q=y.    (6)

The old host has two whole charts with transition

    x=1/u,       y=u^(2a)c-u^a,       r=u^a c, p=c.     (7)

It is exactly the surface in `A^2_(p,q) x P^1_[X:V]` defined by

    q X^(2a)+X^a V^a-p V^(2a)=0.                       (8)

In the V!=0 chart, (8) eliminates p and gives C[x,q]; in the X!=0 chart it
eliminates q and gives C[u,p]. Thus the surface is smooth and is the WHOLE
two-chart host, not a local carrier. Projection to (p,q) is proper, and no
fibre is the whole P^1, since the coefficient of X^a V^a is one. It is
quasi-finite and hence finite. The primitive polynomial in (8) on V=1 is
linear in p, so it is irreducible over C(p,q). The field degree is 2a.
Smoothness, finiteness and equality of fraction fields show that this is the
FULL normalization of C[p,q] in the original L=C(x,y).

An explicit finite free algebra verifies the same conclusion without a
selected chart. Inside S let B be the C[p,q]-span of

    1, r, z_i=q x^i, r_i=r x^i       (1<=i<a).          (9)

Set z_0=q and r_0=r. Its products remain in the displayed span:

    r^2=r+pq;
    z_i z_j = q z_(i+j)                if i+j<a,
              q(r-1)                 if i+j=a,
              q r_(i+j-a)-z_(i+j-a)  if i+j>a;
    z_i r_j = q r_(i+j)               if i+j<a,
              p z_(i+j-a)             if i+j>=a;
    r_i r_j = r_(i+j)+p z_(i+j)       if i+j<a,
              p r_(i+j-a)             if i+j>=a.

The latter two formulas also cover index zero. Independence follows in the
field basis `1,x,...,x^(2a-1)`: its change-of-basis determinant is, up to sign,
`q^(2a-1)`, which is nonzero in C(p,q). Thus B is free of rank 2a.
The open sets D(r) and D(r-1) cover Spec B. On D(r), `x=r_1/r`; on D(r-1),
`u=z_(a-1)/(r-1)`. They give respectively

    B_r=C[x,q,(1+x^a q)^(-1)],
    B_(r-1)=C[u,p,(u^a p-1)^(-1)].

These are exactly the corresponding opens in (8). This identifies Spec B
with the entire smooth normalization, rather than assuming B is normal.

## 4. Sharpness, actual indices, and retained ramification

The source open X=A^2_(x,y) is the entire V!=0 chart. Its complement is the
single line M={u=0}, with c arbitrary, mapping to {q=0} by p=c. No other
boundary component is omitted. At M,

    v(x)=-1, v(y)=a, M=1;
    dx wedge dy=-u^(2a-2) du wedge dc;
    beta=-y dx=(u^(2a-2)c-u^(a-2))du, d beta=dx wedge dy.

The polynomial G=p is regular with residue c and degree 2a+1. Moreover

    H_p(x)=x^(2a),
    H_p^n(x)=product_(j=0)^(n-1)(1+j(2a-1))*x^(1+n(2a-1)).

Thus (4) is an EQUALITY for every a, and both degree and pole growth are
sharp at every order. The whole source and exact primitive do not improve it.

Crucially the actual finite map in (6) has

    J_(x,y)(p,q)=a x^(a-1)(2r-1),
    J_(u,c)(p,q)=a u^(a-1)(1-2u^a c).                 (10)

It has retained critical divisors L0={x=0}, with index a, and C={2r-1=0},
with index 2. Their images are {p=0} and {4pq+1=0}, respectively; the latter
residue degree is a. The missing M has index a and residue degree one.
Over a generic point of {q=0} there are a distinct retained source points
and one missing point of index a. Total degree is a+a=2a, consistently.

Here k+1=2a-1 is NOT the normal ramification index. The exact relation is

    e_M=k+1+v_M(J_(x,y)(p,q)),
    v_M(J_(x,y)(p,q))=1-a,       e_M=a.

The canonical balance on this SAME normalizer is

    Ram(pi)=(a-1)L0+(a-1)M+C,
    div(x)=L0-M, div(2r-1)=C,
    [Ram(pi)]=(2a-2)[M]=[K_Y].

Retained ramification supplies part of that balance. This family does not
refute (5), the missing-prime exclusion under full Keller hypotheses, or JC2.
It shows exactly why the finite map's pointwise source Jacobian cannot be
replaced by the host's separate exact volume or by polynomiality alone.

## 5. Result and stop condition

The source-degree comparison yields (5), with the stronger general scope (4).
Repeated derivatives supply no further numerical constraint. The explicit
finite free normalization (6)-(10) adds the previously absent finite pair on
the archived host, while visibly retaining nonconstant source Jacobian.

The first unresolved implication is still a new restriction excluding an
actual missing prime when BOTH outputs are polynomial and the SAME Jacobian
is constant. Neither (5) nor the compatible host supplies it. This allocation
stops; no successor lane or degree search follows automatically.

The exact checker tests field-basis closure independently by polynomial
reduction, both charts, source Jacobians, complete divisor markings, sharp
iterates and genuine polynomial inverse controls. Its finite ranges support
the implementation; the arguments above prove the all-a and all-order claims.
