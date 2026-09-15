# R7 critical-orbit budget handoff

Branch: worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.
Theorem/checker commit: 81bdb7d058658b8d134a394f529277a5cb172194.
Status: AUTHOR PROOF, unreviewed, explicitly using Epstein arXiv:math/9902158v1,
Theorem 1. Not an arbitrary-sector proof or a promotion of B16.

## Exact hypotheses and statement

FULL normalized scalar GGV solution over C, m=c=0,b!=0,d>=3,
q=y^k HJ, k>=2. Contacts H have full multiplicities, J contains every
noncontact, S is its squarefree simple-A subfactor. Set h=deg H,
t=deg rad H,u=deg rad J,s=deg S. Retain both leading signs theta^2=d/3.
Use the existing exact residual ramification polynomial G, of degree
Delta=6h+2s-2d+u+1, in Q_J=theta(2theta-1)y^(2k-2)J^2/(rad J)G.
Let v count regular J-roots with N=0, g=deg rad(G/gcd(G,N)),
a_bad count contact alpha with Re(e_alpha-Res_alpha T)<=0, and
epsilon=1 for theta<0, zero otherwise. Then

    2h-t+a_bad+epsilon <= u-s-v+g,
    2d <= 4h+s+2u+t+1-a_bad-epsilon-v.

The associated DYNAMICAL map is f=-Z=x-1/(2xT(x^2)). Contacts become
parabolic fixed points with 2e-1 petals. Simple-A critical fixed points
and all critical poles have finite orbits and cannot supply infinite
critical tails. Theorem 1 of Epstein provides the global nondegeneracy.

## Uniform exclusion consumer

For q=y^2 H(y)(y-beta)^j, H squarefree of degree n>=1, H(0)!=0,
beta H(beta)!=0, every H-root contact and beta simple-A:

    theta>0: j>floor(3n/2) is impossible;
    theta<0: j>floor((3n-1)/2) is impossible.

For n>=2 the range floor(3n/2)<j<=2n passed the earlier R6 and elementary
root budgets. Number of locations n+1 is unbounded. Also G=1 is impossible
when every noncontact is simple-A or a zero of T.

Consumers: R8 mixed-full-residual; R7 finite-colength/Hilbert; H10 residual
support. Supersedes only the assumption that Riemann-Hurwitz's degree
budget exhausts global constraints. It does not supersede exact T-only
reconstruction, the R6 bounds, or the requirement of the full residual.
Do not transfer the m=0 ramification dictionary to m!=0.

Files: r7-ggv-critical-orbit-budget-gpt-6-astra-pro-20260915.md and
check_r7_ggv_critical_orbit_budget.py in the parent research directory.
114 PASS, 0 FAIL, 1.575 seconds. Plain-text blobs checked against local
Git hashes. No repository-wide gate or independent review claimed.
