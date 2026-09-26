# The actual Keller lift, both division indices, and the operator boundary

9 September 2026. RECONSTRUCTED AND REUSED from the audited DC2 arguments, not a novelty claim. Complete author arguments below; independent review pending. Original JC2 is not proved here. Write W=A_2(C)=D(C[x,y]) to distinguish the Weyl algebra from the finite normalization A. Let R=C[P,Q], S=C[x,y], K=Frac(R), L=Frac(S), mu=[L:K], and det J(P,Q)=c in C*.

## 1. Full CCR and actual order expansion

Set

    D1=(Q_y partial_x-Q_x partial_y)/c,
    D2=(-P_y partial_x+P_x partial_y)/c,
    B=C<P,Q,D1,D2> subset W.

Then D1(P)=D2(Q)=1 and D1(Q)=D2(P)=0. The commutator [D1,D2] kills P,Q; multiplying its coefficient row by the invertible polynomial Jacobian proves it is zero. Multiplication operators P,Q commute. Thus ALL CCR hold, not merely the two diagonal commutators. Simplicity of the characteristic-zero abstract Weyl algebra makes its map onto B injective.

The two order-one symbols of D1,D2 are an invertible S-linear change of the ordinary momentum variables. Consequently

    W=direct_sum_(i,j>=0) S D1^i D2^j
     =direct_sum_(i,j>=0) D1^i D2^j S.                    (O1)

Existence follows by subtracting the expansion of the top order symbol and inducting on differential order. Independence follows by taking the highest nonzero symbol. Moving a coefficient through a D changes order by one, proving the second expansion too. These are actual finite expansions in the original algebra.

For any abstract Weyl operator T=sum a_alpha(r,s) partial^alpha, the forward lift has the same differential order as T: coefficient substitution is injective by algebraic independence of P,Q, and the symbol-variable change is invertible over S. Thus a preimage of x or y under an onto lift must have order zero. It is a polynomial g_i(r,s), giving g1(P,Q)=x and g2(P,Q)=y. Injectivity of coefficient substitution then gives P(g1,g2)=r and Q(g1,g2)=s separately. Conversely those polynomial inverse identities recover every source multiplier, and the invertible frame recovers partial_x,partial_y. Therefore the lift is an automorphism if and only if the original plane map is one.

## 2. Both exact division indices

The extensions of the target coordinate derivations to L commute, by uniqueness in a finite separable field extension. Form the actual differential Ore rings

    O_K=K[D1;D1][D2;D2],  O_L=L[D1;D1][D2;D2].

The repeated notation means coefficient derivation followed by its Ore variable, with D1D2=D2D1. They sit inside Q(W). Their quotient division rings are Q(B) and Q(W), respectively: (O1) and inversion of nonzero source or target polynomials prove this, without a finite-generation assertion for W over B.

Choose a K-basis c_1,...,c_mu of L containing 1. Ordered PBW gives O_L free as a RIGHT O_K-module with this basis. If a relation sum c_j q_j=0 holds over Q(B), clear one common RIGHT Ore denominator to reduce it to that PBW independence. Thus the c_j remain right-independent over Q(B). Their right Q(B)-span V is stable under left multiplication by O_L, since O_L is already spanned on that side as a right O_K-module. Each nonzero such left multiplication is an injective endomorphism of the finite-dimensional right vector space V, hence surjective. Its inverse also preserves V. Since 1 is in V, every element of Q(O_L) belongs to V. The reverse containment is immediate. This proves

    [Q(W):Q(B)]_right=mu.                                (O2)

For the LEFT statement, move coefficient fields to the right in PBW order. The top-order triangular commutation proves that the same c_j form a free left O_K basis. Clear common LEFT Ore denominators for independence. Their left Q(B)-span is stable under right multiplication by O_L; finite-dimensional injectivity again permits all inverses. Therefore

    [Q(W):Q(B)]_left=mu.                                 (O3)

This is the Keller specialization of DC2's Theorem P, not a new unaddressed division-index conjecture. Knowing the integer mu or its equality on both sides does not bound it by one. Lauritzen-Thomsen, arXiv:1508.02499v1, Proposition 4.2 gives the general finite left/right bounds, not this equality for arbitrary endomorphisms. Their Theorem 4.3 is the separate birational-to-automorphism consumer.

## 3. The actual generic vacuum quotient and a slice complex

Choose t=(r0,s0) in the explicitly constructed finite-etale open of proof.md, so the original fiber is mu distinct points. Let

    I=W(P-r0)+W(Q-s0),
    M_t=W/(B+I),
    Delta_t=B/(B(P-r0)+B(Q-s0)).

These are left B-modules; B+I is stable under left B multiplication. The right-coefficient expansion (O1) identifies

    W/I = direct_sum_alpha D^alpha (S/(P-r0,Q-s0)).

The coefficient quotient is C^mu with its point idempotents. Left D_i raises the corresponding D exponent. Left P-r0 and Q-s0 lower it with the usual negative integer factors, by the CCR. Thus W/I is exactly mu copies of Delta_t. The image of B is the diagonal copy, since its cyclic generator 1 is the sum of the point idempotents. Equivalently the nonzero map from the simple delta module is injective, and the displayed expansions identify its image. Hence

    M_t ~= Delta_t^(mu-1).                               (O4)

This proves nonzeroness when mu>1. It is fully compatible with holonomicity, finite length and cyclicity; none of these excludes it.

Translate t to zero and use Fourier convention r -> partial_r, partial_r -> -r, and similarly for s. The delta module becomes O=C[r,s] with ordinary differentiation. The two-term slice complex for multiplication by s-a on O^(mu-1) is

    O^(mu-1) --(s-a)--> O^(mu-1).

Its kernel is zero and its cokernel is C[r]^(mu-1). Thus noncharacteristic slicing can have vanishing Tor/kernel and still a NONZERO slice cokernel. In delta coordinates, coordinate multiplication instead is surjective but has a nonzero kernel; it is characteristic. Neither is the simultaneous slice-surjectivity and noncharacteristic interface used in the old Stafford plane proof. Generic geometry alone does not supply that missing hypothesis.

## 4. The four-variable p-center of the fixed lift

Spread the finitely many coefficients of P,Q and c^-1 over a finite type Z-domain Lambda. At a good closed residue field k of characteristic p, retain the literal polynomial Jacobian identity. The dual frame derivations delta_i preserve k[x,y]. Their p-th iterates as derivations kill P,Q, because delta_i(P),delta_i(Q) are scalars. The invertible Jacobian therefore makes delta_i^[p]=0 on k[x,y].

In the FAITHFUL Weyl algebra, not its nonfaithful polynomial representation, put delta=sum_j a_j partial_j. The order-p top symbol of delta^p is sum a_j^p xi_j^p. The difference

    delta^p-sum_j a_j^p partial_j^p

has order at most p-1 and commutes with x,y: in characteristic p, [delta^p,f]=(ad delta)^p(f)=delta^[p](f)=0. An operator of order less than p commuting with x,y has no positive momentum exponent, by PBW and the nonvanishing of all integers 1,...,p-1. The difference is therefore multiplication by a polynomial. Applying it to 1 makes that polynomial zero. Consequently

    D_i^p=sum_j a_ij^p partial_j^p.                       (O5)

Let X=x^p,Y=y^p,xi=partial_x^p,eta=partial_y^p. The center map is

    (X,Y,xi,eta) |-> (P^p,Q^p,
                     a_11^p xi+a_12^p eta,
                     a_21^p xi+a_22^p eta).             (O6)

These are FOUR algebraically independent center variables. The last two coordinates are an invertible linear frame over k(X,Y). Therefore the generic field degree of (O6) is exactly the degree of the Frobenius-twisted base map. Adding those two independent momentum variables does not change that field extension degree. This is not an arbitrary plane Keller map substituted for a four-variable center map.

Lauritzen-Thomsen, arXiv:1508.02499v1, Theorem 1.7 gives the actual p-center and the PBW bases with exponents less than p. Localizing the center produces a central division algebra of dimension p^4. In the image and ambient centers the same p^4 factor cancels in the left and right dimension towers. Thus the reduced division index equals the center field degree. The ordinary polynomial representation would kill partial_j^p and cannot verify this calculation.

## 5. Fixed-degree specialization, with the finite spread before p

Here is the commutative graph version of the exact-index argument already in DC2. Over Frac(Lambda)(r,s), use the zero-dimensional ordinary graph ideal

    (P(x,y)-r,Q(x,y)-s).

Its standard-monomial basis has size mu. Perform a finite Groebner-basis computation over that rational function field, retaining the expressions of the basis in the original generators, the reverse ideal containment, and all critical-pair reductions. Clear the finite list of coefficient denominators. For denominators that are polynomials in r,s, invert in Lambda a nonzero coefficient ensuring that polynomial remains nonzero after residue specialization. The resulting finite localization Lambda_h and rational target open retain the same leading monomials, all ideal identities, and the same mu standard monomials after every allowed residue specialization. All these choices are made for the FIXED characteristic-zero map BEFORE choosing p; no degree window growing with p is postulated to be uniform.

The specialized graph algebra is the actual generic source algebra. The retained Keller identity makes it separable. Its dimension is mu. Frobenius twisting the coefficients over the perfect closed residue field preserves this dimension. Combining (O5)-(O6) with the p^4 cancellation proves exact specialization of both indices to mu on that finite spread. This is an integration of the audited DC2 graph-elimination argument, not a new proof of arbitrary DC2 and not a producer of mu=1.

The Artin-Schreier plane map (x,y)->(x^p-x,y) has determinant -1 and degree p in characteristic p. It shows why finite-etale triviality over C and bounds chosen before reduction cannot be dropped or interchanged with this calculation.

## 6. Exact consequences and dimension gates

A positive JC2 proof implies automorphy of these Keller lifts and, through HC4's null-pivot classification, the corresponding null-pivot Hessian class. It does not reverse DC2=>JC2 or settle the no-pivot HC4 branch.

An actual plane counterexample would give Psi(x,y,u,v)=uP(x,y)+vQ(x,y). The block Hessian has off-diagonal blocks JF and JF^t and zero lower-right block, so det Hess(Psi)=c^2. For a plane collision a!=b with F(a)=F(b), its gradient has the exact collision (a,0,0) and (b,0,0). The full-CCR Keller lift is then non-surjective by the forward order-reflection argument, without an assumption on an unknown inverse.

The frame, index and p-center arguments generalize with their stated hypotheses; the original three-variable control has index three and is an exact negative test against using them alone to force one. The slice calculation survives in higher dimension too. The genuinely plane-specific producer in this repository is the boundary-budget/half-sheet theorem, not (O1)-(O6). The first operator gap remains an EXTRA original-plane property excluding the explicit mu-1 delta summands or proving actual adapted-slice surjectivity.

No new computation proves these universal assertions. research/check_section_and_center.py checks exact CCR-related frame examples, faithful restricted p-powers, section identities and positive controls. The complete mathematical arguments above, and the cited DC2 predecessors, are essential. No independent reviewer or formal kernel ran.
