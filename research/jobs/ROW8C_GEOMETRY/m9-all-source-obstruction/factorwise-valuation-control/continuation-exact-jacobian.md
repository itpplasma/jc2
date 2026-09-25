# Exact-J squarefreeness and the signed factor ledger

**Result:** under the exact Keller identity, the polynomial
\[
G(P,Q)=Q^2-P(P+1)^2
\]
is squarefree in the original source ring \(\mathbb C[x,y]\). With the two
fixed m=9 boundary maps, its irreducible factors therefore satisfy an
*unweighted* two-column signed valuation balance. This is stronger than the
source-membership-only weighted sum ledger, but it does not force any one
factor to have nonnegative valuation.

## Claim and source

Use one unchanged source pair \(P,Q\in\mathbb C[x,y]\) with
\(dP\wedge dQ=\lambda\,dx\wedge dy\), where \(\lambda\in\mathbb C^*\).
The frozen output normalization has \(\lambda=1\); allowing any nonzero
constant also covers an invertible affine target change. For the literal m=9 carrier, retain
\[
t=xy,\quad D=x^3y^2,\quad
x=D_i/t^2,\quad y=t^3/D_i,
\]
where \(D_0=1+t^2w_0\) and \(D_1=1+t+t^2w_1\). Let
\(\nu_i(F)=\operatorname{ord}_{t=0}F(D_i/t^2,t^3/D_i)\), so these are
signed orders in the unchanged source field \(\mathbb C(x,y)\), at the two
actual chart divisors \(M_i=(t=0)\).

The frozen boundary maps are
\[
(P,Q)|_{M_0}=(w_0^2,w_0^3-3w_0/4),\qquad
(P,Q)|_{M_1}=(w_1^2+1,w_1^3+3w_1/4).
\]
In particular, direct substitution gives
\[
G|_{M_0}=-\tfrac7{16}w_0^2(8w_0^2+1),\qquad
G|_{M_1}=-\tfrac1{16}(56w_1^4+119w_1^2+64),
\]
both nonzero. Hence \(\nu_0(G)=\nu_1(G)=0\).

## Exact-J factor constraint

First, no nonconstant polynomial divides both \(P\) and \(Q\): if \(h\)
divided both, then writing \(P=hA,Q=hB\) would make
\(dP\wedge dQ\) divisible by \(h\), contradicting its being a unit.
The same argument applies to \(P+1,Q\), since \(d(P+1)=dP\).

Now suppose an irreducible \(h\in\mathbb C[x,y]\) occurs in \(G(P,Q)\)
with multiplicity \(m\ge2\). The differential identity
\[
dG(P,Q)\wedge dP
 =2Q\,dQ\wedge dP
 =-2\lambda Q\,dx\wedge dy
\]
shows that \(h^{m-1}\) divides \(Q\): differentiating a multiple of
\(h^m\) leaves the factor \(h^{m-1}\). In particular \(h\mid Q\).
Since \(h\mid G(P,Q)\), the defining equation then implies
\(h\mid P(P+1)^2\), so irreducibility gives \(h\mid P\) or
\(h\mid P+1\). Either case contradicts the preceding unit-Jacobian
argument. Thus every irreducible factor of \(G(P,Q)\) has multiplicity one.

Factor in the original source ring:
\[
G(P,Q)=c\prod_{j=1}^N h_j,
\]
where \(c\in\mathbb C^*\) and the \(h_j\) are pairwise nonassociate
irreducibles. Additivity of the two chart valuations and the nonzero boundary
restrictions give the exact signed balance
\[
\boxed{\sum_{j=1}^N\nu_0(h_j)=0,\qquad
       \sum_{j=1}^N\nu_1(h_j)=0.}
\]
The sums are unweighted because the exact nonzero Jacobian has just proved
squarefreeness. Thus any negative entry must be balanced by positive entries
in that same column, but the argument supplies no sign for an individual
\((\nu_0(h_j),\nu_1(h_j))\).

## Scope

The original-source carrier is \(\mathbb C[x,y]\) with the two specified
boundary valuations and one unchanged exact-J pair. The new information
beyond the closest hostile control is that its repeated source factor (in
particular its factor \(x\) of multiplicity two) cannot occur for an exact
Keller pair. This does not prohibit a squarefree factor from having a
negative valuation, and it does not construct or exclude a pair realizing
any prescribed signed factor pattern. The m=9 grouping of actual normalizer
primes, the full divisor ledger, and the m=9 and JC2 conclusions remain open.
