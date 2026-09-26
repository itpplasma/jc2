# The two-ended mechanism also applies to RAMIFIED pure-beta charts

26 September 2026. AUTHOR PROOF; independent review required. Consumer W16_SCOPE_ASSEMBLY.
Companion to two-ended-descent-20260926.md and to the ramified-prime selector.
This is a uniform source-ring transfer, not a q=1 recurrence copied onto a cover.

## 1. Actual family and all-row normal form

Take arbitrary coprime positive integers q,e and the actual pure-beta chart

    x=u^(-q), y=u^(q+e)c-u^e, beta(w)=w^q,
    I_(q,e)=C[x,y] intersect C[u,c],   weight w=(q,-e).

Let epsilon=(-1)^q, z=x^e y^q, B=x(z-epsilon). Here
z=epsilon*(1-u^q c)^q, so ord_u(z-epsilon)=q over C(c).
For every integer nu, let (a_nu,b_nu) be the unique nonnegative solution of
q*a-e*b=nu from which (e,q) cannot be subtracted while keeping both entries
nonnegative. All other solutions are (a_nu+e*j,b_nu+q*j), j>=0. Set

    k_nu=max(0,ceil(nu/q)).

Then the exact normal form is

    F=sum_nu x^a_nu y^b_nu (z-epsilon)^k_nu f_nu(z),
    f_nu in C[z], finitely many nonzero.                 (NF)

Proof. The source weight-nu part is x^a_nu y^b_nu R_nu(z). In the actual
chart its first u-order is -nu+q*ord_(epsilon)R_nu, with leading coefficient
a nonzero constant times c^ord_(epsilon)R_nu. Terms from different nu at a
common lowest u-order have different powers of the transcendental c; they
cannot cancel. Thus polynomiality is exactly ord_(epsilon)R_nu>=k_nu.
Conversely these inequalities leave every term in C[u,c], since the
remaining expansion is a polynomial in u^q c times a nonnegative u power.
This proves BOTH directions on the same complete finite source polynomial.

No claim that I_(q,e) is generated just by y,z,B is needed. Those three
members nevertheless show Frac(I_(q,e))=C(x,y), since x=B/(z-epsilon).
The intersection is normal in this field. Hence common polynomial roots
of powers in I_(q,e) belong to I_(q,e). The Kummer field remains separate.

## 2. Homogeneous obstruction and both signs

A nonzero constant bracket of two w-homogeneous elements would, at the
source origin, require weights q and -e. By (NF) those elements are,
up to order, y*f(z) and B*g(z). Direct source differentiation gives

    {y*f, B*g}=[epsilon-(e+1)z]f*g
                 -z(z-epsilon)(e*f*g'+q*f'*g).          (H)

For degrees a=deg f,b=deg g, the coefficient of degree a+b+1 is
-(e+1+e*b+q*a)lc(f)lc(g), nonzero in characteristic zero. Thus there is
no such homogeneous pair.

The bracket shifts weight by -(q-e). Therefore for a centered Keller pair
P,Q in I_(q,e), its minimum weights satisfy l(P)+l(Q)<q-e and its maximum
weights satisfy u(P)+u(Q)>q-e. Both extreme pairs commute. Contracting
that commutation with E=q*x*partial_x-e*y*partial_y gives

    nu*F*dG=mu*G*dF.

Exactly as proved in sections 3-5 of two-ended-descent-20260926.md,
nonconstant commuting homogeneous components cannot have opposite signs,
or one zero and one nonzero weight. Nonzero J at the source origin forces
an x-linear and a y-linear contribution across the two outputs. Hence

    l(P),l(Q)<0<u(P),u(Q).                              (S)

Same-sign commuting components have common-power form in C[x,y]; normality
puts their common roots in the ACTUAL intersection I_(q,e).

## 3. The missing outer-face inequality is proved in this ring

For a real weight v=(r,s) with e*r+q*s>0, both output v-degrees are positive.
For s<0, use a w-positive monomial and

    r*i+s*j=((e*r+q*s)/e)*i-(s/e)*(q*i-e*j)>0.

For r<0 use a w-negative monomial; the first quadrant and its axes follow
from (S). A source polynomial with an x-linear term has weight-q component
x R(z), where R(epsilon)=0 and R(0)!=0 by (NF). It contains
x^(1+e*j)y^(q*j) for some j>=1. Therefore its v-degree is strictly greater
than r; the other output has v-degree at least s from the nonzero source
Jacobian cross-product. Consequently

    d_v(P)+d_v(Q)>r+s.                                 (O)

The FULL constant Jacobian makes the two v-leading parts commute.
On each interval of generic weights they are monomials with proportional
exponent vectors. Their positive degree ratio is locally constant and
continuous across the finitely many tie rays. Taking endpoint limits at
v=(q,-e) and its negative gives

    l(Q)/l(P)=u(Q)/u(P)=theta>0.                         (R)

This proves the needed source-ring outer-face adapter rather than assuming
that the e=1 argument survives at ramified charts.

## 4. Uniform legal descent and exact residual

If theta=k is an integer, the same-sign top relation gives Q_+=a P_+^k.
The target shear Q'=Q-a P^k preserves I_(q,e), C[P,Q] and kappa. It lowers
u(Q) and cannot lower l(Q). Equality of the lower endpoint would contradict
(R) for the new pair, so it strictly raises l(Q) too. The reciprocal-integer
case is identical with the outputs interchanged.

Thus the positive integer width sum strictly decreases. At termination

    theta=k/h, gcd(h,k)=1, h,k>=2,
    P_+=a_+ H_+^h, Q_+=b_+ H_+^k,
    P_-=a_- H_-^h, Q_-=b_- H_-^k,   H_+,H_- in I_(q,e).

This applies uniformly to coprime q,e, including e>=2 and q=1. The actual
ramification index of the selected missing prime must still be recorded
as in ramified-prime-selector-20260926.md; do not use q as that index.
There is no assertion that every ramified actual chart has beta=w^q or
that gcd(q,e)=1 holds for every mixed-beta chart.

For the next nondividing calculation write u(P)=h*a,u(Q)=k*a,
l(P)=-h*b,l(Q)=-k*b and T=Q^h-(b_+^h/a_+^k)P^k. Then

    {P,T}=h*kappa*Q^(h-1),
    a*(hk-h-k)+(q-e)<=u(T)<h*k*a,
    l(T)<=-b*(hk-h-k)+(q-e).

These bounds retain the possibly NEGATIVE shift q-e; replacing it by q-1
would be an invalid e=1 transfer. They do not exclude the terminal pair.

## 5. Matching the actual conductor result

For this same family the maximal-pole projective parametrization is
v=u^q, w=-u^(q+e)+c(u)u^(2q+e). Coprimality gives directly

    c_self=(q-1)(q+e-1),
    I_chart=q*(q+e+1),
    D>=(q+e+1)*N,

with D the total degree of the SAME generic target pencil and
N=f*deg(Gamma) as in chart-conductor-contact-20260926.md. No source degree
is held fixed through the target shears by assumption: the generic pencil
and D must be recomputed for the terminal pair (the literal target ring,
source and finite normalization are unchanged).

## 6. What has and has not been unblocked

The common-root membership, all-row membership interface, opposite-end
control, well-founded divisible descent, and explicit generic-branch
conductor are now supplied at this unbounded ramified pure-beta scope.
The NONDIVIDING complete same-pair coefficient system is still open, as
is a selector or valid extension to all mixed-beta ramified records.
Those are the two remaining proof objectives; another check of a divisible
edge or a pure-beta low-degree case does not address them. No global
proof-graph node is promoted by this author packet.
