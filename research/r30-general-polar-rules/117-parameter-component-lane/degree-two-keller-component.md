# The complete total-degree-two Keller locus is an automorphism component

19 September 2026. **AUTHOR-PROOF at the stated bounded-degree scope; exact
replay is in 'check_degree_two_keller_component.py'; no independent review is
claimed.** This is a Lane E result for one genuinely bounded coefficient
scheme. It does not address degrees three and above or unrestricted JC2.

## Claim and source

Let \(V_2\) be the six-dimensional vector space of polynomials in
\(\mathbb C[x,y]\) of total degree at most two, and put

\[
  \mathcal K_2=\{(P,Q)\in V_2^2: J(P,Q)=1\}.
\]

The claim is that the underlying reduced coefficient variety
\(\mathcal K_2\) is irreducible, every geometric point is a polynomial
automorphism, and the geometric generic point is therefore invertible and
dominant. The statement is component-wide: it is not deduced from one
specialization or from tangent-space dimensions.

The source family is the literal total-degree-\(\le2\) coefficient family,
not a normalized slice. We retain degree drops, including affine pairs.

## Exact parameterization

For \(S,M\in\operatorname{SL}_2(\mathbb C)\), write

\[
 \binom L T=S\binom x y,
 \qquad
 M=\begin{pmatrix}p&r\\q&u\end{pmatrix},
 \qquad T_\lambda=T+\lambda L^2,
\]

and, for \(\lambda,p_0,q_0\in\mathbb C\), define

\[
 P=pL+rT_\lambda+p_0,
 \qquad Q=qL+uT_\lambda+q_0.                 \tag{1}
\]

Let \(Z=\operatorname{SL}_2\times\operatorname{SL}_2\times\mathbb A^3\).
It is irreducible, and (1) is a morphism \(\Phi:Z\to V_2^2\). Since

\[
 (L,T)_{(x,y)}=1,
 \quad (L,T_\lambda)_{(L,T)}=1,
 \quad (P-p_0,Q-q_0)_{(L,T_\lambda)}=\det M=1,
\]

every image point lies in \(\mathcal K_2\).

We now prove the converse, so that every closed point of \(\mathcal K_2\)
is in the image. Write \(P=P_2+P_1+P_0\) and
\(Q=Q_2+Q_1+Q_0\) into homogeneous parts. The degree-two part of
\(J(P,Q)=1\) is

\[
 J(P_2,Q_2)=0.                                  \tag{2}
\]

If \(P_2=a x^2+bxy+cy^2\) and
\(Q_2=d x^2+exy+fy^2\), (2) is exactly

\[
 ae-bd=af-cd=bf-ce=0.                            \tag{3}
\]

Thus the two coefficient triples are proportional whenever one is nonzero.
Suppose first \(P_2\ne0\), so \(Q_2=\rho P_2\), and set
\(R=Q-\rho P\). Then \(R\) has degree at most one. Its linear part
\(\ell\) is nonzero because \(J(P,R)=1\). The degree-one part of this
identity is \(J(P_2,\ell)=0\). If
\(\ell=\alpha x+\beta y\), this says that the directional derivative of
\(P_2\) in direction \((\beta,-\alpha)\) vanishes. Hence \(P_2\) depends only
on \(L=\ell\), and homogeneity gives \(P_2=A L^2\). The same argument with
the two coordinates interchanged handles \(P_2=0\ne Q_2\); if both quadratic
parts vanish, choose any \(S\in\operatorname{SL}_2\).

Choose \(T\) so that \((L,T)\) has determinant one. In these coordinates,

\[
 P=AL^2+pL+rT+p_0,
 \qquad Q=BL^2+qL+uT+q_0.                    \tag{4}
\]

The constant term of the Jacobian is \(pu-rq=1\), so
\(M=\bigl(\begin{smallmatrix}p&r\\q&u\end{smallmatrix}\bigr)\in
\operatorname{SL}_2\). The quadratic coefficient in the Jacobian gives
\(Au-rB=0\). Since \((r,u)\ne(0,0)\), there is a unique
\(\lambda\in\mathbb C\) with \(A=\lambda r\) and \(B=\lambda u\). Equation
(4) is therefore exactly (1). This proves the required surjectivity on
closed points.

The same classification works after every algebraically closed field
extension. Thus the closure of \(\Phi(Z)\) is all of \(\mathcal K_2\).
A closure of an irreducible image is irreducible; consequently the reduced
coefficient locus \(\mathcal K_2\) is irreducible. This also handles the
affine degree-drop locus: it is included by \(\lambda=0\), not treated as a
separate guessed component. The assertion concerns the underlying variety;
possible nilpotent structure in the raw Jacobian coefficient ideal is not
being used.

## Component-wide dominance and invertibility

Formula (1) gives the inverse explicitly. For target coordinates \(U,V\),

\[
 L=u(U-p_0)-r(V-q_0),
 \qquad
 T_\lambda=-q(U-p_0)+p(V-q_0),
\]

then \(T=T_\lambda-\lambda L^2\), and
\((x,y)^T=S^{-1}(L,T)^T\). Thus every member of this sole component is a
polynomial automorphism of degree at most two. In particular every member is
dominant; equivalently, the nonzero Jacobian already gives algebraic
independence of \(P,Q\), while (1) gives the stronger assertion.

The generic inverse is not a specialization claim. On a coefficient open
where a nonzero top quadratic coefficient is chosen, take the ratio of the
two top forms to form \(R=Q-\rho P\); its nonzero linear part supplies \(L\).
Choose a determinant-one complementary linear form \(T\) rationally (for
example, if \(L=\alpha x+\beta y\) with \(\alpha\ne0\), take
\(T=y/\alpha\)). The entries of \(M\), then \(\lambda=A/r\) on \(r\ne0\) or
\(\lambda=B/u\) on \(u\ne0\), are rational functions of the coefficient
point. The determinant identity \(pu-rq=1\) guarantees that one of these
last two charts is available. Substitution in the displayed inverse gives
polynomial identities over the component function field. Thus the geometric
generic point is invertible; the result is stronger pointwise.

## Exact replay and boundaries

'check_degree_two_keller_component.py' performs exact SymPy checks over
\(\mathbb Q\): it verifies the symbolic parameterized Jacobian, the displayed
inverse identities, the degree-two coefficient equations, and four rational
controls including a degree drop and a coordinate-swapped case through the
independent four-identity Keller certifier. It checks behavior of this family;
it does not prove irreducibility by numerical sampling, and it does not
extrapolate to degree \(>2\).

First open implication beyond this lane result: a degree-three-or-higher
bounded Keller component may require a genuinely new dominating family; the
degree-two parameterization supplies no such bridge. No noninvertible Keller
component or counterexample has been constructed.
