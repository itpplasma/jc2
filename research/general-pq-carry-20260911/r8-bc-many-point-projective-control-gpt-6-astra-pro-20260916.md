# R8-4: reciprocal translation is not a normalization of the full source

**Hypotheses and scope.** Work over C in the m=0 stratum of the corrected
normalized GGV system, b*c!=0, deg q=d>=4, deg A=2d, q(0)=q'(0)=0,
A(0)=0, A'(0)=b, [y^2]A=c. Assume only E_4=E_5=0. Both leading roots
are retained because neither is needed. This is an **AUTHOR PROOF,
unreviewed**, of a failed-normalization obstruction, NOT a uniform
bc!=0 exclusion and NOT a statement about every change of GGV chart.

References: r8-bc-many-point-gpt-6-astra-pro-20260916.md and
r8-bc-many-point-higher-traces-gpt-6-astra-pro-20260916.md.

## 4.1. The tempting next step and its exact failure

The origin-row half-plane theorem cannot be upgraded by moving all inverse
roots into a half-plane. Such a move changes the differential equation.
Here is the obstruction through the first TWO residual origin rows.

Put N=2d-1 and D=A/y. The usual degree-weighted marked projective action is

    q_s(Y)=(1+sY)^d q(Y/(1+sY)),
    D_s(Y)=(1+sY)^N D(Y/(1+sY)), A_s(Y)=Y D_s(Y).           (4.1)

It sends z_i=-1/alpha_i to z_i+s when degrees are retained. It preserves
q_s(0)=q_s'(0)=A_s(0)=0, b_s=b, and u_s=u=[y^2]q. However c changes.
The argument below even allows a degree drop or loss of monicity; those
cannot rescue a failed origin row.

**Theorem 4.1 (AUTHOR PROOF).** No nonzero s sends a pair satisfying
E_4=E_5=0 to another pair satisfying these two rows under (4.1).
Nonzero weighted dilations after (4.1) do not change this conclusion.

Proof. Write A=by+cy^2+a3*y^3+a4*y^4+O(y^5). Direct binomial expansion gives

    c_s=c+Nb*s,
    a3_s=a3+(N-1)c*s+N(N-1)b*s^2/2,
    a4_s=a4+(N-2)a3*s+(N-1)(N-2)c*s^2/2
                         +N(N-1)(N-2)b*s^3/6.            (4.2)

Use the original-square row formulas

    E_4=-6b*a3-2c^2,
    E_5=-8c*a3-10b*a4-(3/2)b*u^2.

The transformed fourth row, on E_4=0, is exactly

    E_4(s)=-(5N-3)b*s*(2c+Nb*s).                          (4.3)

Since b,c are nonzero and N>=7, its only possible parameters are s=0
and s_*=-2c/(Nb). At the nonzero choice c_s=-c. Substitute s_* and

    a3=-c^2/(3b), a4=4c^3/(15b^2)-3u^2/20

into the fifth row. It is exactly

    E_5(s_*)=-4c^3*(14N^2-25N+10)/(3N^2*b).               (4.4)

The factor 14N^2-25N+10 is positive for every integer N>=2 (its value
at 2 is 16 and its derivative is positive thereafter). Thus (4.4) is
nonzero. This rules out s_* and proves the theorem. Weighted dilations
multiply rows by nonzero scalars, so cannot repair either failure. QED.

The theorem is checked from the ORIGINAL square after the transformed
jets, not by assuming (4.3) or (4.4). It divides only by the already
nonzero b,c and the fixed positive integer N; no leading root, m!=0
component or simple critical fiber is tacitly discarded.

## 4.2. Exact remaining issue

The half-plane and squared-half-plane exclusions are genuine geometric
consequences of the residual rows. Arbitrary complex configurations need
not lie in those regions. Equations (4.3)-(4.4) prevent using (4.1) to
manufacture that missing hypothesis. The unweighted derivative trace and
direct Mason identities are already blocked by the explicit controls in
the two R7 squarefree notes; they are not new failures claimed here.

What is still unsupplied is a consequence of the COMPLETE row system
that excludes the surrounding-origin configurations (m=0), or the general
complex squarefree/many-point configurations (m!=0). This note makes no
claim that one of the currently known origin moments supplies it.
