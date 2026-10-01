# Independent Luna MAX proof audit: source-faithful monomial descent

VERDICT: PASS

REVIEWED SCOPE
The divisibility theorem for every d with A,B in C[u^d,c], the equality h=g_common, the actual-source ring-preservation bridge, and the valuation consequences h|s and h=1 in the normalized pole-order chart. This is an actual-source primitive reduction only; it is not a JC2 closure.

FIRST BAD BRIDGE
None found under the frozen complete-chart and common-frame hypotheses.

FROZEN INPUT CHECK
Every digest named in the candidate freeze recomputes. The base is ea9c51eeacaab091544b570d9080772650e4ca65; candidate result SHA-256 is 223694221227259d4b10ae4f8ab6bb10350232bf7e1c596d33ae222a0a1f0355; the exact uncommitted addition patch SHA-256 is 655750ea500a0e844cfcc7a843386ac5144fc99d4bd2a45dac74483d8b820fb7. The verifier runs and its bounded deck/Jacobian/mutation controls pass; these checks corroborate formulas and are not the proof.

PROOF RECONSTRUCTION
Write F=C(c), E=C(u,c), L=C(x,y), K=C(P,Q), with q,e>=1 and n=q+e. The source map gives u^q=1/x. Since x is a coordinate, T^q-x is Eisenstein at (x) in C[x,y]; hence [E:L]=q and E/L is cyclic, with the displayed deck action D_zeta. The Keller Jacobian makes L/K finite; hence E/K is finite, so Aut_K(E) is finite.

Fix d>=1 with A,B in C[u^d,c]. For eta^d=1 let H_eta(u)=eta*u, H_eta(c)=c. It fixes A,B and K. Invariance differentiated in u,c gives
  J(A,B)(eta*u,c)=eta^(-1) J(A,B)(u,c).
Comparing with J(A,B)=-q*kappa*u^(e-1) yields eta^e=1; thus d|e.

The deck action is
  D_zeta(u)=zeta*u,
  D_zeta(c)=zeta^(-n)c+beta(zeta^(-1)/u)-zeta^(-n)beta(1/u).
Substitution fixes x,y, hence K. Both H_eta and D_zeta lie in finite Aut_K(E). Their commutator fixes u and has c-multiplier one, so is c -> c+t(u). A nonzero such translation has infinite order in characteristic zero. Thus H_eta commutes with the deck group and preserves L=E^(mu_q); call its restriction sigma.

Because sigma fixes R=C[P,Q], it extends to the integral closure N of R in L and permutes its height-one primes. It sends x to a*x, a=eta^(-q), so it preserves the sign of v_T(x) at every prime T. The common-frame premise says every missing height-one prime has v_T(x)<0; at every height-one prime in X=Spec(S), x is regular and v_T(x)>=0. Therefore sigma permutes exactly the retained source DVRs. Since S=C[x,y] is a UFD,
  S = intersection_{height(p)=1} S_p inside L.
The open immersion X->Spec(N) identifies these local DVRs with the retained ones, so sigma(S)=S. The complete-boundary hypothesis is essential here: sign preservation at only one missing prime would not preserve the intersection defining S.

Now sigma(x)=a*x and sigma(y)=a^(-1)y+r(x): the difference lies in C(u) intersect L=C(x), by the deck fixed field, and lies in S by sigma(S)=S, hence r in C[x]. Sigma has finite order. If a!=1 it fixes (x,y)=(0,r(0)/(1-a^(-1))). Since sigma fixes P,Q, differentiating (P,Q) o sigma=(P,Q) there and using the invertible Keller differential forces Dsigma=Id, contradicting its x derivative a. If a=1, sigma is (x,y)->(x,y+r(x)); finite order in characteristic zero forces r=0. Thus sigma is identity.

For every eta^d=1, sigma(x)=x implies eta^q=1 and hence d|q. Then eta^n=1 and sigma(y)=y implies beta(eta^(-1)/u)=beta(1/u); coefficient comparison gives d|j for every nonzero beta coefficient b_j. This proves the stated all-d divisibility.

Set g_common=gcd(q,e,{j:b_j!=0}), with g_common=gcd(q,e) for beta=0. Applying the all-d theorem to d=h gives h|g_common. Conversely, every eta^g_common=1 fixes x and y under H_eta, so fixes A,B and yields A,B in C[u^g_common,c]. The tower F(A,B) subset F(u^g_common) subset F(u) gives g_common|h. Therefore h=g_common. This g_common is not the chart stabilizer g_stab=gcd(q,{q+e-j:b_j!=0}) from source admission; the two must not be identified.

VALUATION AND FIELD BOOKKEEPING
All H_eta for eta^h=1 restrict trivially to L, so L is contained in E^(mu_h)=C(u^h,c). At the u=0 valuation, C(u^h,c) has value group hZ; if v_u|_L=s*v_M for the same admitted missing divisor M, the restricted value group is sZ, so h|s. In the normalized pole-order chart q=-v_M(x), while v_u(x)=-q, forcing s=1 and therefore h=g_common=1. This does not imply E=L: [E:L]=q can still exceed one. For an inflated chart with e=s*e_M, the descended exponent is e/h=(s/h)*e_M; no h|e_M or e_chart=e_M inference is valid. If e_M>=2, then e/h>=2, so the descended Jacobian exponent e/h-1 is not zero.

SCOPE / PRESENTATION NOTES
The actual-source corollary must use the chart u=0 lying over the same M whose normalized valuation is v_M; the admitted per-prime chart supplies this. The normalized h=1 statement applies only when q=-v_M(x), not to an arbitrary cover exponent. Rename the candidate's gcd g to g_common in integrated prose to avoid collision with g_stab. These are scope/notation clarifications, not proof gaps.

A dependency-minimized proof of the pole-coordinate sublemma is available from just X=Spec(S) open in Z=Spec(N), normality, and separatedness: if both source coordinates have nonnegative v_M, then S subset V_M=N_M, yielding a map Spec(V_M)->X->Z. Inclusion N subset V_M yields another map Spec(V_M)->Z with the same generic point and closed center M outside X. Separatedness forces the maps equal, a contradiction. For finitely many M, the same nonzero-initial-form kernels in P^1 leave a common linear x with negative valuation at all M. This can replace the BGV affineness input for pole-coordinate existence only; the admitted BGV chart construction and its fixed complementary coordinate remain necessary for the complete charts used here.

CONDITIONAL SUFFIX THAT SURVIVES
The exact descent formulas and the complete source-field distinction survive. In a normalized admitted chart the generic u-parameter is primitive (h=1), while q>1 cover extensions remain possible. No target finiteness, degree bound, selected-cell entrance, U3 closure, or JC2 conclusion follows.

UNNECESSARY DEPENDENCIES
For existence of a common pole coordinate alone, the separatedness/valuation argument above is shorter than the one-prime affine-open argument. It does not replace the chart-admission theorem, common complementary-frame construction, monomial descent premise, or complete-boundary data needed to preserve S.

NON-CLAIMS AND REOPENING CONDITION
No source-to-target ring equality, no identification E=L for q>1, no source automorphism stabilizing R from the frame change, and no JC2 result are claimed. Reopen only if an admitted chart does not place u=0 over the named M, the complete common-frame property is removed, or a claimed valuation normalization changes.

Model provenance: gpt-6-luna MAX was requested; serving identity was not independently queried.
