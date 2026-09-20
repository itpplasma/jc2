# Saturation dichotomy for a transverse hyperbolic seed

20 September 2026. **AUTHOR-PROOF / SCOPED ALGEBRAIC REDUCTION.**
Base inspected: main@d557c7f9995f62cd24831be80e6cb47d1fd7353b.

This note sharpens the saturation gap in the mixed-hyperbolic assembly.
Let B=C[x,y], let H,S be algebraically independent elements of B, and put
A=C[H,S], which is isomorphic to C[U,V].

## 1. Trivial-saturation theorem

Consider
\[
\rho:C[Z]\longrightarrow B/(H),\qquad Z\longmapsto \overline S.
\]
If rho is injective, then
\[
\boxed{A[H^{-1}]\cap B=A.} \tag{1.1}
\]
Equivalently, H^m K in A with K in B implies K in A for every m>=0.

Indeed, write H^m K=F(H,S), with F in C[U,V]. If m>0, reduction
modulo H gives F(0,\overline S)=0. Injectivity gives F(0,Z)=0, hence
U divides F. Cancelling H in the domain B and iterating proves K in A.

## 2. Exact obstruction to injectivity

If saturation is nontrivial, a minimal-divisibility relation supplies a
nonzero p in C[Z] such that
\[
\boxed{H\mid p(S)} \tag{2.1}
\]
in B. Thus S is algebraic over C on the scheme H=0; on each reduced
irreducible component on which the image is reduced, S is constant. The
countercontrol S=Hy lies in this divisor-constant case because S is zero
modulo H.

## 3. Nonzero-weight homogeneous consequence

Suppose H and S are homogeneous for one integer grading and w(S) is
nonzero. The ideal (H) is homogeneous, while the terms of p(S) have
pairwise distinct weights. Therefore each nonzero homogeneous term belongs
to (H); the constant term is impossible, and for some n>=1,
\[
\boxed{H\mid S^n.} \tag{3.1}
\]
In the UFD B every irreducible factor of H divides S. If H is squarefree,
this gives H|S. For nonsquarefree primitive H, the full reduced support of
H=0 is still contained in S=0, with multiplicities possibly different.

## 4. Consequence for the finite negative-chain problem

After choosing the first transverse seed S, there are two cases.

Case I: if rho is injective, all ambient H-divisions are trivial and a
two-generator Poisson-closure argument can be attempted inside C[H,S].

Case II: if saturation grows, (2.1) and, at nonzero seed weight, (3.1)
force every reduced component of H=0 into S=0. The next Hamiltonian term
J(H,S) must then carry the corresponding divisibility. The unresolved task
is to show that repeated negative-layer cancellation in this case
accumulates enough H-divisibility in every Hamiltonian contribution to make
the eventual constant layer impossible.

## 5. Boundary and controls

The result is an exact statement about B intersected with the fraction field
of A after localizing only at H; it assumes neither finiteness of B over A
nor normality of A. Weight-zero seeds require separate treatment because
distinct powers of S no longer have distinct weights.

**Status:** exact saturation dichotomy proved. The mixed-hyperbolic problem
remains reduced to the divisor-constant H|S^n branch together with the
separate weight-zero seed branch; no JC2 conclusion is promoted.
