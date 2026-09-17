# The contact itself has positive finite different: universal lattice control

Status: AUTHOR-PROOF / NEGATIVE CONTROL; independent review pending.
This is not a polynomial Keller counterexample. It tests the proposed passage
from contact, finite Laurent support, the terminal source coordinate and exact
flux to the GENERIC-P normalization. Original polynomial descent remains an
indispensable separate hypothesis.

## NC3a. Uniform different and derivative growth for every homogeneous contact

Let m,n,D,E be positive integers, 1<m<n and gcd(m,n)=1. Let h,k in C[z]
have degrees mE,nE and satisfy

    C = D(n h'k-m hk') in C*.

Put c=(m+n)E-1, g0=gcd(D,E), alpha=mD, beta=nD. In C(z,t) put

    P=t^alpha h(z), Q=t^beta k(z), K=C(P), q=Q.

Let N be the integral closure of K[q] in C(z,t), and let delta be the
K-derivation extending d/dq. Then

    [C(z,t):C(P,Q)] = DmnE,
    dim_K Omega_(N/K[q]) = m(Dc-g0) > 0,
    dim_K((sum_(j=0)^r K[q] delta^j N)/N) = r*m(Dc-g0)

for every r>=0. The generic-P curve has mE Q-poles and genus determined by

    2 genus - 2 = m^2 D E-mE-mD-mg0.

In particular none of sublinear growth, zero finite different, a finite
full-rank delta-stable lattice, or Bcorr<1 follows from this homogeneous
contact with its exact finite support and zero flux.

### Proof, including all places

The nonzero Wronskian makes h,k squarefree and coprime. Differentiating
psi=k^m/h^n gives

    psi'/psi = -C/(Dhk).

Thus psi has degree mnE. At z=infinity, psi tends to the nonzero value
Lambda=lc(k)^m/lc(h)^n and psi-Lambda has exact order c. These statements
follow by comparing the first nonzero Laurent term in the displayed
logarithmic derivative, not by choosing a generic contact minor.

Work on the generic fibre P=p. Over an algebraic closure of C(p), its function
field is given by

    t^(mD) h(z)=p.

It is a connected Kummer cover of the z-line of degree mD: a simple zero of
h gives valuation -1 for p/h, so its class has full order mD modulo mD-th
powers. Equivalently the local Kummer extension there has ramification index
mD, which already forces the global degree. Hence the generic fibre is
geometrically integral; no extra constant-field factor is being omitted.

At each of the mE simple h-roots there is one place, with

    ord(z-root)=mD, ord(t)=-1, ord(q)=-nD.

These are all Q-poles. At a finite z with h(z)!=0, t is a unit and the cover
is unramified; differentiation on P=p gives

    dq = -(C/(mD)) * (t^(nD)/h(z)) dz,

which has nonzero unit coefficient there. Thus no finite Q-ramification has
been omitted on this affine part, including the simple k-roots over q=0.

Over z=infinity there are mg0 geometric places. Their orders are

    ord(z)=-D/g0, ord(t)=E/g0.

At each q has nonzero finite residue q0, with q0^m=Lambda p^n. Since

    q^m/p^n-Lambda = psi(z)-Lambda,

the exact order of q-q0 is cD/g0. This follows because m q0^(m-1) is a unit,
not from an assumption about a selected branch. These are precisely all the
finite ramified Q-places. In characteristic zero their different exponents
are cD/g0-1. Their sum is

    mg0*(cD/g0-1) = m(Dc-g0).

The pole orders of q sum to (mE)(nD)=DmnE, giving its degree. Alternatively,
the unimodular variables r=P^a Q^b, zeta=Q^m/P^n (am+bn=1) yield an angular
cover of degree mnE followed by a radial cover of degree D.

Riemann-Hurwitz on the z-cover gives

    2 genus-2 = -2mD + (mE)(mD-1) + (mD-mg0),

which is the asserted formula. It independently checks

    2 genus-2 + DmnE + mE = m(Dc-g0).

The local different formula and Riemann-Hurwitz are used at their standard
smooth-curve characteristic-zero scope (Stacks Project, tag 0C1B). The exact
derivative-growth theorem R12-01/02 at
39e33fe4faa96de370ff17f57253df5a8c3da988 then gives the last identity. It can
also be checked directly after completion: at q-q0=s^e the derivative lattice
adds r(e-1) dimensions, exactly as in that proof. Since c>=4 and g0<=D,
m(Dc-g0)>0. No finite full-rank stable lattice can exist: at a ramified completed
place q-q0=s^e a full lattice contains t0^M*s for some M>=0, where
 t0=q-q0. Repeated q-derivatives have exponents M+1/e-j with nonzero
falling-factorial coefficients for every j. Their s-valuations tend to minus
infinity. A finite lattice has a fixed lower valuation bound, a contradiction.
Here completion of a stable lattice remains stable because differentiation
preserves the coefficient ring C[[t0]]. This argument does not assume that
multiplying a lattice by a denominator preserves its connection. For lattices
containing N, R12-01/02 gives the contradiction immediately. QED.

## NC3b. Every such contact has a rational native-plane realization

Choose any integer ell>=1 and put S=(m+n)D, R=S+1, H=1. Set

    x=t^(R+ell)+z*t^R, y=t^-1.

This is an isomorphism of rational function fields and of the relevant
Laurent polynomial coordinate rings:

    t=y^-1, z=x*y^R-y^-ell.

The contact pair pulls back to elements P_r,Q_r of C[x,y,y^-1]. Direct chain
rule gives

    J_xy(P_r,Q_r)=-C,
    Res_t(P dQ)=0.

The first identity follows from J_zt(x,y)=-t^(R-2)=-t^(S-1). The second
holds because P dQ has only the t-power S-1 in its dt coefficient, with S>0.
All Laurent pair rows are finite, the terminal fractional source coordinate
is the prescribed unit multiple of kappa=-C, and all higher correction rows
are zero. The map is the identity in the formal straightening coordinates;
there is no nontrivial flux or Hamiltonian error to eliminate.

These are deliberately NOT polynomial native sources. At x=0 the top term of
P_r is

    lc(h)*(-1)^(mE) y^(-mD-ell*mE),

a nonzero pole. Thus the COMPLETE polynomial inverse-image mark excludes the
model with an explicit unit. This theorem proves that the missing marked
comparison cannot be supplied by the contact source coordinate, zero flux,
finite Laurent support or Hamiltonian exactness alone. It does not refute a
comparison that really uses all original polynomial-image equations.

## NC3c. A literal all-ring different, including nilpotent base changes

Let A be any nonzero commutative Q-algebra with named units a,p. Define

    B=A[u,t]/(u^2+a t^2-p),
    q=(3pu-u^3)/2.

As an A[q]-algebra B has the equivalent presentation

    B=A[q,u,t]/(u^3-3pu+2q, t^2-(p-u^2)/a).

It is finite free of rank six over A[q], with basis
1,u,u^2,t,ut,u^2t. Successive monic extensions prove freeness over A[q]; no
coefficient fraction field or normalization of a nonreduced base is used.

THEOREM. There is an explicit B-module isomorphism

    Omega_(B/A[q]) = B/(t^3),

and B/(t^3) is free of rank six over A. Consequently this differential module
is nonzero after EVERY nonzero base change preserving the two named units.

PROOF. A presentation has generators du,dt and relation columns

    (2u,2at)^T, ((3/2)a t^2,0)^T.

The second column is dq after the conic relation is used. The determinant is
-3a^2 t^3. The adjugate identities show t^3 annihilates both generators.
Modulo t^3, u has the explicit inverse

    v=(u/p)(1+a t^2/p).

Indeed uv=1-a^2 t^4/p^2=1 modulo t^3. The conic relation therefore gives

    du=-a t v dt.

Conversely dt -> 1, du -> -a t v respects both relation columns modulo t^3.
These maps are inverse. Finally A[u,t]/(u^2+a t^2-p,t^3) is free over A on
1,u,t,ut,t^2,ut^2, by successive monic division. Everything is literal over A,
including A=Q[epsilon]/(epsilon^N). QED.

The Kähler different is the zeroth Fitting ideal (t^3), not a radical or a
contact discriminant. Its presentation/base-change interpretation is the
standard one in Stacks Project tag 0BVV; the explicit isomorphism above proves
more than merely computing that ideal.

For the field instance A=C(p), a=1, B is a smooth affine conic and is the
normalization of C(p)[q]. Its two finite branch places have e=4, its two
infinities e=3, its degree is six, and its derivative-growth slope is six.
In native coordinates it is exactly

    u=x*y^5-y^-3,
    P_r=u^2+a*y^-2,
    Q_r=u^3+(3/2)a*u*y^-2,
    J(P_r,Q_r)=3a^2.

The radial chart x=t^8+z*t^6, y=t^-1 gives the contact m=2,n=3,D=E=1.
The forbidden polynomial-image coefficient of y^-6 in P_r is 1. Thus the
control locates a concrete missing mark instead of treating Laurent descent
as polynomial descent.

## Consequence for the R13 primary/fallback composition

The fractional kappa coordinate is a unit throughout NC3b, while the generic-P
finite different in NC3a is strictly positive. NC3c retains this distinction
on nilpotent coefficient bases at the level of an explicit finite presentation.
Therefore the proposed implication

    contact response/Fitting data + finite Laurent caps + exact zero flux
      -> zero generic-P different or a stable lattice

is INVALID at that scope. The next valid task must use the complete original
polynomial-image and endpoint equations, not reclassify one of these contact
objects as the generic-P order. This checkpoint gives no kappa-saturation
certificate for an ACTUAL complete H9 fibre and no H10 producer.

## Erratum to the preceding checkpoint

In 02-first-escape-transgression.md, the bounded-filtration paragraph's
relation a^2=kappa must read a^2=kappa/3, consistently with its explicitly
defined ring Q[a,kappa]/(kappa-3a^2). This rational-unit factor does not alter
the proof or the nonnilpotence conclusion. The file will be corrected in place
in the packet-completion checkpoint.
