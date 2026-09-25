# The embedded source intersection and its two boundary restrictions

25 September 2026. **AUTHOR-PROOF; independent review pending.** For the specified
two-chart carrier, the embedded source ring is characterized exactly by two explicit
divisorial valuation tests. More decisively for the seven m=9 marks, the restriction map
from this source intersection onto the two boundary coordinate rings is surjective:
every pair of polynomial boundary maps, including the reviewed degree-two/three adapters,
is realized by some original source-polynomial pair. This removes a boundary-value-only
source-polynomial obstruction. The constructed pair is not asserted to satisfy the exact
Jacobian equation or the full normalizer contracts.

## Claim and scope

Use the reviewed carrier
\[
t=xy,\qquad D=x^3y^2=1+ts,\qquad
x=D/t^2,\quad y=t^3/D,
\]
and its two chart rings
\[
A_i=\mathbb C[t,w_i,D_i^{-1}],\quad
D_0=1+t^2w_0,\quad D_1=1+t+t^2w_1,
\]
with \(A=A_0\cap A_1=\mathbb C[t,s,r,D^{-1}]\), \(tr=s(s-1)\), as in the
reviewed common-ring packet. Let \(S=\mathbb C[x,y]\subset K=\mathbb C(x,y)\), and put
\[
B=A\cap S.
\]
Everything below concerns only the stated chart pair. In particular, it does not assert
that these charts exhaust the full normalizer.

## Exact valuation description

For \(F\in S\), let
\[
\nu_i(F)=\operatorname{ord}_{t=0}
 F\!\left(D_i/t^2,t^3/D_i\right)\in\mathbb Z\cup\{+\infty\},
\]
where the order is taken in \(\mathbb C(w_i)((t))\), and \(D_i\) is the displayed
polynomial in \((t,w_i)\). Then
\[
\boxed{B=\{F\in\mathbb C[x,y]:\nu_0(F)\ge0\text{ and }\nu_1(F)\ge0\}.} \tag{1}
\]
These are the orders along the two divisors \(M_i=(t=0)\), computed after the actual
source substitutions. To prove (1), each chart pullback of a source polynomial lies in
\(\mathbb C[t,t^{-1},w_i,D_i^{-1}]\). Since \(D_i\equiv1\pmod t\), it is regular in
\(A_i\) exactly when its \(t\)-order is nonnegative: after clearing a power of \(D_i\),
this is precisely divisibility of the numerator by every negative power of \(t\). Now
use \(A=A_0\cap A_1\).

Here is a coefficient-level form of the test, which accounts explicitly for cancellations.
The exponent change is the integer matrix
\(\begin{pmatrix}-2&3\\1&-1\end{pmatrix}\), whose determinant is \(-1\), so it
is a bijection of exponent lattices:
\[
x^iy^j=t^mD^k,\quad m=3j-2i,\quad k=i-j,
\qquad t^mD^k=x^{m+3k}y^{m+2k}.
\]
Thus write the unique finite Laurent expression, with each coefficient a Laurent
polynomial \(P_m\in\mathbb C[D,D^{-1}]\) (the powers of \(D\) can be negative):
\[
F=\sum_m t^mP_m(D),\qquad
P_m(D)=\sum_{k:\,m+3k\ge0,\,m+2k\ge0}a_{m,k}D^k.
\]
Expand formally at \(D=1\): \(P_m(1+z)=\sum_{a\ge0}c_{m,a}z^a\). This series can
be infinite when \(P_m\) has negative powers of \(D\). On chart zero,
\[
F=\sum_{m,a}c_{m,a}t^{m+2a}w_0^a,
\qquad \nu_0(F)=\min_{c_{m,a}\ne0}(m+2a).
\]
On chart one set \(u=1+tw_1\), so \(D_1=1+tu\), and define
\[
H_n(u)=\sum_a c_{n-a,a}u^a=\sum_{b\ge0}h_{n,b}(u-1)^b.
\]
Then \(F=\sum_n t^nH_n(1+tw_1)\), and the distinct monomials \(t^{n+b}w_1^b\)
give
\[
\nu_1(F)=\min_{h_{n,b}\ne0}(n+b).
\]
Consequently the second test in (1) is equivalently
\(\operatorname{ord}_{u=1}H_n\ge -n\) for every \(n<0\). For \(F=0\), both minima
are \(+\infty\).

For \(F\in B\), its induced boundary restrictions are therefore
\[
\rho_0(F)=\sum_{a\ge0}c_{-2a,a}w_0^a,\qquad
\rho_1(F)=H_0(1)+\sum_{n<0}h_{n,-n}w_1^{-n}. \tag{2}
\]
The second formula uses the divisibility just proved: when \(n<0\), the first possible
term of \(H_n(1+tw_1)\) is \(h_{n,-n}t^{-n}w_1^{-n}\), which contributes to the
boundary after multiplication by \(t^n\).

## Surjectivity onto both boundary charts

Put \(t=xy\) and \(D=x^3y^2\). The following elements are original source polynomials:
\[
\begin{aligned}
e_1&=\frac{D(D-1)}t=x^5y^3-x^2y,\\
a&=\frac{D(D-1)}{t^2}-\frac{D^2(D-1)^2}{t^3}
 =x^4y^2-x-x^9y^5+2x^6y^3-x^3y,\\
b&=-\frac{D^2(D-1)^2}{t^3}+\frac{D^2(D-1)^3}{t^4}
 =-x^9y^5+2x^6y^3-x^3y+x^{11}y^6-3x^8y^4+3x^5y^2-x^2.
\end{aligned} \tag{3}
\]
The displayed Laurent forms are polynomials because each term \(t^mD^k\) in their
expansions has source exponents \((m+3k,m+2k)\ge(0,0)\). For their chart restrictions,
write \(h=1+tw_1\) on \(U_1\), so \(D_1=1+th\) and \(D_1-1=th\). Direct substitution
gives
\[
\begin{array}{c|cc}
 & U_0 & U_1\\ \hline
e_1 & tD_0w_0 & D_1h\\
a & D_0w_0-tD_0^2w_0^2 & -D_1h(w_1+h^2)\\
b & -tD_0^2w_0^2+t^2D_0^2w_0^3 & D_1^2h^2w_1
\end{array}
\]
and hence
\[
\begin{array}{c|cc}
 & M_0 & M_1\\ \hline
e_1&0&1\\
a&w_0&-1-w_1\\
b&0&w_1
\end{array} \tag{4}
\]
In particular all three lie in both \(A_i\), hence in \(B\). Set
\[
e_0=1-e_1,\qquad u_0=a+b+e_1,\qquad u_1=b.
\]
Their boundary pairs are \(e_0=(1,0)\), \(e_1=(0,1)\),
\(u_0=(w_0,0)\), and \(u_1=(0,w_1)\). For any \(p_0,p_1\in\mathbb C[z]\),
\[
F=p_0(u_0)-p_0(0)e_1+p_1(u_1)-p_1(0)e_0\in B
\]
has restrictions \((\rho_0(F),\rho_1(F))=(p_0(w_0),p_1(w_1))\). Thus
\[
\boxed{\rho:B\longrightarrow\mathbb C[w_0]\times\mathbb C[w_1]\text{ is onto}.} \tag{5}
\]

## Consequence for the seven m=9 marks

The reviewed common-ring packet gives the full boundary maps
\(\gamma_i(w_i)=(p_i(w_i),q_i(w_i))\) in the original output coordinates, after its
specified affine target and parameter changes. Apply (5) independently to \(p_0,p_1\)
and to \(q_0,q_1\). It produces \(P,Q\in\mathbb C[x,y]\) whose restrictions to both
marked divisors are exactly \(\gamma_0,\gamma_1\). Therefore these original polynomial
functions realize all seven listed root values with their stated boundary multiplicities;
no obstruction can use only the two boundary restrictions, even with source-polynomial
membership imposed.

This consequence is limited to boundary data. The constructed \((P,Q)\) is not shown to
satisfy \(dP\wedge dQ=dx\wedge dy\), to give the exact source Jacobian away from
\(M_0\cup M_1\), or to induce the cited finite normalizer. It does not decide whether
the exact Keller equation imposes a further constraint on \(B\), does not identify the
seven retained primes globally, and gives no m=9 or unrestricted JC2 exclusion.

**First remaining gap:** combine (1) with the exact common-field Jacobian equation and
the complete retained/missing/exceptional divisor ledger. The source-polynomial
intersection alone has enough boundary freedom to realize the seven adapters.
