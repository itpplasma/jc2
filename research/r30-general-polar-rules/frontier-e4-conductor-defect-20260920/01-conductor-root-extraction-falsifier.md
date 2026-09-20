# Fixed (e=4) conductor defect and root-extraction failure

**Status:** `INDEPENDENT-PASS-WITH-SCOPE`; survivor-class control.  Base
`origin/main@50cd171e`.  It is not a Keller pair or a JC2 counterexample.

Let
\[
 T=\mathbf C[a,b,c^2,c^3,ac,bc],\qquad
 A=\mathbf C[a,b,c]/(ac^2-b^3-a^4)=T[c].
\]
The normalization defect is one class: the conductor is
\[
 \mathfrak f=(a,b,c^2)A,
 \qquad T/\mathfrak f=\mathbf C,
 \qquad A/\mathfrak f=\mathbf C[c]/(c^2).
\]
Interpreting relative differentials as \(\Omega_A/A\,dT\),
\[
 \Omega_A/A\,dT\simeq\mathbf C\,dc,
 \quad a\,dc=b\,dc=c\,dc=0,
\]
so proper powers have (d(c^n)=0) for (n\ge2).  Every homogeneous
\(R\in A\) of positive weight has (R^n\in T) for (n\ge2); therefore
conductor and first-order differential tests do not distinguish coprime
proper-power leading pairs.

The fixed source generators (H,K,L,U,W) give
\(A_*=L+H^3\), (B_*=U+H^2W\) with initial forms (c^2,c^3).  Products
of (A_*,B_*) realize every coprime pair (c^r,c^s), (r,s\ge2), but
\[
 J(F_r,F_s)=(\alpha\zeta-\beta\varepsilon)
 A_*^{\alpha+\beta-1}B_*^{\varepsilon+\zeta-1}J(A_*,B_*)
\]
for (r=2\alpha+3\varepsilon), (s=2\beta+3\zeta); the final determinant is
nonconstant.  These are exact polynomial non-Keller controls.

The same source admits arbitrary-depth origin jets (P_N,Q_N) with
\(J(P_N,Q_N)\equiv1\pmod{(x,y)^{2N+2}}), while their leading forms are
coprime powers (c^{2n},c^{2n+1}); their full determinant has a surviving
nonconstant weight-\(36n\) term.  Thus finite source-origin jet depth and
conductor data do not algebraize an exact Keller pair.

**First unsupported bridge.** A proposed root extraction
\[
 c^2,c^3\in T\Longrightarrow c\in T
\]
is false; more generally, the missing degree-nine class is not forced into
the source by conductor annihilation or relative differentials.  A stronger
global single-pair argument would have to produce an actual degree-nine
polynomial mate (or another exact source obstruction) from (J(P,Q)=1).

## Luna replay

Fresh Luna review passes the normalization/conductor presentation and the
relative differential quotient, while classifying the displayed products and
deep jets as non-Keller controls.  The scope excludes any claim about a full
normalizer, quasi-finiteness, or an exact Keller pair.
