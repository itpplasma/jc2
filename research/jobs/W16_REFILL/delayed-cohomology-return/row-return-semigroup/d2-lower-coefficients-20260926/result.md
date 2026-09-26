# d=2 return with lower coefficients: exact residual system

**Disposition: genuine narrowing; no exclusion or realization obtained.** This continues the fixed-P test for the same full-Kummer profile, retaining lower powers and the corrected chart exponent. It is a necessary-system packet, not a Keller pair or a source-level result.

Let (x=s), (t) be the source variables, and write the same-array definitions

\[
 U=A(x)t^2+E(x)t+F(x),\quad H=B(x)t+C(x),\quad P=U^2+H,
 \quad D=B^2/A.
\]
Here (A,B\ne0) in \(\mathbb C(x)\). The degree conditions are (\deg_t U=2), (\deg_tH=1). The complete polynomial-part return is (V=U^3+\frac32UH+\frac38D), so the tested combination is (W=V+bU), with the one allowed scalar (b\in\mathbb C). The constant and (aP) mate terms do not alter this Jacobian test.

Set
\[
j_2=2AB'-BA',\quad j_1=EB'+2AC'-BE',\quad j_0=EC'-BF'.
\]
Direct differentiation of the same (P,U,H,D), using (J(F,G)=F_xG_t-F_tG_x), gives
\[
J(P,W)=(\tfrac32H+b)J(H,U)+\tfrac38J(P,D),\qquad J(P,D)=-P_tD'.
\]
The (t^3) coefficient cancels identically because (D=B^2/A). The remaining coefficients are exactly
\[
\begin{aligned}
[t^2]J(P,W)&=\tfrac32B j_1+(\tfrac32C+b)j_2-\tfrac94AE D',\\
[t]J(P,W)&=\tfrac32B j_0+(\tfrac32C+b)j_1-\tfrac38(2E^2+4AF)D',\\
[t^0]J(P,W)&=(\tfrac32C+b)j_0-\tfrac38(2EF+B)D'.
\end{aligned}
\]
Thus a nonzero constant Jacobian requires the first two displayed expressions to vanish in \(\mathbb C(x)\), and the last to be a nonzero complex constant. These are coupled differential equations in the lower coefficients; the monomial conditions (b j_2=0\), (BD'\in\mathbb C^*\) do not follow when (E,F,C\) are present.

The full literal membership tests remain part of this finite system. First require every coefficient of (P=U^2+H) and (W=U^3+\frac32UH+\frac38D+bU) to be in \(\mathbb C[s]\), with cancellations performed before rejecting rational poles. Then substitute the actual second chart
\[
s=u^{-1},\qquad t=u^3c-u^2
\]
in those combined polynomials and require every coefficient of each power of (c) to have no negative power of (u). In particular the (c^4) coefficient of (P) is (u^{12}A(1/u)^2), so if (A\) is polynomial then \(\deg A\le6\). Its (c^0) row includes contributions from all powers of (t) in (U^2) and from (H); it cannot be replaced by the two-term monomial row. For (W), all rows (c^0,\ldots,c^6) are required, with the (D)-term and the combined (V+bU) retained. These endpoint equations have not been solved here.

This does not resolve the discriminator: the equations above have not been proved inconsistent under both complete chart tests, nor has a solution satisfying them been constructed. In particular no coefficients may be chosen from independent arrays: all (A,E,F,B,C) come from this one (P), (U=[\sqrt P]_+\), (H=P-U^2), and (D=[H^2/U]_+\). The precise remaining task is to eliminate this differential system together with the full source and second-chart rows, or exhibit one complete compatible array with \(\kappa\ne0\). No q-transfer, cover/source transfer, or JC2 conclusion is claimed.

## Complete same-array endpoint equations

The full membership rows can be displayed without introducing independent
coefficient arrays. Set
\[
\begin{array}{ll}
p_4=A^2,&p_3=2AE,\\
p_2=E^2+2AF,&p_1=2EF+B,\quad p_0=F^2+C,
\end{array}
\]
so \(P=\sum_{i=0}^4p_it^i\), and \(W=V+bU=\sum_{i=0}^6w_it^i\), where
\[
\begin{array}{ll}
w_6=A^3,&w_5=3A^2E,\\
w_4=3A^2F+3AE^2,&w_3=E^3+6AEF+\frac32AB,\\
w_2=3E^2F+3AF^2+\frac32(AC+EB)+bA,&
w_1=3EF^2+\frac32(EC+FB)+bE,\\
w_0=F^3+\frac32FC+\frac38B^2/A+bF.
\end{array}
\]
All combined \(p_i,w_i\) must lie in \(\mathbb C[s]\). For either coefficient
array \(f_i=p_i\) or \(w_i\), its actual second-chart row is
\[
[c^j]f(u^{-1},u^2(uc-1))=
\sum_{i=j}^{n_f}(-1)^{i-j}\binom ij u^{2i+j}f_i(u^{-1}),
\quad 0\le j\le n_f,
\]
where \(n_P=4,n_W=6\). Every one of these eleven Laurent polynomials must
have no negative power of \(u\). In particular the corrected top P row is
\([c^4]P=u^{12}A(u^{-1})^2\), yielding \(\deg A\le6\) after source
polynomiality has made \(A\) polynomial. Lower rows combine all terms before
testing poles, retaining equal-valuation cancellations.

This completes the finite membership system, but the coupled differential
equations and all endpoint rows have not been jointly eliminated, nor has a
compatible array with \(\kappa\ne0\) been constructed. The first unresolved
bridge is their global same-array elimination (or construction). No candidate
array exists here, so no actual missing primes can be listed. This is a d=2,
r=1 narrowing only, not an incompatibility proof over the whole degree band.
