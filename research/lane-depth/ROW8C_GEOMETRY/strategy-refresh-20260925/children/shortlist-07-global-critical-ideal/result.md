# Shortlist 07: restriction of the global critical ideal

25 September 2026. **Scoped no-go at the first checkpoint.** The restriction to the original source line (x=0) gives an exact necessary coefficient identity, but it does not produce a tail-independent critical-point obstruction from the two m=9 boundary maps and the listed source support. In fact, if a mate satisfies (J(P,Q)=1), the restricted gradient ideal on this line must be the unit ideal.

## Frozen scope and claim

The source ring is (S=\mathbb C[x,y]), with the m=9 carrier's embedded subring
\[
B=A\cap S=\{F\in S:\nu_0(F),\nu_1(F)\geq0\},
\]
where (A=A_0\cap A_1), (t=xy), (D=x^3y^2), and the two marked boundary divisors are (M_0,M_1). The complete support constraint is membership in this intersection, including cancellation in the two valuation tests. The actual m=9 boundary maps are the immersed maps \(\gamma_i(w_i)=(g_i(w_i),h_i(w_i))\) described in the frozen common-ring result; they preserve all seven root values and contacts.

The tested divisor is the ordinary affine source line (L_x=\{x=0\}\subset\mathbb A^2_{x,y}). This is a divisor of the original source plane, not one of the boundary divisors (M_i).

## Exact restriction formula

Write arbitrary source polynomials as
\[
P(x,y)=\sum_{i\geq0}p_i(y)x^i,\qquad Q(x,y)=\sum_{i\geq0}q_i(y)x^i.
\]
Then
\[
P_x|_{L_x}=p_1(y),\qquad P_y|_{L_x}=p_0'(y),
\]
so the restricted gradient ideal is exactly
\[
\boxed{(P_x,P_y)\,\mathbb C[x,y]/(x)=(p_1,p_0')\subset\mathbb C[y].}
\]
It has a finite zero on (L_x\) precisely when (p_1\) and (p_0'\) have a common complex root.

For a constant Jacobian (J(P,Q)=\kappa\), expand the full equation by powers of (x). Its (x^0) coefficient is
\[
\boxed{p_1q_0'-p_0'q_1=\kappa.} \tag{1}
\]
More generally, for every (n\geq0), the coefficient of (x^n) in (J(P,Q)) is
\[
\sum_{i+j=n+1}\bigl(i p_iq_j'-j p_i'q_j\bigr)
=\begin{cases}\kappa,&n=0,\\0,&n>0.\end{cases} \tag{2}
\]
Thus exact (J=1) fixes the (x^0) Bezout combination (1) to 1 and every positive-(x) coefficient in (2) to zero. In particular ((p_1,p_0')=\mathbb C[y]) for any exact Keller pair; a common zero on this line would make (1) vanish there. This is a necessary consequence of the full equation, not an obstruction to it.

The m=9 boundary derivatives (g_i',h_i') themselves generate the unit ideal on each (M_i), as checked in the common-ring result. That fact concerns the restrictions to (M_i), and it does not identify (p_1,p_0') on (L_x). No coefficient transfer from the two boundary maps to a forced common zero of ((p_1,p_0')) follows from the reviewed source-intersection calculation: its boundary restriction map is onto \(\mathbb C[w_0]\times\mathbb C[w_1]\) for each source coordinate. This surjectivity is boundary freedom, not a theorem about exact-Jacobian pairs or about the (x=0) coefficients.

## Hostile control and scope boundary

The archived `unbounded_support` control uses
\[
S=x(1-B)+(x^2y)^3(B-1)^2,\quad B=x^3y^2,\quad
P_N=S^2-y+y^N\quad(N\geq2).
\]
On (x=0), its coefficients satisfy (p_1=0) and (p_0=-y+y^N), so
\[
(P_N)_x|_{x=0}=0,\qquad(P_N)_y|_{x=0}=-1+Ny^{N-1}.
\]
The latter has a complex root for every (N\geq2). Hence every polynomial mate has zero Jacobian at such a point, regardless of mate degree. This correctly kills that entire tail family. The archived proof and review expressly scope it to its displayed ansatz and its (m=2,c=1,\ell=0) carrier; they do not prove the m=9 coefficients (p_1,p_0') share a root for arbitrary source polynomials with the two marked boundary maps. The exhibited mechanism therefore cannot be generalized to the present claim.

## Disposition

The checkpoint's exact coefficient identity is (1), with all higher equations retained in (2). On (x=0), the critical ideal could obstruct a constant-J mate only if one independently proved a common root of (p_1,p_0') for every candidate first coordinate (P\) realizing the complete m=9 boundary data in (B). No such transfer or root theorem is present in the frozen inputs, and (1) would immediately contradict it for any exact mate. The boundary-map and source-support data alone provide no demonstrated tail-independent invariant here. Stop this proposed divisor invariant at the first gap; do not promote the ansatz-specific control to m=9.

This is not a counterexample to the proposed universal claim and does not classify other source divisors. It is a scoped no-go for the (x=0) restriction as currently supported. A surviving route would need a different divisor/invariant or a new theorem coupling the (M_0,M_1) boundary values to the full coefficient (p_1,p_0'), uniformly over arbitrary source-polynomial tails.

## Frozen inputs

Exact base commit: `52d985dbccd3bfedf415b08da0ffc47306dfb8f0`. Tracked worktree patch against that base before this child artifact: SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty). The source hashes and archive refs used are recorded in `freeze.json`.
