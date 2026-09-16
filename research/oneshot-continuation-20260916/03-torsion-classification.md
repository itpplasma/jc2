# Complete torsion of a polynomial Hamiltonian cokernel

Date: 2026-09-16. Continuation of branch snapshot eb404b43c852ce41b1084c5fb693674d4b53ffb8.
Status: self-contained proof supplied; independent review pending. Neither unrestricted JC2 nor exclusion of the entire Poisson producer is claimed. No claim of historical priority is made.

## Theorem

Let A=C[x,y], let P be a polynomial submersion, and put D=J(P,-), M=A/D(A). For each c in C let r_c be the number of connected (equivalently irreducible) components of P=c. Put p_c=P-c and PP_c=C[p_c,p_c^-1]/C[p_c]. Then there is a component-resolved canonical C[P]-module isomorphism

    Tor_{C[P]} M = direct_sum_c PP_c tensor_C (C^{r_c}/C*1).  (T1)

The direct sum consists of finite-support families. After choosing a reference component in each reducible fibre it is direct_sum_c PP_c^{r_c-1}. Each p_c-primary summand is p_c-divisible, and each of its individual elements is annihilated by a power of p_c.

The attached other-agent packet already proves pole rigidity and component-resolved descent for rational R with DR in A. The contribution here is identification of the ENTIRE torsion module and exact surjectivity onto arbitrary componentwise principal parts. This theorem does not imply that [1] is nonzero for every reducible-fibre P.

## Proof

1. Rational constants. ker(D:C(x,y)->C(x,y))=C(P). Let L be the relative algebraic closure of C(P) in C(x,y); it is finite over C(P). The normalization of C[P] in L embeds in A because its elements are integral over A and lie in Frac(A), and A is normal. This normal affine curve is dominated by an affine line on which P is nonconstant. Its smooth projective completion is rational, by Riemann--Hurwitz for the extended nonconstant map from P^1. It has at most one missing point: each missing point has nonempty inverse image contained in the one point at infinity of the source line. It has at least one because it is affine and positive-dimensional. Hence the normalized curve is A^1, L=C(H) with H in A, and P=f(H) with f polynomial. If deg(f)>1, a root a of f' and a point of the nonempty zero set of H-a give a critical point of P. Therefore L=C(P). Any D-constant is algebraic over C(P): otherwise it and P would be a transcendence basis over which D vanishes, forcing D=0 by separability. This proves the constants assertion.

2. Rational primitives represent exactly torsion classes. If h(P)[g]=0, then Da=h(P)g for some a in A, and R=a/h(P) satisfies DR=g. Conversely if DR=g is polynomial, the pole calculation below implies that some nonzero h(P) makes h(P)R polynomial. Then h(P)g=D(h(P)R), so [g] is torsion.

Here is the pole calculation. At a polar irreducible f write R=f^-m u in the height-one DVR. If f does not divide Df, the term -m f^-m-1 u Df has strictly lower valuation than f^-m Du, contradicting DR in A. Hence f|Df. D induces a nonzero derivation on the curve field: otherwise both P_x and P_y vanish generically there. Its constants are C, so f divides P-c for some c. A submersion has reduced smooth fibres with pairwise disjoint components. At a component C of a polar fibre, p_c^m R is regular all along C; other polar components are disjoint. Its restriction to C is a nonzero constant because D(p_c^m R)=p_c^m DR. Subtracting that constant times p_c^-m lowers the pole order there. Induction gives a finite principal part with constant coefficients on each component. Components where R is regular have principal part zero.

3. Map a torsion class [g] to the principal parts of any rational primitive R, modulo the diagonal at each c. Different primitives differ by C(P), changing only diagonal parts. Adding D(S), S polynomial, changes R by S modulo C(P), so the map is well-defined and C[P]-linear. It is injective: if all parts are diagonal, subtract f(P) with those common principal parts. The result has no affine divisorial pole and hence belongs to A. Its derivative is g.

4. Surjectivity has an exact CRT construction. At a fixed fibre write p_c as a nonzero constant times product_i f_i. The ideals (f_i) are pairwise comaximal because their curves are disjoint. Prescribe arbitrary parts sum_{j=1}^m lambda_{i,j}p_c^-j. Choose polynomials e_i with

    e_i = delta_ik mod f_k^m for every k.

D(f_k) is divisible by f_k, because D(p_c)=0 and the factors are relatively prime. Thus D(e_i) is divisible by every f_k^m and hence by p_c^m. Set

    R=sum_{i,j} lambda_{i,j} e_i / p_c^j.              (T2)

Then DR is polynomial and R has exactly the prescribed principal parts. Summing over finitely many c proves surjectivity and T1.

5. PP_c is p_c-divisible since p_c^-j has preimage p_c^-(j+1). Every finite negative Laurent polynomial is killed by a power of p_c. QED.

## The exact bridge to the earlier Danielewski cokernel

The proof extends to a smooth affine symplectic surface, with P a submersion and rational constants C(P). Use the ideals of the disjoint components of each smooth fibre. Their product is (P-c); their powers are D-stable, so the same CRT proof applies.

For B_n=C[q,w,r]/(q^n r-p(w)), p square-free, P=q and D={q,-}, every class has a rational primitive by integration in w in C[q,q^-1,w]. There is one reducible fibre q=0 with deg(p) components. Therefore

    B_n/D(B_n)=PP_0^{deg(p)-1}.

Multiplication by q^-n identifies the earlier M_n=C[q,q^-1]/q^n C[q] with PP_0. Under the component-difference coordinates, [1] maps to ((a_i-a_1)q^-n)_{i>1}, where a_i are the roots of p. Its annihilator is exactly (q^n).

This is a literal module-level identification between the two packets. It does not identify affine polar defects with finite-valued missing-point ramification.

## Exact plane control

For P=x+x^2 y, D=-x^2 partial_x+(1+2xy)partial_y, take

    R_1=1/x,
    R_2=(1-2xy)/x^2,
    R_3=(1-3xy+6x^2y^2)/x^3.

Direct differentiation gives DR_1=1, DR_2=-6y, DR_3=30y^2. At x=0 their complete principal parts in p=P are p^-1,p^-2,p^-3; on 1+xy=0 they are regular. Thus the three derivative classes have exact annihilators (P),(P^2),(P^3).

## Limitation

For an actual polynomial Keller primitive, all finite affine principal parts already vanish. T1 gives no implication about its ramification at missing points of the geometric generic fibre. The proposed identification with extreme-weight divisibility is refuted in the existing 02-actual-finite-end-order.md. That correction must be retained in any synthesis.
