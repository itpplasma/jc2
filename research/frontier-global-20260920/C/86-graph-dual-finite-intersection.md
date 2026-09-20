# Finite intersections of equal-degree polynomial graph duals

21 September 2026. AUTHOR PROOF; independent review pending.
Consumer: the intersection hypothesis in the direct product-union Euler
argument. This supplies no product-group or peripheral-surjectivity theorem.

## Statement

Let f,g be distinct monic complex polynomials of the same degree n>=3.
Write d=deg(g-f), so 0<=d<=n-1. Their affine graph duals are

    D_f: t -> (-f'(t), t f'(t)-f(t)),
    D_g: t -> (-g'(t), t g'(t)-g(t)).

Then the total finite intersection multiplicity is exactly

    I_fin(D_f,D_g)=n(n-2)+d.                         (1)

In particular, with r=n-1 it is at least r^2-1. If all mutual contacts
are transverse at smooth points, this is the number of mutual nodes.
No ordinary-singularity hypothesis on the individual curves is needed for
(1). For vertical translates g=f+delta, delta!=0, the lower bound is exact.

## The discriminant differential at one double root

For a monic polynomial F_0(w)=(w-1)^2 Q(w), assume Q is squarefree and
Q(1)!=0. With the convention disc(F)=product_(i<j)(alpha_i-alpha_j)^2,
the differential of the discriminant in a polynomial direction H is

    d disc_(F_0)(H)=-4 H(1) Q(1)^3 disc(Q).           (2)

Indeed the squared difference of the two roots near 1 of F_0+epsilon H is
-4 epsilon H(1)/Q(1)+higher order. Their cross differences with the roots
of Q contribute Q(1)^4, and the remaining differences contribute disc(Q).
The identity holds for all H by polynomiality of the differential; the
root expansion may first be taken for H(1)!=0 and then extended.

For

    P_n(w)=w^n-nw+n-1=(w-1)^2 Q_n(w),

Q_n(1)=n(n-1)/2 and Q_n is squarefree. A repeated root a!=1 of P_n
would satisfy a^(n-1)=1 and (n-1)(1-a)=0, impossible. Thus the coefficient
of H(1) in (2) is nonzero at P_n.

## The leading finite-contact term

Put u=1/t and work over C((u)). The monic rescaled polynomial is

    P(u,w)=u^n [g(w/u)-f'(1/u) w/u
                         +(1/u)f'(1/u)-f(1/u)].

Separate it as B(u,w)+E(u,w), where B uses g=f. If
f(z)=z^n+sum_(j=0)^(n-1)c_j z^j, then

    B=P_n+sum_(j=0)^(n-1)c_j u^(n-j)(w^j-jw+j-1).

Every summand is divisible by (w-1)^2 (the j=0,1 terms vanish).
Consequently B=(w-1)^2 Q(u,w), Q(0,w)=Q_n, and disc(B)=0 identically.
Writing g-f=h_d z^d+lower terms, h_d!=0, gives

    E=h_d u^(n-d) w^d+O(u^(n-d+1)).

Taylor expansion of the polynomial discriminant at B, using (2), yields

    disc_w(P)=K h_d u^(n-d)+O(u^(n-d+1)),
    K=-4 Q_n(1)^3 disc(Q_n)!=0.                       (3)

The quadratic remainder in E has valuation at least 2(n-d)>n-d.
The coefficients of the differential at B have nonnegative u-valuations,
so there are no negative-valuation terms hidden in this expansion.

Let Delta_g(a,b)=disc_z(g(z)+az+b). Rescaling roots z=t w gives

    Delta_g(-f'(t),t f'(t)-f(t))
       =t^(n(n-1)) disc_w(P(1/t,w)).

By (3), this nonzero polynomial in t has degree

    n(n-1)-(n-d)=n(n-2)+d.                            (4)

## From the polynomial degree to intersection multiplicity

The multiple-root incidence for g is parametrized by
(a,b)=(-g'(v),v g'(v)-g(v)), so its image D_g is irreducible.
This parametrization is generically injective: on its smooth image the
tangent slope db/da is -v, recovering v as a rational function of a,b.
It is finite, since its first coordinate is a nonconstant polynomial in v.
Thus A1 is the normalization of D_g. The same argument applies to D_f.

A generic parameter has g''(v)!=0 and no second double root; the latter
follows from generic injectivity of the finite normalization map. Varying
b at such a polynomial splits its sole double root transversely. Formula
(2) therefore shows Delta_g vanishes to order one at a generic point of
D_g. Its zero set is exactly D_g, so Delta_g is a nonzero scalar times
the reduced irreducible equation of D_g, not a power of that equation.

For two plane curves with no common component, their local intersection
multiplicity is the sum of the vanishing orders of the second curve's
reduced equation on the normalization branches of the first. Equation (4)
shows that this pullback is nonzero, hence the curves have no common
component. Summing its orders at all finite t gives its polynomial degree,
which proves (1). Singular contacts and several normalization preimages
are counted with their multiplicities, not treated as ordinary nodes.

## Scope boundary

This proves only the exact finite-contact ledger. To use the number as a
mutual-node count one must separately prove transverse smooth contacts and
absence of triple intersections. In particular it does not prove Fable's
product conjecture P or the required mixed peripheral inclusions H*.
