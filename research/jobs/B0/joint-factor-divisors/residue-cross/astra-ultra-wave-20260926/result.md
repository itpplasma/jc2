# Residue-cross: canonical exactness leaves the marked boundary gap

MODE / RESULT: FALSIFY -> REPAIR; scoped no-go and exact conditional interface.
Consumer: B0_NEW_GLOBAL_INPUT. Worker evidence, unreviewed; no promotion.
Base commit: ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3.

## Frozen frontier

TERMINAL CLAIM: For the same polynomial Keller pair P,Q in C[x,y],
J(P,Q)=kappa!=0, and ALL factors of T=Q^r-beta^r P^s in the literal,
generic-centred RNS frame, find a new cross-factor condition forcing the
reviewed positive missing finite ramification budget to vanish.
ESTABLISHED: the exact common primitive, affine CRT splitting, inherited
cusp conductor, and the archived adjunction and primitive-field results.
FIRST GAP: exact/weighted residue conditions do not yet bound the divisor
allocated to actual missing finite-target points.
FALSIFIER: one common localized Keller source preserving the proposed
conditions, with positive missing finite ramification and every boundary
point accounted for. Such a control does not refute a polynomial-source
claim; its omitted source hypothesis must remain explicit.
CHECK: exact symbolic identities and full marked rational-curve residues;
no bounded search is used to infer a universal theorem.

## 1. The common primitive and its novelty boundary

Polynomial closedness gives a polynomial G, unique up to a constant, with

    dG=P dQ-kappa*x dy.

Indeed the exterior derivative is (J(P,Q)-kappa)dx wedge dy=0; termwise
integration of polynomial coefficients supplies G. Set

    H=(s*P*Q/(r+s)-G)/kappa.
    dH=x dy+(s*Q dP-r*P dQ)/(kappa*(r+s)).             (1)

On EVERY normalized factor, using the actual z_i and beta,
P=z_i^r, Q=beta*z_i^s, so

    x_i dy_i=dH_i,
    H_i=(beta*s*z_i^(r+s)/(r+s)-G_i)/kappa.          (2)

Here H_i denotes the area primitive, not the complementary factor T/T_i.
Consequently every residue of x_i dy_i at every point of the COMPLETE
normalization is zero, and every period avoiding its poles is zero.
No finite/infinity or retained/missing point is omitted.

This primitive is precisely the archived canonical Euler potential:
if dS=rP dQ-sQ dP-(r+s)kappa*x dy, then S=-(r+s)kappa*H
up to a constant. Archive B0/08 constructs S; B0/09 independently accepts
C(P,Q,S)=C(x,y), with all rational reconstruction denominators retained.
Thus primitive existence and the primitive-field adapter are established
old mechanisms. This packet does not rebrand them as new B0 input.

## 2. Why conductor descent and affine coupling add no condition

The term beta*z_i^(r+s)=P*Q is already in the cusp algebra
C[z_i^r,z_i^s]. Therefore H_i descends automatically to D_i=C[x,y]/(T_i),
not merely to its normalization. At each retained cusp its Taylor support
lies in the semigroup <r,s>; all exponents at least M=(r-1)(s-1) are allowed.
This is stronger than a conductor cutoff but follows already from (1).

For the actual affine source the distinct factors are disjoint, hence
D=C[x,y]/(T)=product_i D_i. Thus the image of polynomial restriction in
product_i D_i is all of that product. Merely requiring that the H_i come
from ONE polynomial imposes no further affine cross-factor compatibility.
This does not free the actual H_i from (1), nor preserve any fixed degree
bound: the ambient differential equation and polynomial degree remain
possible sources of further information. Projective gluing is separate.

## 3. Weighted residues retain jets, not a ramification sign

At any point p over z=b finite, choose a formal parameter t so z-b=t^e.
Write H=sum_n a_n*t^n, with finitely many negative exponents. Then for k>=1,

    Res_p ((z-b)^(-k)*x dy)=k*e*a_(k*e).             (3)

Proof: differentiate the Laurent series and select its t^(-1) term.
Unweighted residues vanish identically. Weighted residues depend on
primitive jets a_(ke), not just e; over C they carry no automatic sign.
For a rational target weight h(z), integration by parts gives

    Res_p h(z)*x dy = -Res_p H*h'(z)*dz.            (4)

On EACH complete component these residues sum to zero. Summing all factors
is valid but does not remove the independent jet and infinity terms.
The field trace also gives only Tr(dH)=dTr(H); its finite poles cannot be
discarded because a source polynomial need not be integral over C[P,Q].

A useful precise conditional restriction survives: any proposed source
boundary jets must satisfy (3)-(4), including every infinity point, and
must be restrictions of the canonical (1). To turn this into an exclusion,
one needs an additional original-source bound on those marked jets/poles.
Vanishing unweighted residues or conductor descent alone does not supply it.

## 4. First variant: same source, both factors, full boundary

On U=D(x*z), z=x^2+1, take

    P=z^2, Q=z^3+y/(4*x*z), J=1,
    T=y*(y+8*x*z^4)/(16*x^2*z^2).
    G=3*z^5/5+y*(1-3*x^2)/(4*x),
    H=y*(9*x^2-1)/(10*x).

Both components normalize to P1_x; both have missing x=0,+i,-i,infinity.
Their actual target parameters are t_+=z and t_-=-z. The ramification
indices are e=2 at x=0, e=1 at each x=+i,-i, and e=2 at infinity.
Every other point is retained and unramified. On the plus component H=0;
on the minus component H=8*z^4-36*z^5/5. All residues and periods of xdy
vanish, yet BOTH components have positive missing finite-target e-1=1.
The two components belong to one pair; their identity is not assembled
from unrelated controls. Their removed cusp fibres and non-polynomial
source prevent transfer to the actual generic-centred polynomial source.
Indeed at the deleted common source point (x,y)=(0,0), the two primitive
limits are 0 and 4/5. Thus this control does NOT have a polynomial primitive
lift on its complete two-factor affine carrier. The mismatch identifies
the exact common-source gluing condition lost by this localization.

## 5. Substantive repair: entire affine carrier and primitive field

First recall the separate generic-centred base control, for a!=0,

    P=x^2-a, Q=y/(2*x), U=D(x),
    x^2=z^2+a, y=2*x*z^3.

Both cusps at z=0 are retained, and xdy=dF, where
F=8*z^5/5+2*a*z^3. Missing x=0,z=+/-sqrt(-a) each have e=2;
the two infinities each have e=1. Here the missing points have finite
source coordinates, which a stronger mechanism might reasonably reject.

Repair the source within the one explicit family

    P=x^2-a, Q_m=(x^m*y-1)/(2*x^(m+1)), m=1 or 2,
    h_m=(x^m*y-1)^2-4*x^(2*m+2)*(x^2-a)^3,
    x^2=z^2+a, y=2*x*z^3+x^(-m).                    (5)

The Jacobian is exactly one. h_m is irreducible for a!=0: over C(x)
its quadratic discriminant has the nonsquare factor (x^2-a)^3, and h_m
is primitive in C[x][y]. Since h_m(0,y)=1, its ENTIRE affine plane
carrier lies in U; the two missing x=0 points now have y=infinity.
The normalization map to z has the same degree two and the same complete
marks as the base control: two retained cusps, two missing finite-target
e=2 points, and two source-infinity/target-infinity e=1 points.

For m=1, xdy=dF-dx/x. Its residues are -1 at EACH finite missing point
and +1 at EACH infinity. Thus exactness is genuinely stronger than J=1
on a localization; one cannot invoke polynomial Poincare there.

For m=2, the repaired form IS exact:

    xdy=dH, H=F(z)+2/x.
    H=(2/5)*(4*P+5*a)*Q_2+2/x on the whole U.       (6)

Hence x=2/(H-(2/5)*(4P+5a)*Q_2), y=2*x*Q_2+x^(-2), so
C(P,Q_2,H)=C(x,y). Exactness, full retained cusp conductor, an entire
affine carrier, and the primitive-field adapter coexist with R_fin=2.
This is a SINGLE exact rational Keller source; it is not a polynomial
Keller pair and is never combined with the two-factor control above.

Even polynomial descent of H on this entire affine carrier holds.
Put B=2*y-x^2*y^2+4*x^4*(x^2-a)^3; then x^2*B=1 modulo h_2.
The polynomial

    Htilde=(4*x^2+a)*(x^2*y-1)*x*B^2/5+2*x*B

restricts to H. This does not make Htilde satisfy (1) off h_2 or make
Q_2 polynomial on A2. It isolates precisely the missing ambient source
condition, rather than losing it through normalization or localization.

For a=1 use u=x+z, x=(u+1/u)/2, z=(u-1/u)/2. This is the COMPLETE
P1 normalization, making every residue in the following table exact.
Retained cusps are u=+1,-1; finite missing points are u=+i,-i; infinities
are u=0,infinity. All other points are retained and unramified.

| point | mark/target | e | Res xdy | Res xdy/(z-i) | Res z*xdy |
|---|---|---:|---:|---:|---:|
| u=i | missing, z=i | 2 | 0 | 4 | 0 |
| u=-i | missing, z=-i | 2 | 0 | 0 | 0 |
| u=0 | infinity, z=infinity | 1 | 0 | -2 | -2 |
| u=infinity | infinity, z=infinity | 1 | 0 | -2 | 2 |
| every retained point | including both cusps | 1 | 0 | 0 | 0 |

Each column sums to zero. The 2/x term is trace-zero under x->-x, so
Tr(H)=2F(z); at each finite ramification point every rational target
weight has zero residue against d(2/x), by even/odd Laurent parity.
Its weighted infinity residues need not vanish and are retained above.
The poles of H at missing points also show why area-form orders cannot
be substituted for the archived adjunction defect e-1.

## 6. Scope, conditional suffix, and next distinct test

B0-I032 proposes common primitive existence, already supplied by archived
B0/08; the idea bank remains unreviewed and is not used as a premise. Affine branch consistency and conductor descent yield no new
compatibility beyond (1), CRT, and cusp semigroup membership. Two tested
variants, including the repaired (5)-(6), defeat promotion from those
restricted exactness/period/primitive-field data to zero finite ramification.
This is a scoped no-go for THAT implication, not for all residue methods.

The full original polynomial pair, its literal RNS support, and canonical
ambient polynomial identity have not been realized by any control here.
Neither this packet nor source-cross proves that the actual missing jets
are freely assignable. No B0 or JC2 closure is claimed.

If a new source theorem bounds the marked finite boundary terms so that
R_fin<=0, the existing contradiction with R_fin>=(s-1)*(mu-1)>0 remains
valid. Weighted formulas (3)-(4) are exact interfaces for such a theorem,
not that theorem. The next distinct test is the support-sensitive one:
bound the principal parts of the canonical H at ALL actual marked source
infinity branches from its joint P,Q Newton support, retaining infinity
corrections. Repeating primitive construction, CRT, unweighted periods,
or unmarked residue sums is not a new mechanism.

certificate.py supplies independent derivative, normalization, local-index,
and residue oracles, plus polynomial positive and mutated negative controls.
provenance.json freezes the exact base, patch digest, and input/output hashes.
Fresh independent Luna review is required before any controller promotion.
