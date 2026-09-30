# Independent review: four-bracket linear-separator no-go

VERDICT: PASS

REVIEWER CONFIGURATION: The controller's accepted agent invocation assigned
model `gpt-6-luna` with reasoning effort `max` and `fork_turns=none`. The
serving identity was not independently queried.

REVIEWED SCOPE: For each integer \(d\ge 1\), the explicit embedding and ring
\(I=S\cap\mathbb C[u,z]\) in the frozen candidate admit the stated exact
four-Jacobian representation of \(1\). Consequently an intersection-only
complex-linear functional cannot separate \(1\) from the Jacobians of pairs
in \(I\). This is a scoped mechanism result, not an actual Keller source.

FIRST BAD BRIDGE: none.

EVIDENCE:

1. **Membership in the same intersection.** The pullback in the candidate gives
   \[
   H=2u+2u^2z+u^{6d+2}(1+uz)^2
    =2u\left(1+uz+\tfrac12u^{6d+1}(1+uz)^2\right).
   \]
   Writing the parenthesized polynomial as \(h\), one has
   \(C_0=xH^{2d}=2^{2d}h^{2d}=c h^{2d}\) and
   \(K=C_0-c=c(h^{2d}-1)\). Thus \(H\in u\mathbb C[u,z]\) and
   \(K\in u\mathbb C[u,z]\) (with leading term \(2dcuz\)). Also
   \(y=u^{-3d}+u^{3d+1}(1+uz)\). These divisibilities show directly that
   \(V=yH^{3d}\), \(P_0=xK^{2d}\), and \(Q_0=yK^{3d}\) have polynomial
   pullbacks. The displayed \(H,K,C_0,V,P_0,Q_0\) are source polynomials, so
   all six lie in \(I\). Since \(I\) is a \(\mathbb C\)-subalgebra,
   \(E_N(K),R_N(K)\), every \(A_i\), and each of
   \((A_1/5,H),(A_2/5,V),(A_3/5,Q_0),(A_4/5,P_0)\) lie in that same \(I\).
   No coefficient is left outside a bracket.

2. **Intersection-valued Bezout identity.** With \(Z=t/c\), the finite
   truncation \(\sum_{j=0}^{N-1}(-1)^j\binom{j+2}{2}Z^j\) multiplied by
   \((1+Z)^3\) has constant term 1, vanishing coefficients in degrees
   1 through \(N-1\), and the three stated residual coefficients in degrees
   \(N,N+1,N+2\). Subtracting the displayed quadratic residual gives exactly
   1. Scaling by \(c\) yields
   \(E_N(t)(t+c)^3-R_N(t)t^N=1\) for every \(N\ge1\). Substitution
   \(N=5d,t=K\), and \(K+c=C_0\), gives
   \[
   E_N(K)C_0^3-R_N(K)K^{5d}=1,
   \]
   with both coefficients in \(I\).

3. **Full polynomial one-form identity and brackets.** Put
   \(\omega=2x\,dy-3y\,dx\). Differentiating \(V=yH^{3d}\) and
   \(H=y^2-x^3\) gives
   \[
   (6d+1)V\,dH-2H\,dV
     =H^{3d}(y\,dH-2H\,dy)=x^2H^{3d}\omega.
   \]
   Multiplication by \(C_0H^d=xH^{3d}\) gives \(C_0^3\omega\).
   Direct differentiation of \(P_0=xK^{2d},Q_0=yK^{3d}\) cancels the
   \(dK\) terms and gives
   \(2P_0\,dQ_0-3Q_0\,dP_0=K^{5d}\omega\). Combining these with the
   Bezout identity yields, in \(\Omega^1_{S/\mathbb C}\),
   \[
   A_1dH+A_2dV+A_3dQ_0+A_4dP_0=\omega,
   \]
   with exactly the four coefficients stated in the candidate. Since
   \(d\omega=5\,dx\wedge dy\) and
   \(d(f\,dg)=J(f,g)\,dx\wedge dy\), differentiating the full identity
   proves
   \[
   J(A_1/5,H)+J(A_2/5,V)+J(A_3/5,Q_0)+J(A_4/5,P_0)=1.
   \]
   The product-rule terms from the coefficients are included in these complete
   Jacobians. The formulas are finite polynomial identities for every \(d\),
   with no localization or finite-jet substitution.

4. **Rank and its boundary.** The parity split under \(y\mapsto-y\) is valid.
   The even degrees \(3,12d^2+2d+1,12d^2+14d+3,30d^2+8d+3\) for
   \(H,P_0,A_3,A_2\), and odd degrees
   \(9d+1,18d^2+3d+1,18d^2+15d+3,30d^2+17d+1\) for
   \(V,Q_0,A_4,A_1\), are strictly increasing within their rows for
   \(d\ge1\). Their leading coefficients are nonzero, so the eight functions
   are linearly independent. In this basis the displayed \(\xi\) has four
   nonzero skew blocks and rank 8. Thus \(\xi\) itself is not decomposable.
   But for \(b:\bigwedge^2 I\to S\), \(b(F\wedge G)=J(F,G)\), the identity
   only says \(b(\xi)=1\). The full fiber is \(\xi+\ker b\); the rank of
   this one representative proves neither that the fiber contains no
   decomposable tensor nor that it contains one.

The exact gain over the preceding S-ideal certificate is that, for every
\(d\ge1\), \(1\) lies in the complex-linear span of complete Jacobians whose
two arguments are both in \(I\). This closes the separator based solely on
that linear span: any linear functional annihilating all such Jacobians must
annihilate \(1\).

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: The independence and rank-eight calculation
holds for the displayed lift and its eight-dimensional span. The linear-span
no-go follows from the four-bracket identity independently of that rank
calculation.

UNNECESSARY DEPENDENCIES: No prior geometric realization, imported theorem,
or literature claim is needed for these identities. The candidate's cited
ramification-gap packet, cross-lane L5 lemma, and residue-primitive result are
context only here; their broader conclusions are not assumed. No executable
verifier was run in this review.

NON-CLAIMS: This does not construct a Keller pair or an actual JC2 source, and
does not exclude the late-band family. It proves no statement about all
elements of \(b^{-1}(1)\), and supplies no \(R\)- or \(B\)-terminal or global
U1 conclusion.

REOPENING CONDITION: An argument at this interface must use a valid additional
pair-dependent hypothesis or control the full affine fiber over \(1\); an
intersection-only linear separator is ruled out for this family.
