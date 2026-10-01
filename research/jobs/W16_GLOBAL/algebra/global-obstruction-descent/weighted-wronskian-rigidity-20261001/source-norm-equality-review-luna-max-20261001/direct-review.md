# Independent audit: direct partial-fraction proof of source-norm equality

**VERDICT: PASS WITH SCOPE.** The dependency-minimized argument proves (N'=\Delta T/h) directly for every fixed nonzero weight pair whose (W) has positive x-degree; for the actual weights this gives the stated full-source identity. It handles repeated (W), empty source fibers, and degree drops at the degree actually present. It supplies no JC2 closure or source selector.

**Frozen provenance.** Base `55038c04e507f5b7b201ee8798cd4d6ddd3652f2`; addition patch SHA-256 `9af010e30cf37f6c26c1119010324c78c2488e9cce5349f65c281f5e5b6eeeb4`. Candidate SHA-256 `c4429c65af993c12ace7c9cddce21feadafeaa71f27888b839179355900eb70f`; source freeze `92526b42d7f05ba222ab300e77f240b0b2e6bd5193e795f8fd38c68679c4483a`. The listed verifier and prior arbitrary-degree packet matched their frozen hashes. Requested invocation: gpt-6-luna, MAX; serving identity was not independently verified.

## Proof reconstruction

For fixed (a,b\ne0), write (W=aPQ_x-bP_xQ), (V=aPQ_y-bP_yQ), (f=P_x,g=P_y), and (r=\deg_xW\ge1). The same leading-term argument works for every fixed weight pair, not just ((n,m)): (V_x-W_y=(a+b)\kappa), (P_xV-P_yW=a\kappa P); if the leading coefficient (h(y)) of (W) had (h'\ne0), (V) would have term (h'x^{r+1}/(r+1)), producing an uncancelled (x^{n+r}) term on the left. Thus (h\in\mathbb C^*\).

The polynomial matrix identity ((V,-W)^t=\kappa DF^{-1}\operatorname{diag}(a,b)(P,Q)^t) has determinant (ab\kappa\in\mathbb C^*\), so ((W,V)=(P,Q)). The cokernel of multiplication by (V) on (\mathbb C[y][x]/(W/h)) is therefore the same finite (\mathbb C[y])-module (S/(P,Q)) presented by multiplication by (Q) modulo monic (P). Smith normal form over each (\mathbb C[y]_{(y-\beta)}) identifies determinant valuations with the module length. Hence (N=cR_0) for a nonzero constant (c\in\mathbb C^*\), including the empty-fiber/unit-ideal case, and (N'/N=R_0'/R_0\).

Over (K=\mathbb C(y)), (P) is squarefree: a repeated irreducible factor divides both (P_x) and (P_y) (by Gauss's lemma and differentiation), contradicting (J=\kappa\ne0\). Also (\gcd(P,Q)=1\), since a shared source component would make the Jacobian vanish on it. From (W\equiv-bP_xQ\pmod P) it follows that (\gcd(P,W)=1\). The exact identity (P_xV-P_yW=a\kappa P) then says (V^{-1}\equiv f/(a\kappa P)\pmod W\), with every denominator invertible in the indicated finite algebra. This remains valid for repeated factors of (W), since only (P,W) coprimality is used.

Let (L_P,L_W) take the top coefficient of the remainder modulo monic (P) and (W/h). Because (f/(PW)) is a proper fraction of order (O(x^{-r-1})), its (x^{-1}) coefficient vanishes. Coprimality gives the unique proper partial fractions (f/(PW)=A/P+B/W), with (A\equiv f/W\equiv-1/(bQ)\pmod P) and (B\equiv f/P\pmod W). The (x^{-1}) coefficients of the right side are (L_P(A)) and (L_W(B)/h), respectively; hence (L_W(f/P)/h=L_P(1/Q)/b\). No squarefreeness of (W) enters these remainder identities.

The inverse-multiplication identity (L_W(1/V)=T/N) now gives
\[
\frac{\Delta}{h}\frac{T}{N}
=\frac{ab\kappa^2}{h}\frac1{a\kappa}L_W(f/P)
=\kappa L_P(1/Q).
\]
Since (P) is monic and squarefree over (K), differentiating (R_0=\prod_{P(\xi,y)=0}Q(\xi,y)), with (\xi'=-P_y/P_x), gives (R_0'/R_0=\kappa L_P(1/Q)). This proves (N'/N=(\Delta/h)(T/N)), and multiplication by nonzero (N) yields the polynomial identity (N'=\Delta T/h). It also works when (R_0,N) are nonzero constants; the norm comparison and rational identities do not insert fictitious zeros.

For the stated transport (X=h^{1/r}x), (W_{new}=W(h^{-1/r}X)) is monic and (V_{new}=h^{1/r}V(h^{-1/r}X)). Directly, (N_{new}=hN) and (T_{new}=T): the inverse element gains the factor (h^{-1/r}), while its top (X^{r-1}) coefficient gains another (h^{-(r-1)/r}). Thus (N_{new}'=\Delta T_{new}), with the transported cofactor determinant retained. This is a coordinate transport, not a new polynomial source.

## Scope and nonclaims

The proof uses only the complete source pair, its constant Jacobian, the finite cokernel module, and exact partial fractions over (\mathbb C(y)). No degeneration in the weight parameters, generic-degree specialization, equilibrium enumeration, or prior arbitrary-degree result is needed. The original input remains a correct longer derivation but is no dependency. The result removes the norm quotient for all mixed (W); it does not imply a low-degree bound, a separated frame, a forbidden character, or JC2.
