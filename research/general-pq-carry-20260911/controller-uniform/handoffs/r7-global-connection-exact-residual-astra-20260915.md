# R7 global-connection handoff: exact T-only residual criterion

Branch: `worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915`.
Mathematical commit: `7f7e834346aa8a93249cde6f82b5fe2c82b728d0`.
Status: **AUTHOR PROOF, unreviewed**. Arbitrary mixed sector remains **OPEN**.

Consumer lanes: R7 mixed-origin rows; finite-colength / Hilbert / Groebner;
corrected B16 contract; rational-profile and CRT workers.

Exact hypotheses: corrected normalized scalar GGV system over C with
`c=[y^2]A=0`, `b!=0`, `d>=3`, monic `q`, `deg A=2d`,
`q(0)=m`, `q'(0)=0`, `A(0)=-m^2/4`, `A'(0)=b`. Both `m` strata,
both leading roots, arbitrary complex root locations and multiplicities.

Let `T` be the reviewed rational function, `R=1-2yT`,
`J_T=2yT'+T+2yT^2`, and let the unique monic formal horizontal half-section
satisfy

    U'/U = 3yT^2 + R'/(2R),
    U = y^d + ... + u_1 y + u_0 + O(y^-1).

The theorem proves, without root factorization,

    z_T = [U]_(positive powers),
    m_T = -theta*u_0/(1-2theta),
    q_T = z_T + m_T.

Thus the marked equation `q'(0)=0` is exactly `u_1=0` and `T` determines
`q,m` in both strata. Define

    Astar=(q_T^2-2m_T q_T)/(4R),
    Psi_T=(partial_y-6yT^2)Astar+(3/2)m_T q_T T,
    beta_T=-R^2 Psi_T/(y J_T).

Then a normalized full `c=0,b!=0` lift exists **iff**

    u_1=0,    d(beta_T)=0,    beta_T!=0.

When it exists it is unique, `b=beta_T`, and

    A=(q_T^2-2m_T q_T+4 beta_T y)/(4R).

The converse proves polynomiality of `A` from the differential equation;
there is no separate square/polynomiality hypothesis. For `T=N/P`, the
condition has a finite root-free polynomial form `Xi+4 b_T y P QJ=0`, with
repeated poles retained and no discriminant saturation.

Hostile controls: the reviewed d=48 and d=243 CRT profiles have canonical
`u_1` nonzero modulo two good primes (92/69 and 661/56), so they admit no
full lift in either `m` stratum. This uses the full infinity rows, not local
principal parts or polynomiality alone. The b=0 family `q=y^3+m,A=-q^2/4`
survives with `beta_T=0`, so the nonzero-b condition is essential.

Supersedes: the earlier global-connection limitation that coefficient-field
descent was only proved at `m=0`, and the need to keep `q,m,A,b` as free lift
variables once `T` is fixed. It does **not** supersede the reviewed local
contact classifications, the small-profile exclusions, or the residual-ideal
route.

Exact next target for consumers: prove universally

    u_1=0 and d(beta_T)=0  ==>  beta_T=0,

or exhibit an actual nonzero point. Checker:
`research/general-pq-carry-20260911/check_r7_ggv_infinity_rigidity.py`,
114 PASS / 0 FAIL. Note:
`research/general-pq-carry-20260911/r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md`.
