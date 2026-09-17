# A two-parameter rectangular mate obstruction

Status: EXACT-COMPUTATION-SCOPED, independent mathematical review pending.

A polynomial linear functional on Jacobian coefficient rows excludes a whole parameter family without dividing by a parameter. This gives a test of whether the RNS row obstruction survives two interacting lower monomials.

**Claim.** For every c,d in C, the polynomial

    P=x^4*y^6+x+y+c*x*y+d*x^2*y^3

has no polynomial Q with deg_x Q<=6, deg_y Q<=9 and J(P,Q)=1. This includes c=d=1, the concrete four-lower-term pilot. The mate's northeast coefficient may vanish; the excluded space is therefore larger than its corresponding RNS sector.

**Proof certificate.** For a polynomial F, let [i,j]F denote its x^i*y^j coefficient. Define L(F) as the sum of these coefficients with the following weights; all unlisted weights are zero.

| (i,j) | weight |
|---|---|
| (0,0) | 1 |
| (3,6) | -1/4 |
| (4,5) | -1/6 |
| (5,9) | d/8 |
| (6,8) | d/12 |
| (6,11) | c/8 |
| (6,12) | 7/40 |
| (7,10) | -c/24 |
| (7,12) | -d^2/16 |
| (8,10) | 1/12 |
| (8,11) | -d^2/24 |
| (8,14) | -7cd/48 |
| (9,13) | cd/16 |

For each of the 70 basis monomials Q=x^k*y^l, 0<=k<=6 and 0<=l<=9, expand

    J(P,Q)=sum_(a,b) p_ab*(a*l-b*k)*x^(a+k-1)*y^(b+l-1).

Substitution of the displayed weights gives L(J(P,Q))=0 identically in Q[c,d]. Terms with zero determinant vanish before any negative exponent is introduced. Linearity proves the identity for every Q in the rectangle. But L(1)=1, so J(P,Q)=1 would imply 0=1. This is an equality certificate over C, not a positivity argument. Every denominator is a fixed nonzero integer, so zero and exceptional values of c,d are retained.

`check_pilot.py` reconstructs P and differentiates each monomial independently in SymPy, verifies all 70 identities over Q[c,d], and rejects a certificate with the (3,6) row deleted. It reads the explicit weights from `pilot-certificate.json`, not from the matrix generator. Singular's Q[c,d] syzygy/lift calculation produced the weights; input and transcript digests are recorded in that JSON. The weights and native identity checks alone suffice to replay the proof.

**Remaining gap.** The conclusion has a fixed mate rectangle and fixed P family. No polynomial dual for arbitrary RNS support, bound for unrestricted mate degree, or arbitrary-parameter RNS exclusion follows. The all-support theorem and unrestricted JC2 remain OPEN.

**Run contract.** The next bounded experiment consists of the 15 pairs of extra monomials drawn from xy, x^2*y^3, x^3*y^2, xy^4, x^4*y^5, x^3*y^6, with this same leading P and full Q rectangle. Case 0 is the certificate above. Each Singular run is capped at 300 seconds; a verified polynomial dual is success only for that family. A nonunit source ideal, timeout, or verifier failure is retained and is not an exclusion. No degree escalation is automatic. Results must be inspected for a recurring identity before further runs are chosen.
