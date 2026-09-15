# R8-3: full-residual congruences in the saturated v=3 next-pole family

**Status:** AUTHOR PROOF, not independently reviewed. This continues `r8-mixed-next-pole-band-gpt-5-6-sol-20260916.md`; the terminal mixed-sector exclusion remains OPEN.

Retain all notation and hypotheses of that note and specialize to `v=3`. Thus

    s=2k-2, d=3k+2, theta^2=k+2/3,
    N=y^s M, M=gamma+theta y,
    H=y-1, P=H^2 S,
    K as in (7), lambda=lc(K)=theta(2theta-1),
    V=K/lambda,

and `S,V` are squarefree and coprime. Put `M1=gamma+theta`. The previous theorem gives

    K(1)=2 delta M1,
    S(1)=M1/delta,
    delta != 0, M1 != 0, lambda != 0.              (1)

This note imports the exact local leading coefficients of the FULL equation from R6 Theorem 3; it does not infer them from principal parts alone.

## 1. The contact determines b

At the simple contact `y=1`, the reviewed contact square relation is

    -2b/(3 delta)=q'(1)^2.                            (2)

Because `q=y^k H S V`, (1) gives

    q'(1)=S(1)V(1)
          =(M1/delta)(K(1)/lambda)
          =2 M1^2/lambda.

Hence

    b=-6 delta M1^4/lambda^2.                        (3)

In particular no independent source parameter remains in this family once `theta,gamma,delta` are fixed.

## 2. Every simple-A root lies on one explicit polynomial

Let `alpha` be any root of S. In the saturated v=3 family it is a simple q-root and not a V-root. From

    J_T=W/P^2=y^s K/(H^4 S)

its residue is

    Res_alpha J_T=alpha^s K(alpha)/(H(alpha)^4 S'(alpha)). (4)

The exact R6 simple-A leading coefficient for q-multiplicity one is

    Res_alpha J_T=-3 alpha q'(alpha)^2/b.             (5)

Now

    q'(alpha)=alpha^k H(alpha)S'(alpha)K(alpha)/lambda,

and the divisor equation `H^2S'+LS=N` gives at `S(alpha)=0`

    H(alpha)^2 S'(alpha)=N(alpha)=alpha^s M(alpha).    (6)

Equations (4)-(6), with all cancelled factors nonzero by the saturated squarefree/coprime hypotheses, give

    b lambda^2+3 alpha^(3s+3) M(alpha)^3 K(alpha)=0.

Using (3), every S-root is therefore a root of

    Phi(y)=y^(3s+3) M(y)^3 K(y)-2 delta M1^4.          (7)

Since S is squarefree,

    S | Phi.                                           (8)

This is ideal divisibility, not a statement only about distinct generic roots. It retains arbitrary complex S-roots.

## 3. The three regular roots satisfy a second exact congruence

Let `beta` be a root of V, equivalently of K. Since V is squarefree, so is K. The exact R6 regular-noncontact leading coefficient for multiplicity one is

    [y-beta] J_T=-R(beta)q'(beta)^2/(2b beta).          (9)

Here

    [y-beta] J_T=beta^s K'(beta)/(H(beta)^4S(beta)),
    R=D/P,
    q'(beta)=beta^k H(beta)S(beta)K'(beta)/lambda,
    D=P-2yN.

Cancelling the nonzero factors in (9) yields

    beta D(beta)H(beta)^4S(beta)^2K'(beta)
       +2b lambda^2=0.

Use (3). Since K is squarefree, the three rootwise identities are equivalent to

    K | y D H^4 S^2 K' - 12 delta M1^4.                (10)

Thus (8) and (10) are simultaneous global polynomial consequences of the FULL residual in addition to the divisor equation, the contact equation, and `V=K/lambda`.

## 4. Exact finite presentation now available

A hypothetical v=3 solution is therefore forced to satisfy all of

    H^2S'+[(theta-s)H+delta]S = y^s(gamma+theta y),    (11)
    theta^2=k+2/3,                                    (12)
    delta=(gamma+theta)(2k-theta)
      /[2(gamma(3k-1)+theta(3k+1))],                  (13)
    S | y^(3s+3)(gamma+theta y)^3 K-2delta(gamma+theta)^4, (14)
    K | y(P-2yN)H^4S^2K'-12delta(gamma+theta)^4,       (15)

with all units stated above and `S` monic squarefree of degree `s=2k-2`.

Equations (14)-(15) are new constraints not present in the coarse cubic-defect theorem. They are promising elimination targets because K has fixed degree three even as k grows. No claim is made here that either divisibility alone is contradictory.

The companion checker `check_r8_mixed_v3_local_congruences_gpt_5_6_sol.py` replays the algebraic reductions of the imported local coefficients. Its first implementation exposed a structural-substitution bug and was immediately repaired; commit `8d5bd4b9884761a746151c4975eb218b48e48a97` replays **9 PASS, 0 FAIL**. No theorem depends on the failed implementation.

## First gap

Use the fixed-degree congruence (15), together with recurrence (11), to eliminate `S mod K` uniformly in k, or use (14) to prove that no monic squarefree polynomial solution of (11) can occur. The lower v=0,1,2 families remain separate after this saturated top-family attack.
