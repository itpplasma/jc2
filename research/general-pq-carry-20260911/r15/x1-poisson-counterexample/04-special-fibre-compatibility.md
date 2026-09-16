# Two components, all finite jets, and the actual chart transition

Status: AUTHOR-PROOF. This is a route-changing negative control against finite-jet exclusion, not a polynomial Poisson pair.

## 1. Both component equations are necessary

Write F=A+wB and G=C+wE. At q=0, let

    f_e(r)=A(0,r)+e B(0,r),
    g_e(r)=C(0,r)+e E(0,r),
    u_e(r)=A_q(0,r)+e B_q(0,r),
    v_e(r)=C_q(0,r)+e E_q(0,r),  e in {0,1}.

Because n>=2, the q^n and n r q^(n-1) terms vanish on both components. The exact restrictions are

    (2e-1)*(u_e*g_e'-f_e'*v_e)=1.                 (C1)

The two equations have opposite signs and are retained separately. They are not replaced by a trace or a sum. These equations alone are consistent: F=q requires g_0=-r+constant and g_1=r+constant.

## 2. Explicit polynomial solutions to every finite q-adic truncation

For every integer N>=1, set

    B_N=sum_{k=1}^N (-1)^(k+1)*binomial(2k,k)*q^(n(k-1))*r^k,
    G_N=(w-1/2)*B_N.

Direct use of the recurrence in 01 gives the exact identity in B_n

    {q,G_N}-1 = (-1)^(N+1)*(2N+1)*binomial(2N,N)*q^(nN)*r^N. (C2)

The w-coefficient of the error is identically zero. Therefore, for EVERY M, choosing nN>=M supplies an honest polynomial G_N with bracket one modulo q^M, simultaneously on both components and on the full nonreduced q^M quotient. This is not just a pointwise or radical statement.

Nevertheless there is no polynomial G with {q,G}=1, by 01. In the q-adic completion, the coefficients define

    B_infinity=(1-(1+4q^n r)^(-1/2))/q^n,
    G_infinity=(w-1/2)B_infinity,

with no actual negative q-powers after expansion. It satisfies the completed-ring equation, but has unbounded r-degree and is not in B_n.

Consequently no finite-order two-component or q-adic compatibility obstruction can rule out even F=q. Any universal argument of this type must prove genuine finite termination or algebraic descent, not merely inspect arbitrarily high but finite jets.

## 3. Actual two-plane atlas

Let L_e={q=0,w=e}. There are explicit isomorphisms

    U_0=S_n\L_1 ~= A2_(q,v_0),
    w=q^n v_0, r=q^n v_0^2-v_0;

    U_1=S_n\L_0 ~= A2_(q,v_1),
    w=1+q^n v_1, r=v_1+q^n v_1^2.

The inverses are v_0=w/q^n=r/(w-1) on the respective principal opens, and v_1=(w-1)/q^n=r/w. Each chart has {q,v_e}=1. On the actual overlap q!=0,

    v_1=v_0-q^(-n).                              (C3)

Thus B_n is the intersection of the two polynomial chart rings inside C(q,v_0), with the displayed transition; the charts are not being identified as the same native plane.

For F=q, any local polynomial mate is v_e+h_e(q), with h_e in C[q]. A single global G would require h_1-h_0=q^(-n), impossible for polynomials. This independently reconstructs the fixed-q obstruction using the specific overlap, not Makar-Limanov or a finiteness slogan.

## 4. Handoff to P1/P2

The obstruction exposed here is the inability to glue polynomial Darboux primitives across a nonzero negative-power transition, even though every finite q-adic thickening is compatible. The halfspace theorem in 05 makes this obstruction unbounded in large classes of F, including arbitrary F in C[q,w], without restricting the mate.

For the original Keller problem, using this invariant requires producing an actual two-chart extension with exactly this regularity and transition. No theorem here says that an arbitrary counterexample has that extension. Formal jets do not establish it, as (C2) demonstrates constructively. The remaining mixed-weight global extension/normalization problem is not declared solved.
