# Monic norms on the common face and the missing global lift

22 September 2026. AUTHOR-PROOF, not independently reviewed.
Base: `35132f6371fd3755c5d5c29d4870cde78d1e7097`.
Owner: the common-face-invariant worker; no authoritative state is changed.

This packet tests the proposed implication from norms along every factor of
the mixed common face to integrality over the literal target ring. It gives
an actual-source monic norm modulo the entire face, including multiplicities,
and an exact same-source countercontrol to lifting that statement to the
whole chart. It does not refute a mechanism using the remaining exact
coupled Jacobian equations. No new source class is excluded.

The frozen premises are the reviewed W16 degree packet
`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`
(SHA-256 `a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d`)
and its `review-luna-20260922/review.md`
(SHA-256 `57e92fecc1c7bd5befe424cd92933c05cfa4109594daa2b5d2da1bb89dd151a7`).
Its Section 5.4 is the closest control used below. The joint period/jet
control and its repaired review were read; no claim here weakens their exact
Jacobian scope gate.

## 1. The precise norm statement

Use the same original source and the reviewed normalized W16 expressions:

    S=C[x,y], R=C[P,Q], deg(P)=deg_y(P)=d, lc_y(P)=1,
    x=u^(-q), y=z-T(u), T in C[u,u^(-1)], q>=1,
    Abar=P(u^(-q),z-T), Bbar=Q(u^(-q),z-T),
    A(c,u)=Abar(u^n c,u), B(c,u)=Bbar(u^n c,u) in C[c,u],
    J_(z,u)(Abar,Bbar)=q*kappa*u^(-q-1), kappa!=0.

Let `H` be the reviewed monic weighted-homogeneous common root of degree
`g`, with `wt(u)=1, wt(z)=-eta`, `eta>0`, and let
`H_ch=H(u^n c,u) in C[c,u]`. Put `T(u)=t_tau*u^tau+...`, where `tau`
is its largest exponent and `t_tau!=0`.

**Lemma 1.** The exact Jacobian forces `tau>0`.

If `T` had no positive powers, the actual-source substitution at `z=0`
would put both `Abar(0,u)` and `Bbar(0,u)` in `C[u^(-1)]`. Chart
polynomiality also puts them in `C[u]`, so both would be constant.
Their `u` derivatives would vanish, forcing `J(Abar,Bbar)|_(z=0)=0`.
This contradicts the exact Laurent unit. This proof uses literal original-
source polynomiality, not merely the coefficient pole bounds.

**Lemma 2.** Define the full norm, with all factor multiplicities,

    D(u,X)=Res_z(H(z,u), Abar(z,u)-X) in C[u,u^(-1),X].

For an integer `L>=0` clearing its negative `u` powers,

    F(U,X)=(-t_tau)^(-dg) U^L D(U,X)

is a polynomial in `C[U,X]`, monic in `U` of degree `L+tau*d*g`.
It satisfies

    F(u,Abar) in (H) in C[u,u^(-1),z].                  (1)

If `h=ord_u(H_ch)>=0`, then

    F_ch(U,X)=U^h F(U,X)

is monic in `U` and satisfies

    F_ch(u,A) in (H_ch) in C[c,u].                      (2)

Consequently, for every integer `r>=1`,

    F_ch(u,A)^r in (H_ch^r),                            (3)

so the image of `u` is integral over the image of the literal `C[A,B]`
in every quotient `C[c,u]/(H_ch^r)`. These are quotient identities;
neither (1) nor (2) is an identity equal to zero in the full chart.

For proof, pass temporarily to `u=t^ell` so every root of `H` has the
form `z=rho*t^(-ell*eta)`, including `rho=0`, with multiplicities.
Every such root tends to zero as `t` tends to infinity. The source
substitution then gives `x=t^(-ell*q)` and
`y=-t_tau*t^(ell*tau)+` lower powers. Because `P` is monic in `y` of
full total degree `d`, its `y^d` term is the unique term with maximal
power `ell*tau*d`: an `x^i y^j` term has exponent at most
`ell*(tau*j-q*i)`, which is strictly smaller unless `(i,j)=(0,d)`.
Thus every factor of the norm has the same leading term

    (-t_tau)^d * u^(tau*d),

independent of `X` and of the root of `H`. The product has leading term
`(-t_tau)^(dg) u^(tau*d*g)`. This proves monicity after clearing the
finite negative powers. The ramified variable is only used to compute
the norm's leading term; the resultant itself lies in the stated Laurent
ring, with no source or target base change in the conclusion.

The resultant is `(-1)^g` times the characteristic polynomial of multiplication
by `Abar` on the finite free `C[u,u^(-1)]` module with relation `H=0`.
Cayley-Hamilton gives (1), including repeated factors. For (2), write
`H_ch=u^h H_0` with `u` not dividing `H_0`. Substitution in (1) shows
that `H_0` divides the polynomial `F(u,A)` after inverting `u`. Since
`H_0` and `u` are coprime in the UFD `C[c,u]`, it already divides there.
Multiplication by `u^h` proves (2). Raising the monic polynomial to its
`r`th power proves (3); this does not give a single equation in all powers
of the ideal.

## 2. Exact same-source countercontrol to lifting

Use the reviewed Section 5.4 control, in original coordinates `(s,t)`:

    g0=s^3*t+s, P=g0^2+t, Q=-g0^3.

It has the actual smooth selected partial normalization described in that
packet, with the normalized source coordinates `x=s+t, y=t` and chart

    x=u^(-1), Y=y=u^3*c-u^2, n=3, q=1, e=2.

Its normalized Laurent expressions are

    Y=z-u^2,
    G=(u^(-1)-Y)^3*Y+u^(-1)-Y,
    Abar=G^2+Y, Bbar=-G^3,
    H=z*(z-u^(-1))^3, H_ch=c*(u^4*c-1)^3.

Thus `d=8, N=12, g=4, tau=2, h=0`. Direct evaluations give

    g_0=-u^8-3u^5-2u^2,
    g_1=-u^8+u^5+u^2,
    a_0=Abar(0,u)=g_0^2-u^2,
    a_1=Abar(u^(-1),u)=g_1^2+u^(-1)-u^2.

The entire norm and a cleared polynomial are therefore

    D(u,X)=(a_0-X)*(a_1-X)^3,
    F(U,X)=(a_0(U)-X)*[U*a_1(U)-U*X]^3.                (4)

Equation (4) is monic in `U` of degree `16+3*17=67` with coefficients
in `Q[X]`. Both displayed factors are polynomials. Direct polynomial
division in the chart gives

    a_0-A=c*K_0,
    u*a_1-u*A=(u^4*c-1)*K_1, K_0,K_1 in Q[c,u],
    F(u,A)=H_ch*K_0*K_1^3.                              (5)

For every `r>=1`, the monic polynomial `F(U,X)^r` of degree `67r`
therefore annihilates `u` modulo the full `H_ch^r`, including the
triple factor and all its nilpotent thickenings.

Nevertheless `u` is not integral over the literal `C[A,B]`. On the
original source it is `1/(s+t)`, and `C[P,Q]` is contained in the normal
ring `C[s,t]`. An integral equation over the former would be an integral
equation over the latter and would put `1/(s+t)` in `C[s,t]`, impossible
at the generic point of the retained line `s+t=0`.

This control has the actual source overlap, full degree support, composite
gcd, and the entire common-face norm. It is explicitly non-Keller:

    J_(s,t)(P,Q)=3*g0^2*(3*s^2*t+1).

It also fails the necessary nonlinear congruence: on its face factor `z=0`,
the normalized source determinant is

    E_0(u)=3*g_0(u)^2*(-2-6u^3-3u^6),

which is not a nonzero constant. The full Laurent Jacobian there is
`u^(-2) E_0(u)`, whereas the congruence would require `kappa*u^(-2)`.
It refutes only the lift from monic norm identities
on every common-face thickening to a monic identity in the full target
ring. The exact coupled equations remain available to attempt that lift.

## 3. Mathematical checkpoint and evidence boundary

The source descent and the exact Jacobian supply `tau>0`. After that,
the norm uses only the source polynomial's full monic support and the
weighted face. It therefore supplies no discriminator against the closest
controls. Taking more face factors, retaining their multiplicities, or
passing to every fixed thickening does not repair this particular lift.

The first unsupported bridge is precisely

    F_ch(u,A)=H_ch*K, F_ch monic in u
       -> a monic equation equal to zero in literal C[A,B][u].

The conditional suffix survives if a new argument using the exact coupled
equations constructs such a zero identity. No formal-root coordinate,
target-ring division by `u`, nonsquare-leading assumption, even-support
assumption, coprime exclusion, or degree cutoff is used or newly proved.
The construction intended to bypass those special hypotheses fails as a
universal integrality mechanism at this lift.

`check_exact.py` independently differentiates the original source map,
compares the root-product norm with a symbolic resultant, checks its
degree and leading coefficient, and performs the two polynomial divisions
in (5). A target mutation must fail the face identity; a reviewed positive
control has an actual global polynomial expression for `u`. The proof of
all `r`, the normality obstruction, and Lemmas 1--2 are mathematical
arguments above, not inferences from bounded computation.

Observed exact replay on 22 September 2026:

    python3 research/a1-20260922/common-face-invariant/check_exact.py
    PASS-EXACT-COMMON-FACE-NORM; SymPy 1.14.0; 28 checks; degree 67.
