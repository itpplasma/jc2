# R9-08 failed novelty test: the contact-connection quotient is exactly C1's W

Status: AUTHOR IDENTIFICATION / NO NEW EXCLUSION. This records the requested adversarial check before the quotient is used downstream.

The reviewed reconstruction note `r3-resj-uniform-astra-c1-20260914.md`, section 3, uses

`q=y^k H J0`, `v=q/H`,
`P=H^2 S`,
`N=H^2S'-2HH'S+U_C1 S`,                                    (1)

with the exact congruence

`3y v^2 U_C1 +2by-3mq = H^2 W_C1`.                         (2)

The R9-08 connection checkpoint instead writes

`N=P'-S C`
` =H^2S'+2HH'S-SC`.                                        (3)

Comparing (1) and (3) gives the exact dictionary

`U_C1=4HH'-C`.                                               (4)

Our cleared contact congruence was

`3y v^2 C =12y v^2 HH'+2by-3mq  (mod H^2)`.                (5)

Using (4), the polynomial numerator proposed for division by H^2 is

`M_conn=3y v^2 C-12y v^2 HH'-2by+3mq`
`      =-[3y v^2 U_C1+2by-3mq]`
`      =-H^2 W_C1`.                                         (6)

Therefore

`M_conn/H^2 = -W_C1`.                                       (7)

No new factorization through `q'`, `N`, the residual ramification polynomial, or the square complement has been obtained by this quotient. Its degree and zero information are exactly those already present in the reviewed C1 finite polynomial system.

## What remains genuinely new in the R9 reformulation

The intrinsic identities

`S=gcd(P,P'-N)`, `P=H^2S`, `C=(P'-N)/S`,

remain useful because they reconstruct the C1 factorization from `(P,N)` without choosing roots, and the unified full equation

`A'-b=3T(A-q^2/4)`

remains a compact exact compatibility equation. But treating (5)'s quotient as a new residual constraint would duplicate C1 and violate the evidence contract.

## Persistence decision

**PIVOT TO FALLBACK B / canonical termination.** The quotient route has collapsed to an existing reviewed object. Next executable step: specialize the intrinsic degree-`2h-1` connection to `h=1`, derive the one-contact divisor equation and contact jet directly, and compare the resulting all-parameter compatibility with the R8 Laguerre families. The goal is a genuinely new uniform recurrence/resultant theorem; any equation already equal to `C0`, `O0`, `C3`, or an R6 local coefficient will be identified as such and not republished as progress.
