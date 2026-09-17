# Literal unrestricted coefficient system for the cubic-surface producer

Date: 2026-09-16. The equations below are exact and unrestricted in polynomial degree. Neither their solvability nor their inconsistency is established. They are not presented as a proof of JC2.

## 1. The fixed ring and its unique normal form

Use the smallest new surface from 05-polynomial-poisson-lift-and-torsion-identification.md:

    B=C[q,w,r]/(w^3+a w-q^2r), a=4/9.

Write the two unknown elements uniquely as

    F=f_0(q,r)+f_1(q,r)w+f_2(q,r)w^2,
    G=g_0(q,r)+g_1(q,r)w+g_2(q,r)w^2,

where all six f_i,g_i are arbitrary elements of C[q,r], without any degree or support cap. Set c=q^2r. For j=0,...,4 define

    K_j=sum_(0<=i,l<=2, i+l=j)
             ((partial_q f_i)(partial_r g_l)
                       -(partial_r f_i)(partial_q g_l)).

For j=0,...,3 set

    L_j=sum_(0<=i,l<=2, i+l=j+1)
             (l (partial_q f_i)g_l-i f_i(partial_q g_l)),

    M_j=sum_(0<=i,l<=2, i+l=j+1)
             (i f_i(partial_r g_l)-l (partial_r f_i)g_l),

    N_j=q^2 L_j+2qr M_j.

Then {F,G}=1 is equivalent to precisely the following three equations in C[q,r]:

    aK_0+N_0+c(3K_1-2aK_3+N_3)+3c^2 K_4 = 1,          (E0)

    -2aK_1+N_1+2a^2K_3-aN_3+3cK_2-5acK_4 = 0,        (E1)

    3K_0-2aK_2+N_2+3cK_3+2a^2K_4 = 0.               (E2)

## 2. Proof

At fixed q,r,w the unreduced bracket is

    (3w^2+a)(F_q G_r-F_r G_q)
       +q^2(F_q G_w-F_w G_q)
       +2qr(F_w G_r-F_r G_w)

    =(3w^2+a)sum_(j=0)^4 K_j w^j+sum_(j=0)^3 N_j w^j.

Reduce with

    w^3=c-aw,
    w^4=cw-aw^2,
    w^5=cw^2-ac+a^2w,
    w^6=c^2-2acw+a^2w^2.

The three resulting coefficients of 1,w,w^2 are exactly the left-hand sides of (E0)-(E2). Since the defining relation is monic of degree three in w, the normal form is unique. This proves necessity and sufficiency, without localization. QED.

## 3. Exact extraction of a terminal plane counterexample from a solution

For any solution of (E0)-(E2), substitute

    q=x+x^5y^2,
    w=x^2y+(1/3)x^6y^3,
    r=y(x^4y^2+3)(x^4y^2+4)/27

into F and G. The preceding packet proves exactly that the two resulting plane polynomials have Jacobian 1 and coincide on the three distinct points

    (1,0), (-1/2,4i sqrt(3)), (-1/2,-4i sqrt(3)).

Thus no additional rational-to-polynomial descent, properness hypothesis, field-degree bound, or noninvertibility test remains after an actual finite polynomial solution of these equations is supplied. The missing step is the solution itself.

An inconsistency proof for this system would exclude this producer, not prove unrestricted JC2. There is no proof that every hypothetical Keller counterexample factors through this fixed surface.

## 4. Why the two proposed shortcuts are not substitutes

The finite-coordinate and universal scalar quadratic Pluecker separators proposed in the preceding conversation are ruled out by 01-finite-window-no-go.md and 03-universal-quadratic-separator-no-go.md. The claimed identification of maximal-weight divisibility with finite-end unramifiedness is refuted at the local rational level by 02-actual-finite-end-order.md. Neither shortcut can be invoked to call (E0)-(E2) settled.

The complete torsion theorem and the polynomial Poisson lift give an exact connection to the attached other-agent result. They do not prove that the nonlinear global Darboux equation has a solution, nor that every such solution is impossible.

## Exact certificate

verify_cubic_bracket_system.py treats the coefficient values and all their first q,r derivatives as 18 independent symbols. It verifies the unreduced bracket coefficient formulas and the normal-form reduction by exact symbolic polynomial identities. This checks the formulas for arbitrary coefficient polynomials, not merely a finite degree sample.
