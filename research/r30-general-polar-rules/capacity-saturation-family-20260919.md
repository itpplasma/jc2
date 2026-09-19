# Full infinity capacity is attainable: an all-degree smooth retained-chart family

19 September 2026. AUTHOR-PROOF; fresh independent Luna review pending.
Companion: check_capacity_saturation_family.py.
This refutes an OVERBROAD P-only strict-capacity assertion. It does not refute
JC2 or a capacity bound under additional source hypotheses derived from an
actual mate. In fact the whole displayed family has no polynomial mate.

## 1. Exact family and statement

For an integer n>=1 and d in C*, put

    W=x*y^(2n)-1,
    P_n=y^(2n+2)*W^2+2*d*y*W.                              (1)

Set a=1, b=2n, k=n+1, r=2, M=2, N=6n+2, D=6n+4.
The top corner is x^M*y^N with coefficient one. Then:

A. P_n has no affine critical points, with an explicit polynomial Bezout
   certificate for its two partial derivatives.
B. In the exact retained moving-center chart

    y=t^-1,   x=t^(2n)-d*t^(4n+1)+t^(3n+1)*v,

   P_n=v^2-d^2*t^(2n) and J_(t,v)(x,y)=t^(3n-1).
C. Its primary resultant is exactly

    Res_X(F,G)=8*n*d^2*sigma^(8n+4),

   so I_primary=8n+4=M*(D-k-1)-b.
D. Its opposite excess ATTAINS the full submersion value:

    B_extra=10n+3=(M-1)(N-1)+Mk+b.                         (2)

E. No polynomial Q of ANY degree satisfies J(P_n,Q)=constant nonzero.

Thus the boundary-capacity equalities, proper intersection, positive primitive
weight, repeated-power top corner and a retained terminal normal form can all
hold without producing a Keller mate. The Q obstruction is essential here.

## 2. Smoothness, without trusting a solver

Expand P_n=A(y)x^2+B(y)x+C(y):

    A=y^(6n+2),
    B=-2*y^(4n+2)+2*d*y^(2n+1),
    C=y^(2n+2)-2*d*y.

At y=0, P_y=-2d!=0. If y!=0 and P_x=0, then

    x_c=y^(-2n)-d*y^(-4n-1),
    P_n(x_c,y)=-d^2*y^(-2n),
    P_y(x_c,y)=2n*d^2*y^(-2n-1)!=0.

The last equality is differentiation of the critical value, since P_x=0.
This proves absence of affine critical points for EVERY n and d!=0.

For an explicit original-ring certificate define

    K=(3n+1)*x*y^(4n+1)-(n+1)*y^(2n+1)-n*d.

Direct differentiation gives

    y^(4n+2)*P_y-K*P_x=2n*d^2*y^(2n+1).

P_y+2d is divisible by y^(2n); consequently
R=(P_y+2d)^2/y^(2n+1) is a polynomial for n>=1. Define

    A_Bez=-R*K/(8n*d^4),
    B_Bez=R*y^(4n+2)/(8n*d^4)-(P_y+4d)/(4d^2).

Then A_Bez*P_x+B_Bez*P_y=1 exactly. Scalar divisions are legal because
n>=1 and d!=0. This is not merely an empty finite-field critical locus.

## 3. Exact moving-center chart and its limitation

Identity (1) can be written in the source fraction field as

    P_n=(x*y^(3n+1)-y^(n+1)+d*y^-n)^2-d^2*y^(-2n).

Substitute the chart in B: the bracketed expression is v exactly. The chart
Jacobian is t^(3n-1). It is a local rational chart, not a polynomial source
automorphism.

The canonical kernel of notes 64/70 is a DIFFERENT slice. On
x=t^(2n), y=t^-1+t^n*w, the perturbation 2d*y*(xy^(2n)-1) has an earlier
term 4n*d*t^n*w. It does not satisfy the canonical jet-kernel condition
through t^(2n). Hence (1) does NOT refute a strict-capacity theorem restricted
to that exact canonical kernel. It refutes inferring the same bound from the
larger moving-prefix normal form, primary formula and rectangle alone.

For n=5 the rectangle is [0,2]x[0,32] and u+v=17. This crosses the numerical
size threshold, but is NOT a verified minimal RNS passport: no Q exists.
The example must not be promoted into a Keller or JC2 counterexample, or used
to refute additional unexplored minimality/face assumptions.

## 4. Primary and global budget, at every n

Let z=sigma^(2n+1). Direct homogenization gives

    Phi=X^2-2*z*X+2*d*z^2*X+z^2-2*d*z^3
         =(X-z+d*z^2)^2-d^2*z^4.

Thus F=Phi_X=2(X-z+d*z^2). At its unique root,
Phi=-d^2*sigma^(8n+4). On F=0 the second gradient polar is

    G=D*Phi-sigma*Phi_sigma-X*F
      =2n*d^2*sigma^(8n+4).

Since deg_X G=2, the resultant is 4*G at that root, proving C.
The gradient Bezout certificate proves properness of the homogeneous gradient
intersection; the top corner confines infinity intersections to the two
coordinate points. The rectangular global-budget identity from
polar-budget-mate-mechanisms-20260919.md therefore gives

    0=L_aff=(D-1)^2-I_primary-N(N-1)-B_extra,

and elementary substitution yields B_extra=10n+3. Direct opposite-chart
resultants independently check n=1,2 in the companion script.

## 5. Actual mate obstruction, not a P-only contradiction

An original polynomial Q pulls back to C[[t,v]][1/t]. If J(P_n,Q)=kappa,
then in the exact chart

    J_(t,v)(v^2-d^2*t^(2n), Q_hat)=kappa*t^(3n-1).

The no-pole and terminal-resonance lemmas in
terminal-mate-resonance-20260919.md imply 2n divides 3n, impossible for n>=1.
Hence no polynomial mate exists, regardless of its degree or rectangle.

There is also a short independent homogeneous check. Use weights 1 for t
and n for v. After removing lower homogeneous first integrals, the required
part of Q_hat has weight 2n. Its only possible monomials are

    t^(2n), t^n*v, v^2.

Only t^n*v can produce the even-v RHS t^(3n-1); its bracket also produces a
nonzero t^(n-1)*v^2 term, which neither of the other two monomials can cancel.
The latter two contribute in the odd-v character or form a first integral.
This gives the same contradiction without a bound on the full Q.

## 6. Consequence for the live plan

Do not seek a strict B_extra bound under rectangle + retained local form +
nonzero leakage + submersion alone: (1) attains equality at arbitrarily large
degree. Either derive additional canonical/source restrictions from full
Keller, or combine capacity with a mate obstruction. The local resonance test
already eliminates this entire attained-capacity family and the nonresonant
canonical classes; the remaining resonant classes still need a global argument.
This is a precise invalid-inference control, not a reason to discard all polar
or capacity calculations. Keep the canonical and translated families separate.

## Verification

Executed with Python 3.13.5 / SymPy 1.14.0:

    python3 check_capacity_saturation_family.py

PASS at n=1,2,3,5, d=2 for source supports, exact gradient Bezout identities,
critical-value derivatives, terminal chart/Jacobian and primary resultants;
direct opposite resultants pass at n=1,2,d=1. The proof above, not these
samples, quantifies over n,d. No independent reviewer or full repository gate
was run in this tool-limited session. Review required before graph promotion.
