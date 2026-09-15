# Dual source module and exact constant-row compression

Evidence: AUTHOR PROOF of the stated criterion, independent review pending. The proposed calculation is finite. UniversalCollapse is not asserted.

Decision: PIVOT to fallback A after fifteen nonlinear unit substitutions. Those substitutions were all exact, but the remaining finite-family equations reached degree seven. A constant-coefficient reduction of the ORIGINAL full quadratic rows can expose hidden linear constraints without increasing polynomial degree. No nonlinear term is discarded.

## 1. Complete affine source fibre

Let K be the actual retained coefficient algebra, including source scalars and endpoint/contact parameters. Suppose exact unit-pivot elimination of linear original marking equations has given

    F=F0+sum_i a_i Fi,
    G=G0+sum_j b_j Gj,

where EVERY allowed completion coefficient is represented. No claim of this parametrization is made on an unexamined nonunit-pivot stratum.

Let V be the finite K-module of full original source Jacobian coefficients. The exact source residual is

    r(a,b)=c+sum_i a_i p_i+sum_j b_j q_j+sum_ij a_i b_j r_ij,

where

    c=J(F0,G0)-kappa,
    p_i=J(Fi,G0), q_j=J(F0,Gj), r_ij=J(Fi,Gj).

All expressions are interpreted as full coefficient vectors in V, not selected terminal rows. This identity follows by bilinearity of the source bracket. It retains both endpoints because all four families are actual original source polynomials in the same parametrization.

## 2. A valid obstruction, and its exact limitation

If a K-linear functional ell:V->K annihilates every p_i,q_j,r_ij, then

    ell(r(a,b))=ell(c)

for every completion, identically over K. Thus ell(c)=u*kappa^N, with u a proved unit, excludes the fibre on kappa!=0. This is an explicit constant-multiplier source-ideal certificate; it does not require an associated-graded pullback theorem.

Over a field, such a nonzero separating functional exists precisely when

    c not in span{p_i,q_j,r_ij}.

Proof: one implication is evaluation; for the other extend a basis of that span by c and define ell on a vector-space complement. This field assertion must NOT be transferred generically to a parameter ring. Over K the actual functional equations, or the exact row module, must be used; rank-drop strata cannot be omitted.

If c belongs to that span, the dual test is inconclusive. It does NOT construct an actual completion: the coefficients of r_ij must be the products a_i b_j, not new independent variables. The nonlinear image condition remains essential. This expressly prevents linear relaxation from being mistaken for the terminal theorem.

## 3. Degree-preserving equation compression

More generally regard every full residual coordinate as a polynomial in the free coefficients. Gaussian row operations using only proved CONSTANT units of K preserve their generated ideal. They can expose linear or constant rows concealed by cancellations of quadratic terms, without raising polynomial degree. This is a change of generators, not a Groebner-basis assertion and not a relaxation.

For the fixed literal R9 family, K=Q[beta]/(54 beta^2-36 beta+5). Each nonzero constant has the verified conjugate/norm inverse in 008; it is nonzero in both complex embeddings. Therefore exact row operations over this coefficient algebra do not select a beta branch or discard a free-variable zero locus.

An echelon row yielding a nonzero constant would certify emptiness of this FIXED family. An echelon system with no such row proves only absence of a constant-multiplier certificate at this stage. Higher-degree ideal consequences may still be required.

## 4. Predictions before the computation

1. Reduction of the original 1012 rows by constant row operations will preserve degree at most two and every source-ideal consequence.
2. Each retained echelon row will be verified as an exact combination of the input source rows, and the converse row-span containment will be checked by reduction of each input row.
3. A constant contradiction, if found, requires a saved derivation. Its absence is not evidence that a Keller completion exists.
4. Any newly exposed linear equation may be eliminated only using a constant norm-verified pivot; all remaining quadratic equations must be substituted.
5. Finite rank data and finite-family exclusion, if obtained, will not be promoted to arbitrary m,n or arbitrary H9 adapter chains.
