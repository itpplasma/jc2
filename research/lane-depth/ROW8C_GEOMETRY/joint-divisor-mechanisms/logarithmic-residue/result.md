# Signed logarithmic residues for the two outputs

**Disposition: NARROWED; exact branch ledger, no new source bound.** The logarithmic ratio gives a sign-preserving divisor identity on every actual prime over the same \(\Gamma_3\). Its unweighted and target-weighted residue sums reduce to the existing complete degree and principal-divisor ledgers. A source-dependent weight would need branch values and principal parts not supplied by the current m=7 or m=9 adapters.

## Scope and claim

Fix one hypothetical polynomial Keller pair \(F=(P,Q)\), its unchanged \(\Omega=dx\wedge dy\), and its actual finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\). Let \(\Gamma_3\) be the same rational target component in the reviewed m=7 or m=9 carrier. Let \(\mathcal B_3\) contain **all** actual irreducible primes \(B\) over \(\Gamma_3\), retaining the retained/missing marking and \(\epsilon_B=\operatorname{ord}_B(f_3\circ\pi)\) for a reduced local equation \(f_3\) of \(\Gamma_3\). For each \(B\), use its own normalization \(\bar B\) and finite map \(\bar q_B:\bar B\to\bar\Gamma_3\simeq\mathbb P^1\) of degree \(\delta_B\). Do not identify \(B_0,B_1\); if they coincide, count that map once. No genus-zero claim is used for retained primes; write \(g_B\) for the genus of \(\bar B\).

Set \(\varphi_i=g_i\circ\nu_3\), \(d_i=\deg\varphi_i\), \(Z_i=\varphi_i^{-1}(0)\), and \(h_{i,B}=\varphi_i\circ\bar q_B\). Let \(\Xi_B=\bar q_B^*[\infty]\), with its full multiplicities. For a finite root \(\alpha\) and \(b\mapsto\alpha\), put \(e_b=e_b(\bar q_B)\) and \(m_i(\alpha)=\operatorname{ord}_\alpha(\varphi_i)\). The complete finite zero divisor is

\[
D_{i,B}=\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}e_bm_i(\alpha)[b]
      =3I_{i,B}(Z_i)+T_{i,B}(Z_i).
\]

The second equality is the reviewed marked-prime split: \(I\) records intersections with the named coefficient-three \(M_i\) when present; \(T\) keeps every retained-source, other missing, and resolution-exceptional component with its full coefficient. Locally \(e_bm_i(\alpha)\) is the full contact sum \(\sum_D c_{i,D}I_b(C_B,D)\), not a coefficient-one approximation. The \(\epsilon_B\), residue degrees \(\delta_B\), retained/missing markings, and all other components remain distinct.

**Claim.** For every actual \(B\in\mathcal B_3\), the logarithmic ratio records the signed difference of the two complete branch divisors. It preserves branch signs and infinity terms, but gives no additional numerical source restriction beyond the reviewed per-output divisor ledgers and principal-divisor relations.

## Exact branch-residue identity

Composition of target divisors gives

\[
\operatorname{div}_{\bar B}(h_{i,B})=D_{i,B}-d_i\Xi_B.
\]

Define the meromorphic differential

\[
\eta_B=d\log(h_{1,B}/h_{0,B}).
\]

For every \(b\in\bar B\), its residue is the coefficient of the signed principal divisor

\[
\boxed{\operatorname{div}_{\bar B}(h_{1,B}/h_{0,B})
=D_{1,B}-D_{0,B}-(d_1-d_0)\Xi_B,\qquad
\operatorname{Res}_b\eta_B
=\operatorname{ord}_b(h_{1,B})-\operatorname{ord}_b(h_{0,B}).}
\tag{1}
\]

At a finite \(b\mapsto\alpha\),

\[
\operatorname{Res}_b\eta_B
=e_b\bigl(\mathbf 1_{\alpha\in Z_1}m_1(\alpha)
-\mathbf 1_{\alpha\in Z_0}m_0(\alpha)\bigr),
\]

with both terms retained at a shared root. At every \(b\mapsto\infty\), the residue is

\[
\boxed{\operatorname{Res}_b\eta_B=-(d_1-d_0)e_b.}\tag{2}
\]

This is the signed polar term. It vanishes in m=9 because \(d_1=d_0=4\); it is kept in m=7. There are no other residues. The residue theorem on \(\bar B\), of any genus, gives

\[
\sum_{\alpha\in Z_1}\sum_{b\mapsto\alpha}e_bm_1(\alpha)
-\sum_{\alpha\in Z_0}\sum_{b\mapsto\alpha}e_bm_0(\alpha)
-(d_1-d_0)\sum_{b\mapsto\infty}e_b=0.
\]

Each fiber sum of \(e_b\) is \(\delta_B\) and \(\sum_{\alpha\in Z_i}m_i(\alpha)=d_i\), so this is exactly

\[
\delta_Bd_1-\delta_Bd_0-(d_1-d_0)\delta_B=0.
\tag{3}
\]

Equation (3) is the difference of the two complete divisor-degree ledgers. It does not invoke the missing-prime-only rational-boundary Riemann--Hurwitz formula on retained \(B\)'s.

In m=9, \(g_1=g_0+\kappa\), \(\kappa\ne0\), and \(Z_0\cap Z_1=\varnothing\). On every actual \(B\), the finite residues therefore occur on distinct root fibers. The reviewed pointwise source-Jacobian identity, in its m=9 scope,

\[
e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,
\]

rewrites the positive Z1 and negative Z0 residues without dropping the actual polar orders \(k_i\), full normal term \(\rho_b\), or full residual branch term \(\beta_b\). Summing this signed rewrite is exactly the difference of the reviewed per-index all-root equations
\[
\delta_B(d_1-d_0)=\delta_B(K_1-K_0)
+(\rho_1-\rho_0)+(\nu_1-\nu_0)-(\beta_1-\beta_0),
\]
where \(K_i=\sum_{\alpha\in Z_i}k_i(\alpha)\), \(\rho_i=\sum_{b\mapsto Z_i}\rho_b\), \(\nu_i=|\bar q_B^{-1}(Z_i)|\), and \(\beta_i=\sum_{b\mapsto Z_i}\beta_b\), with each local term retaining its full definition. The identity \(\sum_{b\mapsto Z_i}e_bk_i(\alpha)=\delta_BK_i\) gives the displayed \(K_i\) term. Since \(d_1=d_0\) in m=9, this adds no condition to those equations.

In m=7, \(h_{1,B}-h_{0,B}=c\Delta_B\), \(\Delta_B=P_B-x_*\). A shared root contributes the signed residue \(e_b(m_1-m_0)\); the reviewed line ideal identity locates the common-zero scheme but does not determine this signed excess or the complete \(T_{1,B}-T_{0,B}\). The m=7 Wronskian remains separate: \(\mathcal W_B=u^{a_B-1}\mathcal L_B\), \(\operatorname{ord}_u\mathcal W_B=\rho_B-1\), and \(\rho_B\ge a_B=v_B(x)+v_B(y)\) with every sign retained. Its first nonzero transverse coefficient still has no source-valid divisor bound.

## All-prime and weighted sums

Weighting (3) by every actual \(\epsilon_B\) and summing over \(B\in\mathcal B_3\), with each actual prime counted once, gives

\[
\sum_{B\in\mathcal B_3}\epsilon_B\sum_{b\in\bar B}\operatorname{Res}_b\eta_B=0,
\qquad
\mu=\sum_{B\in\mathcal B_3}\epsilon_B\delta_B.
\]

Grouping by target roots and infinity yields \(\mu d_1-\mu d_0-\mu(d_1-d_0)=0\). In m=9 this is \(0=0\). This keeps every actual prime and residue degree; it adds no bound on \(\mu\), on whether \(B_0=B_1\), or on unmarked primes. It makes no pointwise-fiber claim at singular/conductor points.

For any meromorphic target weight \(\psi\) on \(\mathbb P^1\), write \(\eta_\Gamma=d\log(\varphi_1/\varphi_0)\). Then \(\eta_B=\bar q_B^*\eta_\Gamma\), and

\[
\operatorname{Res}_b\bar q_B^*(\psi\eta_\Gamma)
=e_b\operatorname{Res}_\alpha(\psi\eta_\Gamma).
\]

Summing over all preimages gives \(\delta_B\) times the target residue sum. Polynomial moments \(\psi=z^r\) produce only target root moments and their full infinity-pole residue; they cannot distinguish points in one fiber or constrain the actual cover beyond its degree.

If \(f_B\) is not pulled back from \(\bar\Gamma_3\), the identity \(\sum_b\operatorname{Res}_b(f_B\eta_B)=0\) includes its complete principal parts at every root and every pole, including infinity. The current adapters give no source-derived \(f_B\) with those values and poles computed on each actual \(\bar B\). On a common smooth source resolution \(S\), the surface divisor of \(g_1/g_0\) is the full signed difference \((Z_1^{\rm full}-\Pi_1)-(Z_0^{\rm full}-\Pi_0)\): all retained, missing, exceptional zero components and all poles \(\Pi_i\) remain. These generic surface-divisor residues are distinct from the tangential residues at points \(b\) in (1). For m=9 the complete pole divisors agree; their ratio already certifies the principal relation. The m=7 difference \(g_1-g_0=c(X-x_*)\) has its own full divisor and does not determine the remaining terms.

## Controls, sharpness, and first gap

The reviewed m=9 degree-three curve profile passes (1)--(3): \(d_0=d_1=4\), root multiplicities \(Z_0:(2,1,1)\), \(Z_1:(1,1,1,1)\), one selected simple root in each set with \(e=3\), and every other selected root unramified. Its finite residues total \(-12\) and \(+12\); infinity residues are zero. It also passes full Riemann--Hurwitz and all displayed contact sums. It is a target-curve profile only, not a Keller source or an actual-prime realization, but it falsifies any purported target-only moment obstruction.

The m=7 target control \((p,q)=(z^2,z^3+z)\) has \(p-x_*=0\) at two points where \(h_0=h_1=-1/9\ne0\). There \(\eta_B\) is regular with residue zero. Thus the log ratio does not promote the line scheme to inclusion in either cubic zero divisor. This is consistent with the reviewed full line-incidence identity; it is not an actual-source counterexample.

**Closest existing control:** the complete m=9 source-Jacobian/contact ledger, including every \(k,\rho,\beta,T\), nonroot ramification, and infinity term. **First gap:** a source-derived non-pullback weight or complete branch-incidence vector whose principal parts are known on each actual \(\bar B\), including retained/missing status, all exceptional and other-prime contacts, and infinity. Without it, every target-pullback moment reduces to target data and every arbitrary weight is only the residue theorem with unknown source terms.

**Sharpness:** L2 before, L2 after. The formula sharpens signed branch bookkeeping and removes the candidate mechanism “target-weighted log residues alone force a source bound”; it supplies no explicit quantitative restriction on surviving geometry. No \(T_{i,B}\) bound, all-root triplicity, m=7/m=9 exclusion, parent closure, or JC2 conclusion follows.

**Consumer:** NORMALIZER_DIVISOR_BRIDGE.

**Next test:** On one actual m=7 prime \(B\to\Gamma_3\), compute the complete divisor, all infinity poles, and all resolution corrections of the first nonzero transverse Wronskian coefficient, then test it as a source-dependent weight against \(\eta_B\). Include every \(a_B\) sign and all \(T_{i,B}\) terms. The distinct m=9 test remains to determine whether the two retained marked points lie on the same actual \(B\) and to compute the other root and infinity fibers of that map.

## Frozen evidence

The exact base commit and input path/digest pins are in source-pins.json; candidate and addition-patch digests are in freeze.json.

## Nonclaims

This is a branch-divisor identity and a scoped no-go for target-pullback residue moments. It does not construct an actual source weight, restrict the genus or global ramification of a retained prime, realize the degree-three profile, identify \(B_0,B_1\), bound \(\mu\) or \(T_{i,B}\), prove an m=7/m=9 exclusion, promote a parent node, or address unrestricted JC2.
