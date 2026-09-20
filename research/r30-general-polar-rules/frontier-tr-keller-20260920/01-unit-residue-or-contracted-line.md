# TR-Keller packet 01 — unit residue of x at a missing prime

20 September 2026. Author derivation only. Independent review required.
Does not prove TR-Keller or JC2. Companion to 00-unit-coordinate-missing-prime.md.

PARENT: 3, native endgame
CONSUMER: cut the v_q(x)=0 slice of the mixed-sign missing primes left by Claim A

## TERMINAL CLAIM

Keep the notation of packet 00. Let q be a missing prime of a Keller pair
with N>=2, v_q(y)<0, and v_q(x)=0. Write ξ for the image of x in κ(q).

**Claim B0 (proved below).** This situation cannot occur in either of:

1. ξ is not algebraic over C (equivalently: ξ is nonconstant in κ(q));
2. ξ=x0 in C^x and both P(x0,y), Q(x0,y) lie in C as polynomials in y.

**Claim B1 (open).** The remaining v_q(x)=0 slice: ξ=x0 in C^x and at least
one of P(x0,y), Q(x0,y) has positive y-degree, so a higher vanishing term
must cancel the unbounded slice at x=x0. Also the whole v_q(x)>0 mixed-sign
slice (the F_m shape), and both-polar places.

## Proof of Claim B0.1

Write P = sum_j P_j(x) y^j with P_j in C[T]. Then
v_q(P_j(x) y^j) = v_q(P_j(x)) + j v_q(y).

Since v_q(x)=0, x is a unit in S'_q. If P_j is not zero and P_j(ξ)!=0 in
κ(q), then P_j(x) is a unit and v_q(P_j(x))=0. If P_j(ξ)=0 and P_j!=0,
then ξ is a root of a univariate polynomial over C, hence algebraic over C.

Under B0.1, ξ is not algebraic over C. Therefore every nonzero P_j has
v_q(P_j(x))=0, and v_q(P_j(x) y^j) = j c with c=v_q(y)<0.
These valuations are pairwise distinct. No cancellation across different j.
Hence v_q(P) = c * deg_y P if P depends on y, and >=0 otherwise.
v_q(P)>=0 forces deg_y P=0, i.e. P in C[x]. The same holds for Q, or
deg_y Q=0.

Both in C[x] makes J=0. If P in C[x] and deg_y Q>=1, then J=P'(x) Q_y=κ.
A constant kappa forces P' constant and Q_y constant, so Q=λ y + f(x).
That pair is an automorphism, hence finite, hence has no missing prime.
Contradiction with q.

## Proof of Claim B0.2

Now ξ=x0 in C^x and P(x0,y), Q(x0,y) in C. As global polynomials,
P = P_0(x) + (x-x0) R(x,y), Q = Q_0(x) + (x-x0) S(x,y).
The line x=x0 maps to the point (P_0(x0), Q_0(x0)). An infinite affine line
in a fibre contradicts quasi-finiteness. Keller maps are etale, hence
quasi-finite (docs/proof.md, Theorem 1). Alternatively J is divisible by
x-x0 and cannot equal kappa.

## FIRST GAP

A missing Keller place with v_q(y)<0 must now be one of:
- v_q(x)=0, ξ=x0 in C^x, and P(x0,y) or Q(x0,y) of positive y-degree;
- v_q(x)>0 and v_q(y)<0 (F_m valuation shape), resonant by Claim A;
- both coordinates polar.

Those three classes are Claim B1 and are OPEN. Do not infer TR-Keller.

## EVIDENCE CLASS

AUTHOR-PROOF for Claim B0. OPEN for Claim B1 and TR-Keller.
NOT INDEPENDENT-PASS.
