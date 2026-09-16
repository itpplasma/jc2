# Native source dual, exact lag, and a descended full-mark control

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF at the scopes below; universal H10 OPEN.**
Base main: 2eee20e8262c66033c8242ba76061f175d71436d.
This continues the raw construction and canonical diagnostic of notes 01--03.
No fixed-family exclusion is the target or conclusion of this note.

## 1. Which part of the native source coefficient is inhomogeneous?

Retain the notation of 03. In particular

    W R E'-a R'E=-h R,
    E=u*f(u^h), deg f=delta>=1,
    R monic, deg R=d_R,
    C=Pi_(KW+a)(G^m-F^n)=-kappa R^K E,
    K=mn-m-n.                                                        (1)

Work over any coefficient C-algebra with the stated leading coefficients
and face constants units; nilpotents are allowed. Put e=1+h*delta=deg E
and let e_e be the leading coefficient of E. The coefficient at degree
 d_R+e-1 in (1) gives

    a*d_R=W*e.                                                       (2)

Indeed e>1 and W*e-a*d_R is a numerical scalar, while e_e is a unit.
The formal expansion at u=infinity with monic branch

    H_infty=R^(a/W)=u^e(1+O(u^-1))                                   (3)

therefore has integral exponents and coefficients in the SAME coefficient
ring. It is only a formal series; it is not an actual raw global column.

Subtract the leading formal homogeneous direction and write

    P=E-e_e*H_infty.

Then W P'-a(R'/R)P=-h and deg_infty P<e. Descending from degree e-1,
the coefficient at degree j-1 has diagonal W*(j-e). For e-1>=j>=2 it
is a nonzero numerical unit, so [u^j]P=0. At j=1 it gives

    [u]P=1/(W*delta).                                                 (4)

This descent works over nonreduced rings too: it divides only by nonzero
integers and the already fixed W. All lower coefficients of P are retained.

## 2. The exact two-coefficient diagnostic

Set

    d_top=K*d_R+e,  d_src=K*d_R+1,
    b_gap=[u^d_src] R^(K+a/W).                                        (5)

The scalar b_gap is a finite binomial polynomial in the coefficients of R
with rational coefficients. There is no coefficient fraction field.
On the two indicated angular coefficients define

    lambda_native(A)=[u^d_src]A-b_gap*[u^d_top]A.                      (6)

Equations (1)--(4) give

    lambda_native(C)=-kappa/(W*delta).                               (7)

The functional annihilates the ONE complete formal direction
R^(K+a/W). It does NOT thereby annihilate T, the other raw G columns,
all source-free completions, or an independently normalized endpoint.
Equation (7) is a sourced coefficient identity, not the adjoint required
by fallback A. A terminal application must still prove lambda*T=0 on the
complete relevant marked module, or use the saturated all-row criterion.

## 3. The native inhomogeneous lag is nonpositive

Use the actual opposite support notation from 03:

    M1+B*W=Ainf*d_R+B*h*Slack, Slack>=0,
    I=(m+n)*M1+B*a-Ainf.

The whole polynomial coefficient C has the degree from 03 and can have
positive routing lag h*(Ainf*delta-K*B*Slack). But after the formal
homogeneous prefix is removed, its first forced angular coefficient has
degree d_src in (5). The opposite order assigned to that coefficient is

    R_inhom=mn*M1+B*(K*W+a)-Ainf*(K*d_R+1).

Thus the exact identity is

    I-R_inhom=-K*B*h*Slack<=0.                                       (8)

Proof: substitute mn=K+m+n and the displayed support identity. QED.

This does NOT show that an actual raw column legally cancels the higher
prefix. It shows that the tempting positive lag of the WHOLE native
coefficient includes a formal homogeneous infinity prefix. One must prove
its survival in the actual saturated image, rather than treating its
degree as the degree of an already protected inhomogeneous source class.
For a top corner Slack=0, (8) is equality, not a source-arrives-first gap.
For off-top corners it can be strictly negative. The complete residual
window is still necessary.

## 4. Hostile H5 normalization check: two different source diagnostics

For the native H5 eigenface,

    rho=2, h=1, r0=3, s0=0, W=6,
    R=u^3*(u-1)^15,
    E=u*(-3+5u-2u^2)/9,

one has delta=2 and (7) is -kappa/12. In contrast, the adapted finite H5
primitive in R9-04 satisfies

    3 R_fin'-2(H'/H)R_fin=kappa,
    deg H=6, deg R_fin=4.

Its first inhomogeneous coefficient after the monic H^(2/3) direction is
-kappa/9. That is the repaired R9-04 source value. The two values are not
contradictory: they are diagnostics in DIFFERENT formal/contact coordinates.
No identification of them is permitted without the exact adapter and its
source multiplier. The full Mobius reversal factor from R9-04 remains
(1+X)^(v+D), as checked in check_raw_rees.py.

More generally, for V P'-b(H'/H)P=c*z^(r-1), deg H=d_H and
D=b*d_H/V an integer greater than r, a polynomial P of degree D has
first inhomogeneous coefficient c/(V*(r-D)) after its leading H^(b/V)
direction. The proof is the same diagonal descent. If D=r, the source
resonates and this coefficient equation is inconsistent. The separate
low-degree possibility deg P<=r must be retained in the general
nonconstant-source case; this statement does not suppress it.

## 5. A descended source-mark control for the canonical LINEAR block

The following is a REGRESSION CONTROL, not a fixed-(m,n) exclusion.
It proves that the canonical linear block in 03 cannot replace the rest
of the complete marked Jacobian equations, even with actual polynomial
source descent and both translated endpoint faces.

Set X=x*y^4 and

    f(X)=(-4X^2+9X-5)/5,
    H=x*(X-1)^3,
    P=H^2+x,
    Q=H^3-4*y*f(X).                                                  (9)

These are actual original-plane polynomials. For r=2,3 respectively they
satisfy all the following explicitly listed marks:

    0<=x exponent<=4r, 0<=y exponent<=12r;
    4*(x exponent)-(y exponent)<=4r;
    complete weight-4r face H^r;
    (y exponent)-2*(x exponent)<=4r,
       with equality only at (4r,12r);
    complete highest-y row x^(4r)*y^(12r).

Proof. The terms of H^r have exponents (r+k,4k), 0<=k<=3r.
The added x in P has exponents (1,0). The added terms in Q have exponents
(0,1),(1,5),(2,9). Each inequality follows immediately, and the two added
parts are strictly below both relevant faces. QED.

Consequently x -> x+1 gives both constant nonzero Laurent bottom faces
and the full inverse-binomial marks from the same P,Q. No independent
endpoint gauge is involved. No unstated GGV minimality or H9 collapse
condition is claimed for this control.

In the native chart x=u*t^4,y=t^-1, put

    R=u*(u-1)^3, E=u*f(u),
    F=R^2*t^8+u*t^4,
    G=R^3*t^12+B(u)*t^-1, B=-4*f(u).

For the canonical diagnostic of 03, s=8 and q_G=-5. Its unit is
U=1+(u/R^2)t^-4. The top G term cannot contribute at q=-5, since
12-(-5)=17 is not divisible by four. The t^-1 term contributes

    Pi_(-5)(G)=((-1)/(-5))*B*(5/8)*u/R^2
               =-E/(2*R^2).                                         (10)

Thus (9) satisfies the exact canonical LINEAR source block with kappa=1.
Nevertheless its Jacobian is not the required monomial. In fact the
highest native Jacobian row is

    [t^15]J(F,G)=12*R^2*(R-u*R') != 0,                               (11)

whereas the required source would be -t^2. No other pair of terms in
(9) contributes at t^15, so (11) cannot be cancelled within this control.
This is an explicit actual raw failure of a first-source-block shortcut,
not a Keller counterexample or a failure of universal H10.

The nonlinear defect diagnostic also exposes the missing hypotheses.
Direct expansion gives

    Pi_7(G^2-F^3)=11*R*E,

not the value -R*E forced by the COMPLETE source in 03. Indeed only its
t^11 term 2*R^3*B can contribute through the four-step unit expansion,
and (11/7)*(-7/8)*(u/R^2)*(2*R^3*B)=11*R*E.
There is no contradiction with 03: the complete Jacobian hypothesis is
false here. Appending a derived row is safe; discarding the remaining
rows in its favour is not.

## 6. Predictions before the companion checker

The proofs above were written before the companion checker execution.
It must independently reproduce (2),(4),(7),(8), the full source support
of (9), both translated bottoms, the diagnostic (10), the nonzero row
(11), and the different nonlinear value 11*R*E. It must also retain the
correct H5 -1/9 adapted value separately from -1/12 native.
The algebraic assertions are the proofs, not extrapolations from controls.

## Persistence decision and exact remaining gap

PIVOT from whole-native-coefficient degree to the complete saturated
raw system. Notes 01--03 identify the true raw module and explicit source
block; sections 1--3 here show exactly which part is inhomogeneous and why
a positive whole-coefficient lag is not yet survival. The next terminal
obligation remains ALL-STRATA SOURCE NONMEMBERSHIP (or a strict marked H9
feedback reduction) with every original row and endpoint present.
No kappa^N compatibility certificate or universal source-survival theorem
is asserted by this note.
