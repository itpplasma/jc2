# R8-3 handoff: the full residual determines the lift from T in both strata

AUTHOR PROOF, not independently reviewed. Overall R8-3 target OPEN. Consumer: R7 global-divisor/connection, R8 mixed-full-residual, and controller. Do not promote without independent review.

Exact target hypotheses: characteristic zero, FULL corrected normalized GGV scalar equation, c=0, b!=0, q monic degree d>=4, q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0, deg A=2d. Both leading roots, both m strata, q_2=0 and repeated contacts retained. The infinity uniqueness theorem is stronger: d>=2 and b=0 allowed.

Delivery branch: `worker/r8-mixed-full-residual-gpt-5-6-sol-20260916`.
Primary note: `../../r8-mixed-infinity-rigidity-gpt-5-6-sol-20260916.md`.
Checker: `../../check_r8_mixed_infinity_rigidity_astra.py`.
Checker commit: `b0548659d4fa6fb9f7ff9051de05faad0d2d4c11`.
Proof commit: `2d459063253d737ca669891477941be277f72ea3`.
Base main read: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.

Let `T=theta/y+O(y^-2)`, `3theta^2=d`, `r=1-2theta`. Define Omega by `L_T Omega=0`, `Omega=(1/(4r))y^(2d)(1+O(y^-1))`, and W by `W^2=4(1-2yT)Omega`, `W=y^d(1+O(y^-1))`. Every full normalized monic polynomial lift has

    m=-(theta/r)[y^0]_infty W,
    q=(strictly positive part of W)+m.

With `Aflat=(q^2-2mq)/(4R)`,

    b=(r/theta)[y^0]_infty(L_T Aflat+(3/2)mqT).

Thus q,m,b and polynomial A descend to the coefficient field K of T in BOTH m strata. This discharges the m!=0 T-only field-descent gap explicitly named in the R7 global-connection note, at AUTHOR PROOF scope. No q_2 inversion occurs.

For `T=N/(H^2S)`, the contact algebra must satisfy, in BOTH strata,

    -2b S/(3N)=(q/H)^2 mod H,
    (-2b/3)^deg(H) Res(H,S)/Res(H,N) in K^{*2}.

Nilpotent directions of K[y]/(H) are retained. The full fixed-T decision still requires marked derivative, polynomiality, and the whole original square residual; uniqueness is not emptiness of the T-parameter space.

Calibration: both rational degree-48 profiles beta=-1 and beta=1/3 fail the exact decoded q'(0)=0 test. The genuine d=3,m!=0,q_2=0,b=0 family is recovered and survives. Long-prefix CRT controls remain non-solutions.

Verification: standalone checker gives 167 PASS, 0 FAIL under the 55-second cap. High ORIGINAL-square rows are independently eliminated without using the Omega/W decoder.

FIRST GAP: prove rejection of every admissible rational T with unbounded mixed pole mass. No R8-3, (Res_j), B16 or JC2 closure is claimed.
