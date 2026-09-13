# Integral characteristic polynomial and finite Magnus contact at the source end

13 September 2026. **PROVED HERE at the stated scopes; independently audited.**
This continues `zero-endpoint-source-consequences.md`, sections 2-3,
using the original source field throughout. Original unrestricted JC2
remains OPEN.

## 1. Packet and scope

TERMINAL CLAIM: unrestricted original plane JC2 with all four inverse
identities.

ESTABLISHED: an actual polynomial Keller pair J(P,Q)=kappa !=0 in the
monic depressed signed-strip chart, n=beta*p, m=beta*q, Delta=beta-alpha>0;
B monic after a constant target scaling; the exact source endpoint
kappa0=0, f0=w^n; every generic P=s root over
x=0 satisfies ord_x y>-1 and gives Q regular; finite constant Magnus
extraction with every allowed coefficient retained.

FIRST GAP: transfer the finite root expansion at s=infinity to the actual
x=0 target function q0(s), without interchanging uncontrolled Laurent
limits or assigning old pole budgets to a replacement packet.

FALSIFIER: an x-pole in the normalized characteristic coefficients, or a
specialized root that leaves the constant Magnus window despite a monic
polynomial factorization over C[x][[u]].

CHECK: integrality in x of every actual root value, then Hensel factorization
of a monic polynomial whose coefficients are polynomial in x. A separate
exact parametrized-curve control tests the proposed stronger equality.

The integrality assertion below allows arbitrary p:q. The contact and
valuation-budget assertions assume gcd(p,q)=1, q>p>=1. Their proof uses
the actual source pair and does not replace its residue curve parameter by
an assumed Kummer parameter.

## 2. An integral characteristic polynomial

Let s be an indeterminate. In an algebraic closure of C(x,s), let y_i be
the n roots of P(x,y)=s. Define

    C(x,s,T)=product_(i=1)^n (T-Q(x,y_i)).                 (1)

Because the leading y coefficient of P is x^(alpha*p), the usual monic
polynomial norm gives

    C in C[x,x^(-1),s,T],
    C monic of T degree n.

Equivalently, with the usual resultant convention,

    C=x^(-alpha*p*m) Res_y(P-s,T-Q).

Every y_i has ord_x y_i>-1 by the source endpoint theorem, and the complete
Keller equation gives

    dQ(x,y_i(x,s))/dx = -kappa*partial_s y_i.

The right side has x order greater than -1. Thus every Q(x,y_i) has
nonnegative x order. Their elementary symmetric functions have the same
property. A Laurent polynomial in x with coefficients in C[s] cannot
have a negative power of x while being x-integral over C(s). Therefore

    C(x,s,T) in C[x,s,T].                                (2)

In particular Q is integral over C[x,P], and C(0,s,T) is a nonzero monic
polynomial. Its roots are actual finite target values, including the
specializations of escaping source branches. This is not integrality of
an arbitrarily chosen auxiliary packet.

One immediate consequence is that P(0,y) is nonconstant. Otherwise the
identity C(0,P(0,y),Q(0,y))=0 is a monic complex polynomial equation for
Q(0,y), forcing Q(0,y) constant as well. Both y derivatives would vanish
at x=0, contradicting the Keller identity.

## 3. Canonical choice at the exponent -1

The root expansion of the actual B has zero coefficient at root exponent
-n. Indeed B A_t is a polynomial in t and has a polynomial t antiderivative.
After t is expressed in the monic root Z=A^(1/n), its differential is

    B(z,t(Z))*n Z^(n-1) dZ.

An exact formal differential has zero residue. Hence the coefficient
b_(-n) of B(z,t(Z)) is identically zero.

The finite packet still permits adding the arbitrary term a_(-p)/P; this
argument does not declare that permitted choice universally zero. For the
present comparison choose a_(-p)=0. Set

    U_j(s)=sum_(r=1-p)^q a_r*xi_j^r*s^(r/p),
    xi_j^p=1,
    a_q=1.                                              (3)

All other actual Magnus coefficients remain in (3), including every
negative index in the stated interval. With an arbitrary a_(-p), the final
contact statement must instead retain the term -a_(-p)/s.

## 4. A legitimate specialization of the finite window

Assume gcd(p,q)=1. Put

    u=s^(-1/p), V=u^q T, N=p+q.

The generic root expansion bounds every elementary symmetric function in
(1) by its obvious s degree. Consequently

    Ctilde(x,u,V)=u^(q*n) C(x,u^(-p),u^(-q)V)
                in C[x,u,V].

It is monic of V degree n and

    Ctilde(x,0,V)=(V^p-1)^beta.

The p factors (V-xi_j^q)^beta are pairwise coprime with constant nonzero
resultants. Hensel factorization in the u-adically complete ring
C[x][[u]] therefore gives unique monic degree-beta factors C_j whose
coefficients are in C[x][[u]]. No polynomial in x is inverted.

Let

    F_j(u)=u^q U_j(u^(-p)).

For x nonzero, the exact finite Magnus extraction gives every root in the
j-th factor in the form

    V=F_j(u)+c_i*x^(Delta/beta)*u^(N-1/beta)
               + higher u orders,

where the beta leading constants c_i are nonzero and differ by beta-th
roots of unity. Their product is a nonzero constant depending on j and
the fixed normalization. This is precisely the forced coefficient
-kappa*z^Delta/(p*Delta) at root exponent 1-n, with x=z^beta.

Write the shifted factor as

    C_j(x,u,F_j(u)+W)
      =W^beta+sum_(k=1)^beta c_(j,k)(x,u) W^(beta-k).

The generic root orders and the fact that every coefficient has integral
u exponents give

    ord_u c_(j,k) >= k*N,        1<=k<beta,
    ord_u c_(j,beta) >= beta*N-1.

The coefficient at the last possible order beta*N-1 is exactly

    [u^(beta*N-1)] c_(j,beta) = gamma_j*x^Delta,
    gamma_j in C*.

It is the product of the beta forced scalar coefficients. At x=0 it
vanishes. Since every coefficient is in C[x][[u]], specialization now
gives

    ord_u c_(j,k)(0,u)>=k*N,  1<=k<=beta.

Any root W of the specialized monic factor has order at least N: if its
order were r<N, W^beta would have strictly smaller order than every other
term and could not cancel. Thus every root q0(s) of C(0,s,T), in every
Puiseux expansion at infinity, satisfies for some j

    q0(s)-U_j(s)=O(s^(-1)).                              (4)

The argument takes place entirely in monic polynomials with x-regular
coefficients. It does not substitute an x=0 branch into an uncontrolled
infinite Laurent expansion.

## 5. The possible exponent -1 also vanishes

Let H in C[x,y] be the exact source primitive

    dH=P dQ+kappa*y dx.

Along any generic P=s branch at x=0,

    d(H-sQ)/dx=kappa*y.

Since ord_x y>-1 and Q is x-regular, the same derivative argument proves
H is x-regular. Let h0(s),q0(s) be their constant terms in the branch
residue field. Holding x fixed and differentiating P=s gives

    partial_s H=s*partial_s Q,
    h0'(s)=s*q0'(s).

Consequently, in that actual residue field,

    q0(s) ds=d(s*q0(s)-h0(s)).                           (5)

At any place over s=infinity, with s=t^(-e), a term c/s in q0 contributes
residue -e*c to q0 ds. Exactness forces c=0. Since U_j in (3) has no
s^(-1) term, (4) improves to

    q0(s)-U_j(s) has only exponents strictly below -1.   (6)

This is a finite contact theorem for the actual target branch. It does
not prove equality with U_j, and makes no claim that every source root
coefficient beyond this window is x-regular.

## 6. Actual branch-degree and valuation budget

Retain 0<alpha<beta and add the recorded source rectangle bounds

    deg_y P=beta*p,
    deg_x P=alpha*p,
    deg_x [y^j]P<=alpha*p,
    [y^(beta*p)]P=x^(alpha*p).

Every specialized q0 has leading term xi_j^q s^(q/p) by (4). Thus in any
actual branch residue field F_E, every place above s=infinity has
ramification index divisible by p: the valuation of q0 is (q/p) times
that of s, and gcd(p,q)=1. Therefore

    [F_E:C(s)]=p*ell_E

for a positive integer ell_E. This applies also to the finite source
curve x=0, whose P degree is nonzero by section 2. Write

    deg_y P(0,y)=p*ell_0, ell_0>=1.

On the normalization of the generic P=s fibre, let E range over the
escaping places above x=0 and put

    e_E=v_E(x)>0,
    h_E=-v_E(y)>0.

The endpoint theorem gives h_E<e_E. The x map has degree beta*p, and its
finite source x=0 part has total degree p*ell_0, so

    sum_E e_E*ell_E=beta-ell_0.                           (7)

All poles of y lie above x=0. At finite nonzero x this follows from the
unit leading y coefficient. At x=infinity it follows by multiplying
P-s by x^(-alpha*p): the rectangle makes its coefficients regular in
1/x, and its leading y coefficient is the unit 1. Since the y map has
degree alpha*p,

    sum_E h_E*ell_E=alpha.                              (8)

There is at least one escaping place: alpha*p>0 in (8). Subtracting gives
the exact positive budget

    Delta-ell_0=sum_E (e_E-h_E)*ell_E >=1.               (9)

In particular Delta>=2. This recovers the
consecutive-slope coprime exclusion in `zero-endpoint-source-consequences.md`,
section 1, under the additional rectangle hypotheses used in this section.
For larger Delta, equation (9) constrains actual branch degrees and
ramification data; it does not establish that those branches are impossible.

## 7. Exact control against upgrading contact to equality

The polynomial parametrization

    s=t^2-1,
    q=t^3-(3/2)t

is birational and immersive: the two derivatives have no common zero.
Its image has one place at infinity and satisfies

    q^2=s^3-(3/4)s+1/4.

Its actual expansion is

    q(s)=(s-1/2)*sqrt(s+1)
        =s^(3/2)-(3/8)s^(-1/2)+(1/8)s^(-3/2)+... .

Thus it has exactly the contact (6) with the finite packet

    U(s)=s^(3/2)-(3/8)s^(-1/2),

but q(s)!=U(s). It also has q ds exact, since its pullback is
(2t^4-3t^2)dt. The negative packet mode is nonzero even though the target
curve itself has a polynomial parametrization and no affine poles.

This is not an actual residual Keller pair or a deformation of one. It
decisively rejects only the inference from the new contact, a polynomial
target parametrization, and one-place geometry to exact packet equality
or negative-mode vanishing. Full source deformation data would have to
supply an additional strict invariant for that stronger conclusion.

## 8. Evidence and integration

Independent review passed the complete frozen candidate, SHA256
`7ab31333b8e840326ecfeb0a5ebf442ac28396c22ecf1223038a68dd2b2395ba`,
at the main integration base `261ac0f`. The frozen review has SHA256
`346208550d62541b8bedade14020b46ccd8f7b89d49a038185a87bc410507a94`.
It checked coefficient descent in
C[x,s], Hensel factorization without x denominators, the full scalar product,
exact differential at infinity, and all residue-field degree factors in
the budget. The controller separately replayed the exact equation,
immersion, strict remainder and primitive of section 7's control.

The existing `check_finite_magnus_transverse_packet.py`,
`check_logarithmic_root_trace.py` and
`check_signed_strip_keller_chart_bridge.py` pass for the shared extraction,
source and rescaling identities. These are finite controls, not the proof
of the all-parameter assertions. No additional tuple search is used.

The incoming finite reconstruction gives an equivalent polynomial system
for the stated source class. Every accepted branch must satisfy this note's
integrality and, at its coprime/rectangle hypotheses, its contact and positive
budget. These are consequences of the complete source pair, not extra
genericity assumptions or substitutes for the marked-ideal tests.
