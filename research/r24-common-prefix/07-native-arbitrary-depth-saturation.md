# R24/R27 packet 07 — arbitrary-depth native saturation hierarchy

18 September 2026. **AUTHOR-PROOF.** JC2 OPEN.

Fix k>=2, r>=2, lambda!=0 and put z=x^2 y, H=y^k(z-1), P=H^r+lambda x. Then (u,v)=(2,k+1), Delta=2k.

Let F(z)=z^k(z-1), c_j=(-1)^j binom((k+1)j+k-1,j), M_j=2k(j+1)-2, s_j=j+1+r M_j, and
T_j(p,h)=c_j/lambda^(M_j+1) * sum_(ell=0)^M_j (-1)^ell binom(M_j,ell) p^(M_j-ell) h^(j+r ell+1)/(j+r ell+1).
For every N set Q_N=sum_(j=0)^N T_j(P,H). This is an actual polynomial.

Exact differentiation gives
J(P,Q_N)=F'(z) sum_(j=0)^N c_j F(z)^j.
The coefficients c_j are those of the derivative of the local inverse Z(w) of F at z=1, hence ord_(z=1)(J(P,Q_N)-1)=N+1 exactly. In the terminal chart z=1+t^(2k)W,
J_(t,W)(P,Q_N)-t^(2k-2)/z
 = -c_(N+1) W^(N+1) t^(2k(N+2)-2)+higher order.
Thus full terminal Keller agreement can be made arbitrarily deep by increasing the literal mate rectangle.

The terminal normalization has A=W^r and B_N=sum gamma_j W^s_j, C(A,B_N)=C(W), g=W^(r-1), and nonzero leakage [h_1]=[lambda/r]. Moreover g divides Wr(a,b), so the first quadratic obstruction map vanishes identically on C[W]/(g).

This refutes any finite failure bound depending only on fixed P, Delta, r and the finite leakage algebra but independent of the mate rectangle/degree. It does not produce a Keller pair: the exact global defect above is nonconstant for every finite N.
