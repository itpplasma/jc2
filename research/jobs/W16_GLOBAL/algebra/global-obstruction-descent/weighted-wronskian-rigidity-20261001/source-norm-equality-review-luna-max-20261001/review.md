# Independent audit: full-source norm equality

**VERDICT: PASS WITH SCOPE.** For an actual polynomial Keller pair with positive x-degrees and positive x-degree (r) for (W), the proof establishes (N'=\Delta T/h), where (h=\operatorname{lc}_x(W)\in\mathbb C^*\), using the complete source pair. In the monic-W normalization this is (N'=\Delta T). The result does not give a general W-degree bound, a separated-frame selector, or JC2.

**Reviewed scope.** (P,Q\in\mathbb C[x,y]) are monic in (x), (J(P,Q)=\kappa\ne0); (W=nPQ_x-mP_xQ) has positive x-degree. The auxiliary weighted family (W_{ab}=aPQ_x-bP_xQ, V_{ab}=aPQ_y-bP_yQ) is used only with nonzero scalar weights and positive x-degree. The degeneration (a\to0) is a finite-algebra limit on the same source, not a new Keller map.

**Frozen provenance.** Base `afe4dae52d0806d3060eda3cfd3a45e2977b8fad`; exact addition patch SHA-256 `0b16266ddbd9e8ccf56e8add5e4184c0f02b9194a47e7e092d5a40a4195fcadd`. Candidate SHA-256 `8ac6d0987536ef420df5f7f825d3222e303327c09f34b4a44982850637672cf7`; verifier `69e2affc4e415cdc7c03618a0b871b675598bdf39ebf39bc4482801adb071461`; source freeze `736605e037090e45f3a72f34297de52db9a8927b31a294850f14d57e4ba4b8de`. The pinned arbitrary-degree norm packet and its independent review matched the declared hashes. Requested invocation: gpt-6-luna, MAX; serving identity was not independently verified.

## Reconstructed proof

First, the source identity (V_x-W_y=(n+m)\kappa) and (E(P)=n\kappa P) show the leading coefficient of any positive-degree source (W) is constant: if (W=h(y)x^r+\cdots), then (V_x=W_y+(n+m)\kappa) gives top term (h'(y)x^r), so (V) has top term (h'x^{r+1}/(r+1)). In (P_xV-P_yW), its (x^{n+r}) coefficient cannot cancel, since (P_y) has x-degree at most (n-1); the right side has degree (n). Hence (h'=0). The same argument applies to every weighted pair (W_{ab},V_{ab}) on this source.

Let (w=W/h) be monic and let (L(F)=[x^{r-1}]\operatorname{rem}_w(F)). For squarefree (w), Lagrange interpolation gives (L(F)=\sum_i F(\alpha_i)/w_x(\alpha_i)). Differentiating (N=\prod_i V(\alpha_i,y)), with (\alpha_i'=-W_y/W_x), gives (N'/N=h^{-1}L(D/V)), (D=W_xV_y-W_yV_x=\det d(V,-W)). Clearing (N) makes this a polynomial identity in coefficients and their independent y-derivatives, so it specializes to repeated W factors as well. Also (L(1/V)=T/N), since the inverse multiplication matrix is (\operatorname{adj}(M_V)/N).

For weights (a,b\ne0), (DF\,(V_{ab},-W_{ab})^t=\kappa\,\operatorname{diag}(a,b)(P,Q)^t); the matrix relating these pairs has determinant (ab\kappa\in\mathbb C^*\). Thus ((W_{ab},V_{ab})=(P,Q)). At every common zero, (D_{ab}=\Delta_{ab}=ab\kappa^2). Write (f=P_x,g=P_y,u=Q_x,v=Q_y), (H=f_x/f,z=g/f,S=u/f). With (J_F=DF) and (C_i=J_F^{-1}\partial_iJ_F), differentiation gives (dE_{ab}=A-V_{ab}C_x\pmod{W_{ab}}), where (A=\kappa J_F^{-1}\operatorname{diag}(a,b)J_F). The equality (\partial_yJ_F e_1=\partial_xJ_F e_2) implies (C_y e_1=C_xe_2); it is what makes this a matrix congruence. Since (\operatorname{tr}C_x=0), the two-by-two determinant expansion gives
\[
D_{ab}-\Delta_{ab}=V_{ab}\phi_{ab}\pmod{W_{ab}},\qquad
\phi_{ab}=(a-b)(f_xv-g_xu)+(V_{ab}/\kappa)(f_xu_y-g_xu_x).
\]
Consequently (D/V_{ab}=\Delta_{ab}/V_{ab}+\phi_{ab}) in the finite algebra modulo (W_{ab}), and the norm identity yields exactly
\[
\Theta_{ab}:=N_{ab}'/N_{ab}-(\Delta_{ab}/h_{ab})T_{ab}/N_{ab}=L(\phi_{ab})/h_{ab}=[x^{-1}]\phi_{ab}/W_{ab}.
\]
This use of (L) is in the quotient algebra; it does not require a simple-root formula on a persistent repeated component.

The identities (V_{ab}=zW_{ab}+a\kappa P/f),
\(W_{ab,x}=H W_{ab}+f^2((a-b)S+(aP/f)S_x)\),
\(f_xv-g_xu=\kappa H-f^2Sz_x\), and
\(f_xu_y-g_xu_x=-\kappa H^2-f^2z_xS_x\) follow from (fv-gu=\kappa) and equality of mixed partials. Substitution gives the packet's exact formula (3) for \(\phi_{ab}/W_{ab}\). At (x=\infty), (P/f=O(x), H=O(x^{-1}),z=O(1),z_x=O(x^{-2})), and (W_x/W=O(x^{-1})). When \(\deg_xW_{ab}\ge1\), the first four terms have no (x^{-1}) coefficient. The remaining coefficient
\[
\Omega(P,Q)=-\kappa^{-1}[x^{-1}](z f^2 z_x S_x)
\]
is independent of (a,b). Under the target shear (Q_0=Q+tP), (z) is unchanged and (S\mapsto S+t), so \(\Omega(P,Q_0)=\Omega(P,Q)\).

Choose (t\in\mathbb C) avoiding the finite values for which (\gcd(f,Q+tP)\ne1\), and also avoiding a leading-coefficient cancellation (when (n=m), (t=-1); when (n>m), (t=0)). Such a choice exists: (\gcd(P,f)=1), since any repeated factor of (P\in\mathbb C(y)[x]) divides both partial derivatives and hence the nonzero constant Jacobian; each distinct factor of (f) therefore forbids at most one constant (t). If (f) is constant it imposes no restriction. Then (Q_0) has positive x-degree and constant nonzero leading coefficient, is squarefree over \(\mathbb C(y)\), and (\gcd(P,Q_0)=1\), all by the retained Keller identity.

For (b=1), (W_a=aP(Q_0)_x-fQ_0) has degree (r_0=n+\deg_xQ_0-1\ge1) near (a=0), with constant leading coefficient tending to (-n\operatorname{lc}_x(Q_0)\ne0). For (a\ne0), ((W_a,V_a)=(P,Q_0)); hence the norm determinant (N_a) and (R_0=\operatorname{Res}_x(P,Q_0)=\operatorname{Res}_x(P,Q)) have the same valuation at every (y=\beta): each is the length of the same localized cokernel (\mathbb C[y][x]/(P,Q_0)). Therefore (N_a=c(a)R_0) for a nonzero y-constant, and (N_a'/N_a=R_0'/R_0).

Over (K=\mathbb C(y)), (W_0=-fQ_0) has coprime factors. Hensel lifting over (K[[a]]) splits the finite algebra into the f-block and Q0-block. The f-block may be nonreduced, but (V_0=-gQ_0) is a unit there ((\gcd(f,gQ_0)=1)); its inverse and the coefficient functional stay regular in (a), so multiplication by (a\kappa^2) kills its contribution. Each root \(\alpha\) of (Q_0) is simple and has (f(\alpha)P(\alpha)\ne0). Its lifted W-root satisfies
\[
x_\alpha(a)=\alpha+aP(\alpha)/f(\alpha)+O(a^2),\quad
W_{a,x}=-f(\alpha)(Q_0)_x(\alpha)+O(a),\quad
V_a=a\kappa P(\alpha)/f(\alpha)+O(a^2).
\]
The Q0-block contribution to (T_a/(h_aN_a)) is the sum of (1/(V_aW_{a,x})), so its product by (a\kappa^2) tends to
\(-\kappa\sum_{Q_0(\alpha)=0}1/(P(\alpha)(Q_0)_x(\alpha))=R_0'/R_0). The last equality is the derivative of the resultant; the nonmonic but constant leading coefficient of (Q_0) contributes only a y-constant. This establishes the full limit while retaining all f-block multiplicities.

For every generic nonzero (a) near zero, Θ_(a,1)=\Omega(P,Q_0). Since (N_a'/N_a=R_0'/R_0) and (a\kappa^2T_a/(h_aN_a)\to R_0'/R_0), the limit forces \(\Omega(P,Q_0)=0\), hence \(\Omega(P,Q)=0\). Apply the identity directly to the original weights (a=n,b=m), using the actual positive degree (r), to get (N'=\Delta T/h). No generic-degree statement is specialized across a degree drop.

## Scope and nonclaims

The argument stays on the same actual polynomial source; the weight parameter is only an auxiliary finite-algebra family. It handles empty zero schemes, constant (N), repeated (P_x) blocks, nonmonic constant leading coefficient after the shear, and degree drops by applying the identity at the actual degree. The pinned arbitrary-degree norm proof is consistent and its universal norm identity is independently reconstructed above. No source selector, general low-W bound, prohibited-character producer, or JC2 conclusion follows.
