# d=2, r=1: complete same-array lower system

**Disposition: precise block.** The corrected full endpoint system and the
three lower Jacobian equations are now explicit on one unchanged pair. I do
not eliminate this system and have not found a compatible array with
\(\kappa\ne0\). This is a chart-level narrowing only.

Use \(s=x\), \(u=1/s\), \(c=s^3t+s\), hence
\(t=u^3c-u^2=u^2(uc-1)\). In the prescribed profile write
\[
 U=At^2+Et+F,\qquad H=Bt+C,\qquad P=U^2+H,
\]
where \(A,B\in\mathbb C(s)^*\), and all entries are derived from this one
\(P\): \(U=[\sqrt P]_+\), \(H=P-U^2\). For \(r=1=d/2\),
\([H^2/U]_+=D=B^2/A\), so
\[
 W=V+bU=U^3+\tfrac32UH+\tfrac38D+bU,
 \qquad Q=W+aP+c_0.
\]
Here \(a,b,c_0\in\mathbb C\); since \(P,1\) belong to both charts, the
actual pair has both-chart membership exactly when the combined \(P,W\) do.
No separate membership of \(U,H,V,D\) is imposed.

Define the complete source coefficient arrays by
\[
\begin{array}{ll}
p_4=A^2,&p_3=2AE,\\
p_2=E^2+2AF,&p_1=2EF+B,\quad p_0=F^2+C,
\end{array}\qquad P=\sum_{i=0}^4p_it^i,
\]
and
\[
\begin{array}{ll}
w_6=A^3,&w_5=3A^2E,\\
w_4=3A^2F+3AE^2,&w_3=E^3+6AEF+\tfrac32AB,\\
w_2=3E^2F+3AF^2+\tfrac32(AC+EB)+bA,&
w_1=3EF^2+\tfrac32(EC+FB)+bE,\\
w_0=F^3+\tfrac32FC+\tfrac38B^2/A+bF,
\end{array}\qquad W=\sum_{i=0}^6w_it^i.
\]
The first-chart tests are precisely \(p_i,w_i\in\mathbb C[s]\) for every
listed index, after the displayed combinations are formed.

The full second-chart tests, again after combination and substitution, are
that each expression below has no negative power of \(u\); arguments are
evaluated at \(s=1/u\):
\[
\begin{array}{ll}
P_4=u^{12}p_4,&P_3=u^9p_3-4u^{11}p_4,\\
P_2=u^6p_2-3u^8p_3+6u^{10}p_4,&
P_1=u^3p_1-2u^5p_2+3u^7p_3-4u^9p_4,\\
P_0=p_0-u^2p_1+u^4p_2-u^6p_3+u^8p_4,
\end{array}
\]
and
\[
\begin{array}{ll}
W_6=u^{18}w_6,&W_5=u^{15}w_5-6u^{17}w_6,\\
W_4=u^{12}w_4-5u^{14}w_5+15u^{16}w_6,&
W_3=u^9w_3-4u^{11}w_4+10u^{13}w_5-20u^{15}w_6,\\
W_2=u^6w_2-3u^8w_3+6u^{10}w_4-10u^{12}w_5+15u^{14}w_6,&
W_1=u^3w_1-2u^5w_2+3u^7w_3-4u^9w_4+5u^{11}w_5-6u^{13}w_6,\\
W_0=w_0-u^2w_1+u^4w_2-u^6w_3+u^8w_4-u^{10}w_5+u^{12}w_6.
\end{array}
\]
In particular the corrected top P row is \(P_4=u^{12}A(1/u)^2\), not a
row with a smaller exponent. Since first-chart membership makes \(A^2=p_4\)
a polynomial, this row implies \(\deg A\le6\). The lower rows above retain
all equal-valuation cancellations; no separate summand is rejected for a
rational pole.

For the exact Jacobian equations set
\[
j_2=2AB'-BA',\quad j_1=EB'+2AC'-BE',\quad j_0=EC'-BF'.
\]
Direct differentiation of this same \(P,W\) gives
\[
\begin{aligned}
0=[t^2]J(P,W)&=\tfrac32B j_1+(\tfrac32C+b)j_2-\tfrac94AE D',\\
0=[t]J(P,W)&=\tfrac32B j_0+(\tfrac32C+b)j_1-\tfrac38(2E^2+4AF)D',\\
\kappa=[t^0]J(P,W)&=(\tfrac32C+b)j_0-\tfrac38(2EF+B)D'\in\mathbb C^*.
\end{aligned}
\]
The \(t^3\) coefficient vanishes from \(D=B^2/A\). The nonzero constant
condition is essential; no zero-J solution is counted. The terms \(aP+c_0\)
do not change this Jacobian.

The system above is a necessary and sufficient finite coefficient test for
this fixed \(d=2,r=1\) representation: the three differential identities,
both complete source arrays, and all twelve Laurent rows must hold on the
same \((A,E,F,B,C,b)\). It does not yet prove that this coupled rational
differential/endpoint system is empty, nor produce a solution. In
particular, degree bounds or a numerical-semigroup argument alone would
discard cancellations among the displayed rows and cannot establish
incompatibility.

**Source and actual-missing-prime boundary.** This computation assumes the
selected full-Kummer \((h,k)=(2,3),e=d=2\) chart profile and tests its literal
two-chart ring intersection. It does not establish that any actual missing
prime of an original Keller source enters this profile, and it gives no
source-to-cover or \(q=1\)-to-\(q>1\) transfer. No complete array was found,
so no actual missing prime or endpoint exceptional case can be enumerated.
The unresolved bridge is precisely elimination (or realization) of the
displayed same-array system with \(\kappa\ne0\), with the two full membership
tests retained.
