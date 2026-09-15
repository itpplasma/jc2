# R7 handoff: residual ramification polynomial G

Branch: `worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915`.
Mathematical commit: `2a2fbc72eb89bb6ae3ec7b462473566033479a29`.
Status: **AUTHOR PROOF, unreviewed**. Full mixed sector remains **OPEN**.

Consumer lanes: mixed-origin rows; residual-ideal finite-colength / Hilbert /
Groebner / apolarity; H10 finite systems; corrected B16 contract.

Exact scope: FULL normalized scalar GGV solution over C with
`m=0,c=[y^2]A=0,b!=0,d>=3`, arbitrary complex roots and multiplicities.
Write `q=y^k H J`, `P=H^2 S`, `T=N/P`, `ell=2h+s`, and

    QJ=2y(N'P-NP')+NP+2yN^2.

On the double cover `y=x^2`, the odd map

    Z=D(x^2)/(2xN(x^2)), D=P-2yN,

has `deg Z=2ell` and critical Wronskian exactly `-2 QJ(x^2)`.
Its ramification divisor is the exact marked contribution

    (4k-4)[0] + sum_noncontacts sum_(x^2=beta)(2f_beta-1)[x]

plus the pullback of one effective divisor on the y-line. Equivalently there
is a unique monic polynomial `G` with

    QJ=theta(2theta-1) y^(2k-2) J^2/rad(J) * G,
    gcd(G,yHJ)=1,
    deg G=Delta=6h+2s-2d+u+1 >=0.

Thus the already reviewed R6 bound `2d<=6h+2s+u+1` is precisely
`deg G>=0`; the new content is the exact effective residual divisor, not the
numerical inequality.

The FULL differential residual gives an additional root-free split. Set

    G_pole=gcd(G,N), G_fin=G/G_pole,
    K_T=2P^2 q' + q N(P-6yN).

Then every full solution satisfies

    G_pole | gcd(N,N',q'),
    G_fin  | K_T.

In particular, if `N` is squarefree then `G | K_T`. No squarefreeness or
reality assumption is present in the theorem.

This supersedes configuration-by-configuration bookkeeping of the slack in
the R6 pole-mass bound: all slack is exactly `div(G)`. It does NOT supersede
the reviewed two-location theorem or prove `G=1`.

Suggested consumers:
1. finite-colength lane: treat coefficients of G as the residual defect module
   and combine the two divisibilities with the existing homogeneous rows;
2. H10: branch first on `Delta=0`, then squarefree-N (`G|K_T`), then the
   repeated-N divisor `G_pole|q'`;
3. mixed-origin lane: combine origin rows with the critical factorization of
   `QJ` instead of separate root moments.

Exact next target: exclude nonconstant G, then decide the equality stratum
`G=1`. Note/checker:
`r7-ggv-ramification-defect-gpt-6-astra-pro-20260915.md`,
`check_r7_ggv_ramification_defect.py`.
