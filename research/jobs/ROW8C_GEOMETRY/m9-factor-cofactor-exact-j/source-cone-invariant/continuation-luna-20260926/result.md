# Exact-cone audit of coefficient-layer projections

26 September 2026. **SCOPED NO-GO for a single coefficient-layer projection.** With all four source-cone inequalities imposed, every fixed coefficient of the exact Laurent Jacobian equation sees only a bounded set of source monomials. The corrected shortlist-08 residue is the unique nonzero right-hand-side coefficient and equals `J(P,Q)(0,0)=1`. Thus this projection route gives no layer invisible to every fixed transverse jet. This does not rule out a nonlinear combination of the full coefficient tower or a factor-level exact-J argument.

## Full paired support

Write a source monomial as `x^i y^j=t^k D^m`, where
`i=k+3m`, `j=k+2m`; the integer map is invertible. A term of the coefficient equation at `t^n D^M` pairs a coefficient of `P` at `(k,m)` with one of `Q` at
`(n-k, M+1-m)`, since the `D` derivative lowers the exponent by one.
The four necessary and sufficient cone conditions are
\[
k+3m\ge0,\quad k+2m\ge0,\quad
n-k+3(M+1-m)\ge0,\quad n-k+2(M+1-m)\ge0.
\]
In source exponents, these say that the two monomials have exponents
`(i,j)` and `(i',j')` with
\[
i+i'=I:=n+3(M+1),\qquad j+j'=J:=n+2(M+1),
\]
and all four exponents are nonnegative. Therefore `I,J` must be nonnegative and
`0<=i<=I`, `0<=j<=J`. For fixed `(n,M)` there are at most `(I+1)(J+1)` source-monomial pairs. In Laurent-layer coordinates the first term's layer obeys
`-2I <= k=-2i+3j <= 3J`; in particular, no arbitrarily high positive layer occurs in one fixed coefficient equation.

The coefficient at `(n,M)` on the left side of `(K)` is the *negative* of the coefficient of
`x^(I-1)y^(J-1)` in `J_xy(P,Q)`, with the convention that it is zero if either exponent is negative. (For a monomial pair the multipliers satisfy `k(M+1-m)-(n-k)m=-(ij'-ji')`.) Equivalently, exact `J_xy(P,Q)=1` prescribes the Jacobian coefficient to be one for `(I,J)=(1,1)` and zero for all other `(I,J)`; the corresponding `(K)` left-side coefficient has the opposite sign. Solving `I=J=1` gives `(n,M)=(1,-1)`, the shortlist-08 extraction. Its full support intersection has only the origin-Jacobian monomials `x` and `y` (the constant and `xy` pairs have zero determinant multiplier), so it gives
\[
[x]P\,[y]Q-[y]P\,[x]Q=1.
\]
The corrigendum's support computation is therefore the exceptional nonzero equation, not an all-layer sum.

## Scope and next discriminator

Any one fixed coefficient, or finite linear combination of fixed coefficients, sees only finitely many source bidegrees and hence only finite coefficient data. It cannot establish a uniform constraint on arbitrarily high positive layers while remaining invisible to every fixed transverse jet. Choosing coefficient indices that grow with a requested jet order merely selects later equations in the ordinary coefficient tower; it does not create one degree-independent scalar projection. This is a no-go only for the proposed fixed-layer/finite-projection mechanism. No assertion is made about infinite weighted functionals, nonlinear consequences of the whole tower, or divisorial identities.

The precise next discriminator for this consumer is to combine the complete exact-J tower with the *same* actual factor/cofactor identity, rather than infer a factor rule from the origin scalar. If `G=Q^2-P(P+1)^2=h_a C_a` with the reviewed squarefree source factorization, then in the original ring
\[
dG\wedge dP=-2Q\,dx\wedge dy,
\]
and restriction to the generic locus of `h_a=0` gives
\[
C_a\,dh_a\wedge dP=-2Q\,dx\wedge dy\quad\text{on }h_a=0.
\]
A useful continuation must extract from this identity, or its full coefficient expansion, a constraint on the common Laurent coefficient tables of this one `h_a` and its full `C_a` that survives both chart substitutions and adds information beyond
`H_i(h_a)H_i(C_a)=G_i`, `nu_i(C_a)=-nu_i(h_a)`, and the coefficientwise equation `J(P,Q)=1`. It must then show how that constraint assigns the double root or restricts the seven-root grouping. The signed-factor control remains non-Keller (`J(0,0)=0`) and supplies no exact-J counterexample or test of this discriminator.

**Disposition:** no new invariant or factor-valuation conclusion. This is a scoped reduction of the requested projection strategy; fresh independent Luna review is required before any decisive mathematical promotion.
