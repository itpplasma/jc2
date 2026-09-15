# R7-5: an actual polynomial control against bounded-strip exclusion

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF of a hostile control;
not a Keller solution and not an exceptional-family exclusion.** All three
families A,B,C of the R7 normalized-families note are retained. The
construction has the SAME polynomial coefficients at both ends; it is
stronger than independently prescribing soluble formal germs.

## 1. A common size-one polynomial with every required face

Use u=xy^2, t=1/y, lambda=1, and let H be any monic degree-six polynomial
with H(0)=0. Let c!=0 and put

    R(u)=u^3(u-1)^15, K_c(z)=(z-c)^6(z-4c)^3/z^3,
    p_l=[z^l]H, k_l=[z^l]K_c.

Use the size-one values q_l,v_l,D_l of the explicit-family-systems note.
Define Q_S=sum_(l=-3)^6 P_l(u)t^l by

    P_l=k_l*u^(6+2l),                                -3<=l<=0;
    P_l=u^q_l*(u-1)^v_l*(p_l+k_l*(u-1)^D_l),          1<=l<=5;
    P_6=R(u).                                             (1)

**Lemma 8 (AUTHOR PROOF).** S(x,y)=Q_S(xy^2,1/y) is a polynomial with
support in P_1, both complete prescribed H5 faces, finite initial form H,
and S(0,0)=0.

Proof. For 1<=l<=5, D_l>0, so the constant coefficient of the row
polynomial in u-1 is p_l and its leading coefficient is k_l. The row
factorization gives exactly the support, u-divisibility and finite Newton
divisibility. For l<=0 the finite chart has positive delta-order, so
these rows make no contribution to H. Their highest u-coefficients are
exactly k_l. Row 6 is the prescribed R. Thus the full infinity face is
K_c and the full finite initial is H, not merely their top coefficients.
All monomials have x,y exponents nonnegative by j=2i-l. No constant
monomial occurs: for l=0, P_0=k_0*u^6. QED.

No equation is solved by dividing by a face coefficient. In particular
vanishing p_l and k_l cause no missing stratum. For H of family A both
roots of 2b^2-5b+5 are allowed; for B and C the same type-I construction
applies for every beta!=0. One may take c=1 throughout.

## 2. A nonzero source scalar and two growing homogeneous prefixes

**Theorem 9 (AUTHOR PROOF).** For every one of the three arithmetic
families, use (1) with its required H and define the ACTUAL polynomials

    F=S^m+y, G=S^n-x.                                      (2)

They have the required two marked faces and the same finite H^m,H^n.
Their Jacobian is nonconstant but has J(0,0)=1. With s=m+n,
E=3s-2, I=6s+1, their two operators satisfy

    [delta^r]O_delta=0 for r<3m+3;
    [epsilon^r]O_inf=0 for r<6m-2,                         (3)

as identities in the ENTIRE Laurent variable z. The next displayed
orders are nonzero. Thus these are growing, two-endpoint homogeneous
prefixes, not a full solution through the first sourced orders E,I.

Proof of the marks. All three families have n-m>=3. Added y contributes
delta^(3m+3)/z and epsilon^(6m-2)/z in the two normalized F charts.
Added -x contributes -(1+delta)delta^(3n-6)z^2 and
-epsilon^(6n+3)z^2 in the G charts. Every exponent just listed is
positive. Thus neither initial form changes. The added x,y also lie
strictly inside both outer support inequalities at their respective
sizes, so the entire two marked outer faces remain unchanged.

Direct plane differentiation gives

    J(F,G)=1+m*S^(m-1)*S_y-n*S^(n-1)*S_x.                 (4)

Since S(0,0)=0 and m>=2, the constant coefficient is 1. This is also
the single infinity source slot [epsilon^I z^0]O_inf=-1. We do NOT
claim that the whole first sourced order, or the finite source scalar,
agrees with a constant Jacobian.

For the finite end put f=delta^3 S|chart, with f(0,z)=H(z). Exact
chain-rule expressions are

    S_x=delta^2*((delta*f_delta-3f)/z^2+3f_z/z),
    S_y=delta^-7*(2(1+delta)z*(-3f+delta*f_delta)
                                      +(6+5delta)z^2*f_z).

Substitution in delta^E times (4) gives the first order 3m+3. If
n-m>3, its coefficient is

    -3n H^(n-1)(zH'-H)/z^2.                               (5)

If n-m=3, the additional term is 6m*z*H^(m-1)(zH'-H), so the coefficient
is 3H^(m-1)(zH'-H)(2m*z^3-nH^3)/z^2. It is nonzero by deg H=6;
in the three families the equality case is only (m,n)=(2,5).
Also zH'-H!=0 because H is monic of degree six. This proves the finite
part of (3) and the asserted failure at its next order.

At infinity put B=epsilon^6 S|chart, with B(0,z)=K_c(z). Here

    S_x=epsilon^-9*((6B-epsilon*B_epsilon)/z^2+2B_z/z).

In the raw operator O_inf=-epsilon^I J, the first nonzero order is
6m-2, with coefficient

    2n K_c^(n-1)(3K_c+zK_c')/z^2.                         (6)

The S_y term has strictly larger order; equivalently this follows by
inserting the four perturbations above in the operator definition.
The Laurent degree of K_c is six, so (6) is nonzero. This proves the
infinity part of (3), including both quadratic labels. QED.

## 3. An entire high strip is also identically satisfied

**Corollary 9.1 (AUTHOR PROOF).** The highest t-degree of J(F,G)-1 in
(4) is 6n-2, with nonzero coefficient

    -n R(u)^(n-1) R'(u).                                  (7)

Consequently all 6m toric Jacobian rows

    6n-1 <= l <= 6(m+n)-2

vanish identically, although the full sourced system is not satisfied.

Proof. Differentiating x gives S_x of degree 4 in t with top R'.
Differentiating y gives S_y of degree at most 7. Therefore the two
nonconstant terms in (4) have respective upper degrees 6m+1 and 6n-2.
The latter is strictly larger because n>m, proving (7). QED.

These controls persist after the target-composition gauge of the R7
system note, since the gauge leaves the complete Jacobian unchanged.
Thus a bounded-width top strip, both prescribed faces, the common H,
polynomial descent, and one nonzero source scalar do not together force
an inconsistency uniformly in m. This does not rule out a structural
argument that also uses the remaining rows. It identifies exactly what
such an argument must add, instead of treating a unit transfer as a
source obstruction.

## First gap

The controls fail the remaining first-source window equations. Exclude
simultaneous satisfaction of those remaining equations with the shared
polynomial coefficients on each family. No obstruction to the FULL
system, and no counterexample to H10 or JC2, has been constructed here.

## Controls and validation

P5 of check_r7_h10_common_coefficients_gpt_6_astra_pro.py reconstructs
actual size-one plane polynomials, checks every support monomial, both
entire faces, the finite H, and the origin. It independently differentiates
(2) in the plane at exact points. P6 treats the first endpoint derivatives
as independent symbols and derives (5),(6) directly from the two
operators before inserting either H type. The universal proof is above;
finite samples do not establish a universal emptiness claim. There is
no rational Groebner computation and no appeal to the d<=8 T9 data.
