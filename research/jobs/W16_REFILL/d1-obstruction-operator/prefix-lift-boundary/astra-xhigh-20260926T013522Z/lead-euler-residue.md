# A bounded Euler operator and its global fixed-point residue obstruction

AUTHOR-LEVEL candidate, 26 September 2026. Consumer W16_INTEGRALITY only.
Frozen starting base: 8d79d4c75b1371c08145689836c485408e20c8ab.
The common operator was independently derived by leads 1 and 7; this packet
owns its uniform fixed-point obstruction. No profile exclusion is claimed.

## Scope

Over C assume one unchanged pair P,Q in
I=C[s,t] intersect C[u,v], u=1/s, v=s^3 t+s, with J(P,Q)=kappa!=0.
Assume p=dh,q=dk, h,k>=2 coprime, top forms alpha*r^h*t^p,
beta*r^k*t^q and strict defect deg_t(Q^h-lambda P^k)=d(hk-h-k)+2.
Put H=h+k. No q_chart>1 or actual source-admission assertion is made.

## Exact finite-parameter operator

Define

    E = (hP Q_t-kQ P_t)/kappa * d/ds
        +(kQ P_s-hP Q_s)/kappa * d/dt.

Then E(P)=hP, E(Q)=kQ, and div(E)=H. The reviewed strict Wronskian
factorization gives deg_t(E(s))=1 with nonzero top coefficient. Therefore

    E = (a(s)t+b(s))*d/ds
        +(-a'(s)t^2/2+(H-b'(s))*t+c(s))*d/dt.             (1)

The leading eigenfunction equation yields a'/a=2r'/(d r), so a is a
nonzero scalar multiple of r^(2/d); no root is divided out globally.

Because J_(u,v)(P,Q)=-kappa*u, the cofactor formula shows that uE(u)
and uE(v) belong to C[u,v]. Expanding uE(u) after the exact substitution
s=1/u,t=u^3 v-u^2 gives

    uE(u)=-u^6*a(1/u)*v+u^5*a(1/u)-u^3*b(1/u).

Thus deg a<=6, deg b<=4 and b_4=a_6. Write absent coefficients as zero.
The constant coefficient in v of uE(v) is

    (2a-s*a'/2-2s^2*b+s^3*b'+s^5*c)/s^3-H.

Polynomiality in u gives, with the previous bounds,

    c(s)=-a_6*s+a_5/2-b_3.                              (2)

The coefficients of v^2 and v then have no additional negative u powers:
they are (3a-sa'/2)/s^5 and
(sa'-5a+3s^2b-s^3b')/s^4+H/s respectively.
Conversely, the displayed coefficient bounds and (2) imply both uE(u)
and uE(v) are polynomial. This is only a pole-bound converse, not source
existence or existence of the eigenfunctions.

The whole source therefore uses one operator specified by seven a_i,
four b_i (i<=3), and H. This bound is independent of d,h,k.

## Necessary local spectrum

At every affine zero z of E, its eigenfunction equations force P(z)=Q(z)=0.
Differentiating those equations and using invertible d(P,Q)(z) gives

    d(P,Q)(z) dE(z) = diag(h,k) d(P,Q)(z).

Thus every zero is isolated and simple with trace H and determinant hk.
We do not assume such a zero exists, identify their number with a field
degree, or infer completeness or a C-star action.

Set

    N=a^2*c+a*b*b'-H*a*b-a'*b^2/2.                       (3)

The degree bounds and (2) cancel the coefficients of s^13,s^12,s^11,
so deg N<=10. If N=0 identically, every point (s,-b/a) with a(s)!=0
is a zero of E, a contradiction. Thus N!=0.

For a(s0)!=0, the zeros of E correspond exactly to zeros of N, with
t=-b/a. Differentiating the second component of (1) along that graph gives

    det(dE)(s0,-b/a) = -N'(s0)/a(s0)=hk.                 (4)

Therefore all roots of N off a are simple, and the generator of
(N):a^infinity is squarefree and divides N'+hk*a.

## Exceptional fibres are retained exactly

Let s0 be a root of a of multiplicity m.

If b(s0)!=0, there are no zeros of E on that fibre. For m=1, N(s0)!=0;
for m>=2, ord(N)=m-1, since -a'b^2/2 is its unique lowest term.
In both cases a/N is regular there.

Suppose b(s0)=0. If m=1, the restriction E(t) on the fibre is quadratic
with nonzero leading coefficient -a'(s0)/2. A repeated root would have
zero determinant. With two distinct roots t1,t2, put
lambda_i=a'(s0)*t_i+b'(s0). The two diagonal entries of dE are
lambda_i and H-lambda_i, so each lambda_i belongs to {h,k}. But the
quadratic's sum of roots gives lambda_1+lambda_2=2H, impossible since
h,k are positive. Thus no common root of a,b can be a simple root of a.

If m>=2, the fibre restriction is (H-b'(s0))*t+c(s0). If its linear
coefficient were zero, either the whole fibre would be zeros (forbidden),
or there would be no zero. The latter exceptional case must be addressed:
then b'(s0)=H and c(s0)!=0. This case is retained below and has no affine
zero; it must not be silently discarded.

When b'(s0)!=H, there is one fibre zero. Its triangular linearization has
eigenvalues b'(s0),H-b'(s0), so beta=b'(s0) belongs to {h,k}. Consequently
b has order one and

    Res_(s0)(a/N ds)=1/[beta*((1-m/2)*beta-H)]<0.        (5)

For the zero-free exceptional case beta=H,c(s0)!=0, b again has order
one. The same leading-term calculation in (3) gives

    Res_(s0)(a/N ds)=-2/(m*H^2)<0.                     (6)

The case b'(s0)=H,c(s0)=0 yields a curve of zeros and is excluded.
Thus every common-root fibre has a simple pole of a/N with a strictly
negative rational residue, including zero-free exceptional fibres.

## Global residue obstruction

Away from roots of a, (4) gives residue -1/(hk) at every zero of N.
At roots of a not shared with b the form a/N ds is regular. At common
roots the complete case split above gives (5) or (6), always negative.
There are no other finite poles.

If deg N>=deg a+2, the residue at infinity is zero. There is at least one
finite pole: if there were no common a,b root, all roots of N supported
on a would have multiplicity m-1, giving deg N<=deg a minus the number
of roots, contrary to deg N>=deg a+2; if there is a common root, (5)/(6)
provide a pole. The residue theorem on P1 would then say that a nonempty
sum of strictly negative rational numbers is zero, impossible. Hence

    N!=0,                   deg N<=deg a+1<=7.          (7)

This conclusion uses only the operator form and its necessary local
spectrum, with the zero-free exceptional fibres explicitly included.
For every source profile, coefficients of N above deg(a)+1 must vanish.
This is a uniform necessary condition, not the existence of eigenpolynomials
or exclusion of any full profile. The operator can still have such a spectrum
without carrying the required same-source P,Q.

## Full-array spectral recurrence and first gap

For any eigenpolynomial F=sum_(j=0)^m f_j(s)t^j, E(F)=nu*F is exactly

    a*f_(j-1)'-(j-1)*a'/2*f_(j-1)
    +b*f_j'+(j*(H-b')-nu)*f_j+(j+1)*c*f_(j+1)=0

for 0<=j<=m+1, with zero padding. All literal membership rows for P,Q
remain required. This recurrence includes termination at both ends but does
not prove a uniform spectral bound. Also E(J(P,Q))=0 for eigenvalues h,k;
this does not show that every invariant is constant.

FIRST GAP: classify the bounded operators satisfying (7), the exact local
spectrum and saturation conditions, and determine whether one can carry two
algebraically independent polynomial eigenfunctions in literal I of the
required nondividing t-degrees with J=kappa. No completeness, local finiteness,
polynomial invariant classification or finite degree cutoff is assumed.
