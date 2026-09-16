# R9-08 prediction: the v=1 residual quotient must divide K_T

Status: PREDICTION / exact target before elimination. No exclusion is claimed in this checkpoint.

In the m=0 one-contact next band with v=1, let

    q=y^k H S V,
    H=y-1,
    V=y-r,
    P=H^2S,
    N=y^s(gamma+theta y),
    s=2k-2,
    theta^2=k.

The full critical polynomial is

    Q_J=2y(N'P-NP')+NP+2yN^2.

The next-band divisor identity writes

    Q_J = theta(2theta-1) y^s S K_cub,

with K_cub cubic. The forced q-multiplicity divisor is V if r is a new regular q-root and V^2 if r repeats an S-root. Hence

    K_cub = lc(K_cub) V G_2       (new-root case),

or

    K_cub = lc(K_cub) V^2 G_1     (repeated-S case),

where G_2/G_1 is the unmarked residual ramification factor.

The nonzero zero of N is simple because N/y^s is linear. At a simple zero of N, the rational map pole is unramified, so Q_J has no residual G factor there. Equivalently the exact local full residual gives ord G=ord N-1=0. Therefore

    gcd(G_2,N)=1   or   gcd(G_1,N)=1.                    (1)

For a residual root alpha with N(alpha)!=0 and q(alpha)!=0, the exact full equation gives

    K_T(alpha)=0,

where

    K_T=2P^2 q' + q N(P-6yN).                            (2)

Thus the load-bearing new constraints are

    G_2 | K_T       in the new-root stratum,             (3a)
    G_1 | K_T       in the repeated-S stratum.           (3b)

These are consequences of the complete residual, not of the contact principal part or the first source coefficient.

## Root-free implementation target

In the new-root stratum, because K_cub=c V G_2 and gcd(V,G_2)=1, (3a) is equivalent to

    K_cub | V K_T.                                       (4)

In the repeated-S stratum one must retain multiplicity; a safe implementation is to divide K_cub by V^2 exactly and impose the resulting linear factor on K_T, rather than infer (4) without checking the V-order of K_T.

The prediction is that reducing (2) modulo the low-degree quotient after the Laguerre divisor equation will give a bounded-degree compatibility in delta and A/B, stronger than checkpoint 34's cubic/value pair.

## Falsifier

A full v=1 solution for which the quotient G_2 or G_1 fails (3) would falsify the local cancellation derivation and must be checked against the original residual. Conversely, a root of the contact/origin system that fails (3) is only a necessary-system artefact, not a full solution.

## Persistence decision

**FOLLOW THROUGH.** Compute K_T modulo the exact quotient with no roots numerically approximated. First do the new-root case and prove any bounded formula symbolically; then handle the repeated-S multiplicity separately. If the quotient condition is algebraically implied by checkpoint 34, record the collapse rather than double-count it.
