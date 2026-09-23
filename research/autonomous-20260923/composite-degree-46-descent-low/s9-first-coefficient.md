# First approximate-root coefficient at (d,n)=(8,36)

23 September 2026. AUTHOR-PROOF; no exclusion of the residual cell.
Base: 5808ce0a0fff3be9221cfc5b51e5dbba77f22382.

## Exact statement and consumer

Retain S=C[f,u], P,Q in S, J_(f,u)(P,Q)=k in C*, deg_u P=8,
deg_u Q=36, and lc_u P=alpha^2 with alpha a nonconstant polynomial.
Constant scaling normalizes lc_u Q=alpha^9. The reviewed first chart
residual additionally has total degrees (32,144), but those bounds are
not needed for the following necessary condition.

**Proposition.** Write P=alpha^2 u^8+p7 u^7+p6 u^6+... . Then

    alpha divides p7 in C[f].                            (1)

Thus the quartic approximate root T=[sqrt(P)]_+ in C(f)[u] has polynomial
leading and next coefficients:

    T=alpha u^4+t3 u^3+t2 u^2+t1 u+t0,
    t3=p7/(2alpha) in C[f],
    t2=(4alpha^2 p6-p7^2)/(8alpha^3).                    (2)

This is a joint-Jacobian necessity, not a P-only square-face assertion.
The remaining first coefficient question is whether

    alpha divides 4p6-(p7/alpha)^2,                     (3)

which is exactly t2 in C[f]. No proof of (3) is supplied. Even proving
all T coefficients polynomial would not identify T with an element of
C[P,Q], or authorize replacing an output by T. The consumer sought is
an actual target-ring integrality or invertibility implication, still open.

## Proof of (1): ramified coefficient field, then the original section

Adjoin a with a^4=alpha to C(f), and depress by

    v=a u+b, b=p7/(8a^7),
    P=v^8+p2 v^6+...+p8.

This is only a FIELD variable; no ramified cover is called a new plane
source. In the field J_(f,v)(P,Q)=k/a. The reviewed C_cop Faber derivation
uses only that equation and a monic depressed polynomial at this stage.
The constants of the finite algebraic coefficient field remain C. Hence

    Q=sum_(m=0)^36 kappa_m Phi_m(v;p2,...,p8),
    kappa_m in C, kappa_36=1.                           (4)

Indeed at P=tau^8 the fixed-tau derivative of Q is -(k/a)/P_v,
which has tau-degree -7; all nonnegative expansion coefficients are
constant, and subtracting their Faber polynomials leaves a polynomial in
v with strictly negative infinity degree, hence zero. This is valid in
the algebraic field even when alpha is not a fourth power in C(f).

At a root f=r of alpha put x=f-r, e=ord_x alpha and eta=e/4>0.
Pass locally to a finite Puiseux extension, with valuation normalized by
ord(x)=1, so a=a0 x^eta(1+...). Let

    mu=max_(i=2..8)(-ord_x(p_i)/i).

If mu<=0, (4) makes J_(x,v)(P,Q) regular, contradicting its pole k/a.
Thus mu>0. With W=x^mu v the leading forms are

    P_+=x^(-8mu)g(W), Q_+=x^(-36mu)psi(W),

where g is monic depressed of degree eight, g!=W^8, and psi is monic
of degree 36. Every smaller Faber index has strictly smaller pole weight.
If the leading bracket were nonzero, comparison with k/a would give

    36g'psi-8g psi'=K, K nonzero.

At each root of g this makes both g' and psi nonzero. On the ORIGINAL
polynomial section u=0, v=b. Polynomiality of P(f,0) bounds the pole of
b by mu and forces its scaled leading value b0 to satisfy g(b0)=0.
Polynomiality of Q(f,0) forces psi(b0)=0, contradiction. This is exactly
the C_cop section mechanism, before the coprime noncancellation step.

The leading bracket therefore vanishes. Thus psi^8=c g^36. Factor
multiplicities give that g is a square; monicity gives

    g=h^2, psi=h^9, h monic depressed quartic.

Let ell be the multiplicity of b0 as a root of h. It lies in {1,2,3}:
ell=4 would make h=(W-b0)^4, and depressedness would force b0=0 and
g=W^8, already excluded.

The coefficient of u^(2ell) in P has leading order

    2ell*eta-(8-2ell)*mu,                              (5)

with NONZERO leading scalar: substitute W=x^mu b+x^mu a u into the
top form, differentiate 2ell times at b0, and use that b0 has exactly
that multiplicity in g. Lower pole-weight terms contribute strictly
higher order to this coefficient, because the pole of b is <=mu.
Since the original P is polynomial, (5)>=0. Consequently

    mu <= ell*eta/(4-ell) <=3eta.

Also ord(b)>=-mu. Since p7=8a^7 b, this yields

    ord_x p7 >=7eta-mu >=4eta=e.

This holds at every root of alpha, so alpha divides p7. Formula (2)
then follows by equating the u^7 and u^6 coefficients of T^2 to P.
No approximate root is substituted for a target coordinate. QED.

## Why the next coefficient is not supplied by local nonsingularity

For EVERY integer e>=2, take the exact original-plane polynomial

    alpha=f^e,
    P_e=(f^e u^4+4u^3)^2+f u^6+u.

It has p7=8f^e, p6=16+f, so t3=4 but

    t2=1/(2f^(e-1)),

a genuine pole. At e=12 it even has the assigned first-output total
degree 32 and alpha=f^12; no assertion about the marked E1 pole or a
mate of degree 144 is made. It is nonsingular along the ENTIRE divisor f=0:
there P_f=u^6 and P_u=96u^5+1, with no common zero. Its depressed polar
face is exactly

    mu=3e/4, g(W)=(W-1)^6(W+3)^2,
    h(W)=(W-1)^3(W+3), b0=1, ell=3.

To check the face, v=f^(e/4)u+f^(-3e/4) gives
f^(-6e)g(f^(3e/4)v)=u^6(f^e u+4)^2; the two extra terms have strictly
smaller pole weight. Thus this infinite family realizes the most singular
allowed root stratum, condition (1), and the original-section regularity,
but not (3). It is NOT a Keller pair: no polynomial Q is supplied. It
refutes only an attempt to deduce the next divisibility from these P-only
local conditions. The exact J=k and all lower Faber equations remain
available and indispensable.

A tame calibration also guards against declaring repeated faces impossible:
H=u^4+f, P=H^2+u, Q=H has Jacobian -1 and inverse
u=P-Q^2, f=Q-(P-Q^2)^4. Its degrees are (8,4), not (8,36), and its
leading coefficient is constant. It permits a repeated square face but
cannot falsify the proposition or realize the assigned nondividing pair.

## Source scope and next decisive checkpoint

The original-section pole contradiction uses the complete joint polynomial
P,Q on C[f,u]; the ramified coefficient extension is auxiliary. The plane
scalar Faber differential is unavailable for the three-dimensional control
in docs/control-normalization.md. No inference here predicts that control
invertible.

The total-degree inputs (32,144) and exact bb2 source chart are retained
but not consumed by the proposition. The first surviving coefficient is
(3), at roots of alpha of multiplicity at least two in the explicit
P-only controls. Deriving (3) from the complete coupled Jacobian, or finding
a direct monic relation over literal C[P,Q], is the next distinct test.
Target-only degree descent is unavailable for the nondividing u-degrees
8 and 36. No route is retired and no row-8c source class is excluded.
