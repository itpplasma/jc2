# Fixed-q obstruction, without a mate-degree cap

Status: AUTHOR-PROOF; independent review pending. This is not an exclusion of arbitrary mixed F,G and not a JC2 proof.

Let n>=2 and B_n=C[q,w,r]/(w^2-w-q^n r), with the bracket specified in R14-X2. The monic relation gives the unique normal form A(q,r)+w B(q,r). The ring is a domain: its localization at q embeds in C[q,q^{-1},w], with r=w(w-1)/q^n, and the defining polynomial is irreducible.

## Theorem Q

There is no G in B_n such that {q,G}=1, for any n>=2. In fact the proof works for n>=1.

Write G=A+wB. Direct expansion and monic reduction give

    {q,G}=(-A_r+2q^n r B_r+q^n B)+w(2A_r+B_r).

Thus {q,G}=1 requires

    2A_r+B_r=0,
    (1+4q^n r)B_r+2q^n B=2.                       (Q1)

For B=sum_{k=0}^m b_k(q)r^k, with b_m nonzero, set b_{m+1}=0. The coefficient recurrence is

    (k+1)b_{k+1}+(4k+2)q^n b_k=2*[k=0].           (Q2)

If m>=1, the k=m equation forces (4m+2)q^n b_m=0, impossible in C[q]. If m=0, (Q1) becomes 2q^n b_0=2, impossible in C[q]. If B=0, (Q1) reads 0=2. These exhaust all finite r-degrees. QED.

The m=0 case must be treated separately: its right-hand side is nonzero. It is not legitimate to claim that the highest-coefficient equation has zero right-hand side in that case.

## Corollary Q-poly

There are no F in C[q], G in B_n with {F,G}=1.

Indeed {f(q),G}=f'(q){q,G}. If f' is zero, the bracket vanishes. If f' has a complex root a, evaluate the asserted identity at any point of S_n with q=a. Such a point always exists (take w=r=0); this gives 0=1. Hence f' is a nonzero constant c. Then {q,cG}=1 contradicts Theorem Q. QED.

## Formal solution and the exact termination obstruction

Let t=q^n. The recurrence gives

    b_1=2-2t b_0,
    b_{k+1}=-(4k+2)t b_k/(k+1)  (k>=1).

If b_1 is nonzero, all b_k for k>=1 are nonzero. If b_1=0, b_0=t^{-1}, which is not in C[q]. Thus the obstruction is a genuine infinite correction chain or a forbidden q-pole, not a finite-support computation.

## Provenance and scope

Startup main: 2918f53dd669cb0c0dabb99a2375e3bd8958d2f0.
R14-X2: a4a52d98d2058675f488e89827dcbbd79e2d388f, 04-native-poisson-producer.md. The bracket and normal form have been reconstructed directly above.
Only worker/r15-x1-poisson-counterexample-20260916 is written. This recurrence is committed before the pivot to mixed F and two-component compatibility.
