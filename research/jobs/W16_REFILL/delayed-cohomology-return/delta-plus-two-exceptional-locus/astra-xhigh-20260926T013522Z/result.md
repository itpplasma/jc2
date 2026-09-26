# Complete exceptional locus and a forced polynomial elliptic pencil

**AUTHOR-LEVEL — genuine narrowing; independent Astra xhigh review pending.**
Consumer W16_INTEGRALITY; frozen base `8d79d4c75b1371c08145689836c485408e20c8ab`.

The delta-plus-two differential has exactly one independent residue condition,
for every d>=4 and every polynomial A1,A2, not just the previously rejected
slice. Its complete exceptional locus is the explicit hyperplane-over-A1
in (3). Nonzero J and source membership separately force the stronger
restriction (6). These necessary conditions still have solutions for every
allowed A1. The new global object is the SAME-source polynomial
H=Q^2-P^3-P of t-degree d+1, satisfying the elliptic identities (7).
Neither the exceptional locus nor this pencil is asserted to exist for a
full Keller pair.

## Scope, inputs and first gap

Keep C, q_chart=1,n=3,beta=s, u=1/s, c=s^3*t+s and
I=C[s,t] intersect C[u,c]. Assume one finite P,Q in I, with
J(P,Q)=P_s Q_t-P_t Q_s=kappa in C*, and exactly

    R=s^(d+1)(s-1)^(d-1), d>=4, p=2d, q=3d,
    P=t^p A(s,z), Q=t^q B(s,z), z=1/t,
    A0=R^2, B0=R^3, B^2-A^3=z^(4d)G, G0=R^2,
    w=2d, D=4d, delta=d-1.

Every power coefficient, Jacobian coefficient and membership row remains
required, including both finite endpoints. No carrier change is made.
The reviewed `strict-source-obstructions/next-kummer-forcing` supplies the
moving-coordinate equation and L1; `strict-delayed/common-root-network`
supplies the recurrence and resonance restriction. Their reviews were read.
The older first-forcing continuation only treats a different d=2 tuple.
No earlier full exceptional-locus continuation was present in this capsule.

The concurrent AUTHOR-LEVEL `next-class-mod-exacts/astra-xhigh-20260926T013522Z`
packet was also read: it reduces all returns to an A-only exactness tower and
exhibits a rational exact-J mate with an uncancellable retained pole. That
supports pursuing polynomial termination, rather than claiming that more
cohomology rows alone will exclude this entire profile. Its theorem is not
used to prove (1)-(7) below.

First gap: compatibility of the full polynomial elliptic system (7), with
all original finite arrays and membership, after the necessary cuts below.

## 1. The entire delta-plus-two exceptional locus

Set S=s(s-1), T=R^(1/d), and v^d=(s-1)/s. Then

    s=1/(1-v^d), T=s^2*v^(d-1), v=S/T, ds/T=d*dv.

The displayed converse in the reviewed next-forcing note has a reciprocal
typo: it says v=T/S. The correct v=S/T preserves its field identification,
primitive, residues, and every subsequent formula used here.
Thus K=C(s,T)=C(v). At s=0 and s=1 there is one totally ramified point each;
at s=infinity there are d distinct unramified points, v^d=1.

The reviewed necessary differential is

    omega=L1 ds,
    L1=T*((2d-1)*A1^2/(8d^2 R^4)-A2/(2d R^2)).             (1)

For polynomial A1,A2 its only possible poles lie over 0,1,infinity.
The deck action scales omega by the nontrivial character of T. Since the
points over 0,1 are fixed, residue invariance forces their residues to be
zero, regardless of pole orders. At the d infinity points residues differ
by nonzero character factors. Hence ONE infinity residue vanishes iff all
do. On the rational curve K this is equivalent to exactness: partial
fractions integrate rationally precisely when their simple-pole terms vanish.
There is no omitted period or endpoint.

Let [s^-1]_infinity denote Laurent coefficient on the branch
T=s^2(1-s^-1)^(1-1/d), and define the finite linear functionals

    Phi_d(F)=[s^-1]_infinity F*R^(1/d-2),
    Psi_d(F)=[s^-1]_infinity F*R^(1/d-4).                    (2)

For F=sum f_n s^n these are fully explicit:

    Phi_d(F)=sum_(n>=4d-3) f_n (-1)^l binom(-2d+3-1/d,l),
                                      l=n-4d+3;
    Psi_d(F)=sum_(n>=8d-3) f_n (-1)^l binom(-4d+5-1/d,l),
                                      l=n-8d+3.

Only finitely many coefficients of each polynomial occur. The COMPLETE
exceptional locus, with no degree restriction needed for this statement, is

    omega exact in K  <=>  Phi_d(A2)=(2d-1)/(4d)*Psi_d(A1^2). (3)

For every A1 this is a nonempty affine hyperplane in A2, since
Phi_d(R*s^(2d-3))=1. It is never a profile exclusion by itself.
The reviewed slice A1=0,A2=R^2 has
Phi_d(R^2)=-(d^2-1)/(6d^3), so (3) correctly rejects it.

## 2. Polynomiality forces a different intermediate object

Put xi=z*A^(-1/p), E=G/A, and E=sum e_j xi^j. The Kummer degree is d,
so every homogeneous coefficient below delta=d-1 vanishes. The reviewed
moving equation gives

    e_(d-1)=-kappa*v, e_d=gamma in C,
    e_(d+1)'=(kappa/d)*L1.

Character descent removes the integration constant in e_(d-1); the
constant gamma at the resonant index d is retained. Multiplying E by A
and expanding in the ORIGINAL z coordinate gives

    G-A=K0*z^(d-1)+K1*z^d+O(z^(d+1)),
    K0=-kappa*R*S,
    K1=-kappa*(d+1)/(2d)*S*A1/R+gamma*R.                    (4)

These equations can also be checked in the original differential identity
A_s(pG-zG_z)-(pA-zA_z)G_s=2*kappa*z^(d-1)*B.
Define the unchanged-source polynomial

    H=Q^2-P^3-P=t^(2d)(G-A) in I.

Since K0!=0, it has EXACT t-degree d+1 and first two coefficients K0,K1.
Polynomiality of K1 and kappa!=0 imply R divides S*A1. Write

    A1=(R/S)*U=s^d(s-1)^(d-2)*U,  U in C[s].              (5)

Now use the full source membership hypothesis on H, which follows from
P,Q in the subring I. Its row indexed j=d is

    H_d^H(u)=-(d+1)u^(3d+2)K0(1/u)+u^(3d)K1(1/u) in C[u].

The first summand is polynomial, because deg K0=2d+2. Thus deg K1<=3d.
As deg R=2d<3d and kappa!=0, (4) gives the uniform necessary cut

    A1=(R/S)*U,              deg U<=3d.                    (6)

This is stronger than first Kummer exactness or the residue locus. It uses
finite polynomiality and membership of one source polynomial, not a
choice of unrelated local primitives. No higher A coefficient can repair
failure of (6).

## 3. Compatibility and hostile controls

The cuts do not empty the locus. For EVERY U in C[s] with deg U<=3d, take
A1=(R/S)U and set

    lambda=(2d-1)/(4d)*Psi_d(A1^2),
    A2=lambda*R*s^(2d-3)+V,       Phi_d(V)=0.

For V=0 this always meets (3),(6). It also meets the first two power rows,
with polynomial coefficients

    B1=(3/2)R*A1,
    B2=(3/2)R*A2+(3/8)A1^2/R.

Indeed R/S^2 is polynomial for d>=4. The source degrees obey

    deg A1<=5d-2, deg A2<=4d-3,
    deg B1<=7d-2, deg B2<=8d-4.

The leading triples (A0,A1,A2) and (B0,B1,B2) admit respective completions
in I: their top three membership rows have no negative u powers. To see
sufficiency of these projected membership rows, lift the highest prescribed
coefficient by monomials in t,st,s^2*t,c, subtract, and repeat twice.
Every monomial s^r*t^m with 0<=r<=3m can be the highest t-term of such a
lift; the next row ensures the remainder has the next permissible degree.
This asserts only these explicit projections, NOT a common continuation
satisfying all power rows or the later K0,K1 equations. In particular no
existence claim with kappa!=0 is inferred.

There is also an all-d FULL power-and-membership hostile control, not a jet.
Choose eta^2=-4/3, rho in C, and put

    Z=R*t^d+rho*(s^2*t)^(d-3)*c,
    P0=Z^2+eta, Q0=Z^3+(3*eta/2)*Z.

These belong to I and satisfy exactly

    Q0^2-P0^3=Z^2-eta^3, G0=R^2, w=2d, J(P0,Q0)=0.

Its coefficients are A1=0 and A2=2*rho*R*s^(2d-3). Thus Phi_d(A2)=2*rho:
for rho!=0 it violates (3), while rho=0 passes (3). Both retain every power
and membership coefficient. The control shows that those hypotheses alone
neither imply nor exclude the exceptional locus; nonzero J is essential.
The concurrent rational-mate control passes the entire cohomology tower
with nonzero J but has a retained pole, so it fails the polynomial H premise.

## 4. Uniform next discriminator: the polynomial pencil and its endpoints

The low-degree H packages the still-unresolved complete equations as

    Q^2=P^3+P+H,      J(P,Q)=kappa,
    J(P,H)=2*kappa*Q, J(Q,H)=kappa*(3P^2+1),                (7)
    P,Q,H in I, deg_t(P,Q,H)=(2d,3d,d+1),
    in_t(H)=-kappa*s^(d+2)*(s-1)^d*t^(d+1).

The last two differential equations are consequences, not extra constraints.
If starting with P,H, their exact combination is

    J(P,H)^2=4*kappa^2*(P^3+P+H),
    J(P,J(P,H))=2*kappa^2,

together with Q=J(P,H)/(2*kappa) in I and all original degrees and endpoints.
Both equations must be kept; the first alone does not encode constant J.
This is a global polynomial termination problem on one source plane.

The critical scheme of H is exactly (Q,3P^2+1), since the Jacobian matrix
of (P,Q) is invertible over C[s,t]. Consequently all its finite critical
values satisfy 27H^2+4=0, and every critical point is nondegenerate:
its Hessian determinant there is -12*P*kappa^2 !=0. This consequence does
not say either value occurs, nor that these scalar restrictions alone
exclude H. It exposes an elliptic pencil with tightly prescribed leading
polynomial and source membership, rather than another finite row prefix.

**First unresolved gap:** exclude or realize (7), uniformly in d and all
remaining coefficients, retaining the original finite endpoints and I.
In particular we do not show that the primitive at e_(d+1), after passing
(3), makes every coefficient of G polynomial or compatible with Q termination.
**Surviving conditional suffix:** failure of (3) or (6) excludes that same
coefficient choice with kappa!=0; all reviewed exactness and source-to-chart
consumers remain valid. No q>1 transport, chart admission, literal-ring
integrality, W16 closure, or JC2 conclusion is claimed.
**Why the next action changes:** the exceptional locus is now complete and
nonempty after the new source cut. Recomputing further root residues is not
an exclusion. Test finite polynomial termination of (7), especially the
retained poles of its formal/rational mates, using its degree-d+1 member.
**Cross-profile transfer:** when w=p and G0=A0, the first nonresonant delayed
term similarly creates H=Q^h-lambda*P^k-P with degree p-delta. This transfer
requires checking the absence of earlier resonances and rederiving its
leading term; neither the degree bound (6) nor genus-one interpretation is
asserted for a different profile.

## Evidence and provenance

`verify.py` checks d=4,5,7 in exact rational arithmetic: (4) in the ORIGINAL
differential rows; the residue at v=1 from a direct Laurent expansion of
an actual rational differential; the exceptional correction; chart membership
of the complete control; its full power identity; and deliberately mutated
forcing and residue controls. It passed under a 120-second bound. These
samples are algebra oracles, not the proof of the universal statements.
Run `timeout 120 python3 verify.py`. The all-d proofs are above.
`freeze.json` records the exact base, input/output hashes and an output-only
patch digest. No shared state, scripts, tests or other work were modified.
