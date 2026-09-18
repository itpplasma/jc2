# R24/R27 packet 08 — all-face saturation and exact critical algebra

18 September 2026. **AUTHOR-PROOF.** JC2 OPEN.

Let f in C[z] be monic squarefree of degree d>=1 with f(0)!=0, choose k>d, r>=2, lambda!=0, and set
H=y^k f(x^2 y), P=H^r+lambda x.
Then u=2d, v=k+d>u and Delta=2k.

For every finite N, the packet-07 local inverse construction can be performed at every root alpha of f. Polynomial Hermite idempotents E_alpha(z), congruent to delta_(alpha,beta) modulo (z-beta)^(N+2), assemble the local primitives into one original-plane polynomial. Adding the finite common-power truncation
S_(s,L)=sum_(a=0)^L binom(s/r,a)(lambda x)^a H^(s-ra), L=Delta(N+2)-1,
with sufficiently large s coprime to r, restores a literal common leading face H^s without changing the required terminal rows. Therefore one literal native Q can match all terminal Keller rows below Delta(N+2)-2 simultaneously at every face root, while retaining nonzero leakage.

These arbitrarily deep finite jets still cannot be exact Keller pairs for this source family. Put F(z)=z^k f(z), G(z)=k f(z)+z f'(z), D=2kr+1. Direct original-plane differentiation gives
C[x,y]/(P_x,P_y) ~= C[z,X]/(G(z), lambda X^D-2kr F(z)^r).
Because gcd(G,zf)=1, F is a unit modulo G and the quotient is a nonzero finite algebra of dimension d(2kr+1). For every polynomial Q, [J(P,Q)]=0 in this algebra, while a nonzero constant remains nonzero. Hence this entire explicit source family has no polynomial Keller mate of any degree.

The obstruction lies on G(z)=0, disjoint from the face-root locus f(z)=0. This explains why arbitrarily deep simultaneous face calculations need not see the global obstruction. No claim is made that arbitrary leaking RNS sources have such affine critical points.
