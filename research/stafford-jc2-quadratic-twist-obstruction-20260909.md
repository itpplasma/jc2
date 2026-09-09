# Finite critical points obstruct the generic quadratic Koszul repair

Author proof, 9 September 2026; independent Sol review passed on SHA-256 `fa382d221b54a73e41affac86b5295efa4c817eaeaa7d0035c8d85d9fc563d56`. JC2 base `a925fce3b50b0c844db1d0260cce09b618883036`. This is a bounded repair of the Fourier/Koszul Stafford attempt. It uses the actual module N=S/R from `stafford-jc2-defect-module-20260909.md`, SHA-256 `1a9fd36e0423d68ba8cc0830ef822bcf30e78dd3ec6e48be70cf8dd59834470e`. No shared-repository edits, no checker, no formalization, no historical novelty claim.

## 1. Exact broader lower bound

Let T=k[x_1,...,x_n] over a characteristic-zero field and let h in T have a finite critical scheme. Assume its gradient ideal is proper and its quotient has finite dimension ell over k. Let hbar be an indeterminate. Define

    C_h^bullet=(Omega_T^bullet[hbar], hbar*d-dh wedge).

Then

    dim_(k(hbar)) H^n(C_h^bullet tensor_(k[hbar]) k(hbar)) >= ell.

No tameness condition at infinity and no finite generation of H^n(C_h^bullet) over k[hbar] is assumed. The dimension in this inequality is allowed to be infinite; only the stated lower bound is used. The proof also works for a smooth affine n-fold with an isolated zero scheme of dh, but the polynomial-ring statement is sufficient for the actual adapter and is the one proved explicitly here.

Proof. The n partial derivatives of h generate an ideal of height n in the Cohen-Macaulay polynomial ring T, so they form a regular sequence. Reducing the complex modulo hbar gives its gradient Koszul complex, with cohomology only in degree n and

    H^n(C_h^bullet/hbar C_h^bullet)=T/(h_(x_1),...,h_(x_n)) dx_1 wedge ... wedge dx_n.

Every term of C_h^bullet is hbar-torsion-free. The short exact sequence of complexes given by multiplication by hbar therefore gives, with H=H^n(C_h^bullet),

    0 -> H --hbar--> H -> k^ell -> 0.

Here injectivity uses the vanishing of degree n-1 cohomology of the reduced Koszul complex, and surjectivity uses the absence of degree n+1 in the original complex.

Choose elements v_1,...,v_ell of H lifting a k-basis of H/hbar H. They are linearly independent over k[hbar]. Indeed, in a nonzero polynomial relation among them, divide every coefficient by its common largest power hbar^a. Injectivity of hbar on H lets us cancel this power in the relation. At least one resulting coefficient is nonzero modulo hbar, contradicting independence of the reduced basis. Thus k[hbar]^ell embeds in H. Flat localization yields k(hbar)^ell embedded in H tensor k(hbar). Localization commutes with cohomology, which proves the claim.

This argument does not interchange specialization and cohomology without justification. It uses the exact sequence of complexes at hbar=0, then injectivity and flat localization. It also does not infer freeness or coherence of the whole module H from the finite dimension of H/hbar H.

## 2. Actual Keller input

Let F=(P,Q):Spec S=A^2_C -> Spec R=A^2_C be the actual Keller map, R=C[r,s]=C[P,Q], S=C[x,y], det JF=kappa in C^*. Let mu=[Frac S:Frac R]. Choose a target value a=(a_1,a_2) in the nonempty open subset over which F is a finite etale cover of degree mu. Then its fibre consists of exactly mu reduced source points and

    dim_C S/(P-a_1,Q-a_2)=mu.

Choose any nonsingular symmetric matrix C in Mat_2(C) and put

    q(z)=1/2 (z-a)^T C (z-a),
    h=q(P,Q).

The source gradient is

    grad_(x,y) h = (JF)^T C (F-a).

Both matrices are invertible over S, so its gradient ideal is exactly (P-a_1,Q-a_2). In particular, h has precisely the mu finite critical points of that fibre, each nondegenerate. The lower bound in Section 1 therefore gives

    dim_(C(hbar)) H^2(Omega_S^bullet tensor C(hbar), hbar*d-dh wedge) >= mu.

The finite critical points alone give this inequality. Contributions from infinity have not been assumed absent and cannot invalidate the proved lower bound.

## 3. Exact target comparison and the quotient N

On the target R, the corresponding complex is

    C_R^bullet=(Omega_R^bullet tensor C(hbar), hbar*d-dq wedge).

Translate by a and make a linear change over C taking the nonsingular quadratic form to (z_1^2+z_2^2)/2. The complex is the tensor product over C(hbar) of the two one-variable complexes

    C(hbar)[z_i] --(hbar partial_(z_i)-z_i)--> C(hbar)[z_i].

Each operator is injective: for a nonzero polynomial its multiplication term has strictly greater z_i-degree than its derivative term. Its cokernel is one-dimensional, represented by 1. The relations z_i^(m+1)=hbar*m*z_i^(m-1) in the cokernel reduce every polynomial to a constant, and no nonzero constant is the image of a polynomial because every nonzero image has positive degree. Therefore

    H^j(C_R^bullet)=0 for j!=2,       dim H^2(C_R^bullet)=1.

Use the LEFT target D-module action on S with delta_r(P)=1, delta_r(Q)=0, delta_s(P)=0, delta_s(Q)=1. On N=S/R the relevant commuting operators are

    A_1=hbar delta_r-[C(F-a)]_1,
    A_2=hbar delta_s-[C(F-a)]_2.

They commute because C is symmetric. Their Koszul complex in degrees 0,1,2 is the target differential-form complex with differential hbar*d-dq wedge. On S it identifies with the source complex in Section 2 by dr -> dP, ds -> dQ; this is an isomorphism because kappa is a unit. Since R is stable under all these operations, the short exact sequence 0 -> R -> S -> N -> 0 gives a short exact sequence of these complexes.

The top end of its cohomology sequence is

    H^2(C_R) -> H^2(C_S) -> H^2(K(A_1,A_2;N)) -> 0.

The first term has dimension one and the second has dimension at least mu. Consequently

    dim_(C(hbar)) H^2(K(A_1,A_2;N tensor C(hbar))) >= mu-1.

This is the exact obstruction. If N is nonzero, the banked intersection S intersect Frac R=R gives mu>1, and the displayed twisted Koszul complex is not acyclic over C(hbar).

One may additionally check that the target top class maps nontrivially: its source representative is kappa dx wedge dy, whose reduction in the critical quotient is nonzero. The same hbar-adic argument prevents its generic localization from vanishing. This injectivity is not needed for the lower bound.

## 4. The changed polarization and exact scope

After full Fourier of N, use the operators u=(delta_r,delta_s) and p=-(P,Q), with [p_i,u_j]=delta_ij. The mixed coordinate pair above is

    u'=hbar*u+C*p+C*a.

Over C(hbar), it extends to a symplectic Weyl change by taking p'=hbar^(-1)p. Symmetry of C gives [u'_i,u'_j]=0, while [p'_i,u'_j]=delta_ij and [p'_i,p'_j]=0. Its linear part does not preserve span(u_1,u_2), so it leaves the stabilizer excluded by the preceding compatible-polarization packet. The affine translation C*a only chooses the critical fibre.

The new calculation says that this natural nonsingular mixed quadratic family cannot inherit Koszul acyclicity from the original polynomial de Rham complex when mu>1. It does not merely leave that acyclicity unproved: it produces at least mu-1 independent top cohomology classes over the rational parameter field.

"Generic" here means over C(hbar). No assertion about specialization at every individual nonzero complex value of hbar is needed or made. Such a specialization statement would require a separate base-change argument. The result covers every nonsingular symmetric C and every target value in the stated finite-sheet open set, with hbar retained as an indeterminate.

The broader lower bound is dimension-independent and compatible with the actual three-variable control. It does not provide a positive plane gate. The bounded Stafford repair has now stopped twice for exact reasons: preserving the original Koszul operator plane blocks its Bernstein-monic preparation, while the displayed nonsingular quadratic family outside that plane has nonzero defect cohomology if mu>1. A different support theorem or a new exceptional mixed complex would need a separate actual-source proof; no such producer is supplied here.

## 5. Evidence and provenance

This is an algebraic proof, not a finite computation. No checker was written or run. Standard inputs are regular-sequence exactness in a polynomial Cohen-Macaulay ring, the long exact cohomology sequence, flat localization, and the one-variable calculation printed above. The Keller D-module conventions and actual full de Rham adapter are in the previously frozen packet with its primary-source provenance. No external stationary-phase theorem, regular-holonomic preservation theorem, or claim about behavior at infinity is used for this lower bound.

Independent audit requested: regular-sequence hypotheses, every cohomology index, the hbar-injectivity argument, linear independence after localization without finite generation, target Gaussian cohomology, the actual module comparison, and the restriction to the rational parameter field.
