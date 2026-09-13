# The boundary curve as a polynomial curve: genus budget, conductor and the missing inequality

13 September 2026. **AUTHOR PROOF (Astra one-shot, lane L-D; 332 exact
SymPy checks); independent audit pending.** Outcome: no cusp exclusion and
no smaller Keller pair from curve-theoretic constraints alone; the exact
budget and the missing global implication are recorded. Durable content:

1. **Counting constraints.** With D_0=deg gcd(f',g') and cusp orders h_a,
   the number of source cusps satisfies 1<=N_c<=D_0=sum_a h_a<=p-1, and
   h_a+2<=mu (the local degree at a cusp cannot exceed the Keller degree).
2. **Exact curve budget.** For the primitive polynomial curve
   Gamma=(f,g) (C(f,g)=C(r) from the audited right-factor results),
   2 delta_aff = sum_a h_a(h_a+1) + 2 I_aff = (p-1)(q-1) - sum_(zeta in
   mu_(d_g), zeta!=1) e_zeta, where I_aff sums intersection multiplicities
   of distinct finite branches and e_zeta=q-deg_r(g(z_zeta(r))-g(r))>=1
   measures the infinity separation of the conjugate branches
   f(z_zeta(r))=f(r), z_zeta~zeta r. The separations are not determined by
   the degree pair or the cusp divisor, and the resulting universal bound
   does not improve D_0<=p-1.
3. **Hostile curve.** h=r^4-3r^2+3, f=h^2, g=h^3+r^3 (degrees (8,12),
   C(f,g)=C(r)): one ordinary cusp and 24 ordinary nodes, unique infinity
   branch with Puiseux pair (4,21), delta budget 1+24+30=55; degree
   semigroup <8,12,15> with 25 gaps, local infinity semigroup <4,21> with
   30 gaps. Field equality does not supply the ring equality needed for
   Abhyankar-Moh-Suzuki. This curve satisfies every hypothesis of the
   failed curve-only implication; it is the boundary of the (32,48)
   near-Keller control, not a Keller counterexample.
4. **Fold and conductor identity.** For the reduced implicit equation
   Gamma(F,G) of the boundary curve, Gamma(F,G)=w^2 H with
   H(r,0)=-(kappa/2) Gamma_T(f,g)/f'; at an isolated cusp the residual
   intersection multiplicity is h_a(h_a+1), the branch Milnor number; it
   adds no independent obstruction, and the near-Keller control satisfies
   the identity with complete descent while failing the determinant at w^2.
5. **Second end.** No opposite boundary divisor maps onto the same
   component Gamma: its defining equation has Q-degree p, exceeding the
   primitive-y norm numerator bound p-1. Other opposite components remain
   possible and their intersections with Gamma must be retained.

First unsupported step: deriving from the complete descent ideal and the
full Keller identity the strict inequality sum_zeta e_zeta > (p-1)(q-1)
- sum_a h_a(h_a+1); the control has 27<77-2 with the remainder carried by
nodes. Nguyen's degree ratio and the fold intersection supply no
contradictory term. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `c2d54b8e11502038b36f3b736fc7e7c23711afa569cb71126715389c43d38c79`, checker SHA256 `ec76c0fc3c4901c2ef24260e80abb024140e46fbac6285e0c6c418f650cd7c8e` (copied
verbatim as `check_boundary_curve_genus_budget.py`; it corrects a sign
error of the installed SymPy resultant for swapped odd degrees by an
independent Sylvester determinant).

The lane text follows unchanged.

---

# Boundary polynomial curve lane — working candidate

Started 2026-09-13 19:34 UTC. Maximum duration: 55 minutes. Repository inputs are read-only; all lane output is confined to this directory. No delegation or network access.

MODE: DISCOVER, then FALSIFY/REVIEW as warranted.

TERMINAL CLAIM: unrestricted JC2 over C, with all four polynomial inverse identities, or a genuine plane Keller counterexample. OPEN. This lane only addresses the triple-root cubic chart of a degree-sum-minimal hypothetical counterexample.

ESTABLISHED (premises to audit at their cited scopes): polynomial chart F,G; determinant J_rw(F,G)=-kappa*w; complete descent to A; rectangle degree bounds; cusp lemma; trace/right-factor birational boundary parametrization; immersed boundary would yield a smaller polynomial Keller pair.

FIRST GAP: whether genus, infinity semigroup, nonproper-component degree constraints, and the two-ended budget force the derivative gcd of the boundary parametrization to be constant. No such implication is assumed.

FALSIFIER: a primitive polynomial plane curve satisfying all hypotheses actually used by a proposed curve-only implication, with the required cusp types and a consistent genus/infinity budget. Such a curve is not a Keller counterexample. Exact chart and finite descended controls must distinguish local determinant identities from complete descent.

FORBIDDEN INFERENCES: embedding from primitivity; zero strata from saturation; finite-row descent/determinant agreement from exact complete agreement; local cusp exclusion from descent; global sheet counts from boundary normalization alone; curve degree-pair restriction from a theorem whose source-degree hypotheses have not been checked; terminal progress from a fixed pair or finite computation.

CHECK: verify the slice-divisibility controller dictionary algebraically; derive exact numerical curve constraints; audit applicable local source statements without web access; construct and certify hostile polynomial curves; verify all displayed computational identities with check_candidate.py.

## Predictions recorded before computation

P1. Slice divisibility is an exact membership test for A, but places no additional condition on a fixed local cusp germ away from the other chart end. Its positive part has the controller's stated total-degree bound using both rectangle bounds.

P2. A primitive polynomial curve with one place at infinity can have ordinary cusps with nondividing degrees (8,12). Consequently primitivity plus one-place geometry does not justify applying the embedding conclusion of Abhyankar–Moh–Suzuki.

P3. The genus formula accounts for cusps and other finite singularities; a contradiction requires a new lower bound for infinity delta or another global restriction. A control's exact deltas will test any asserted lower bound before it is used.

P4. The determinant/chart hostile control admits cusps because it fails complete descent; its finite descended approximants agree with arbitrarily many prescribed determinant rows while failing exact constancy. They must not be excluded by any claim based only on these rows.

P5. The second end over the nonproper component is not determined by the polynomial boundary parametrization alone. Counts from the two-ended dictionary are to be retained exactly, including ramification and local degrees at cusps.

Status: inputs being read; no proof claim made.

## Source audit and notation

Reader: the controller checking whether this bounded lane changes the cusp frontier. Write `d_deg=gcd(p,q)` for the degree gcd and `d_cusp=gcd(f',g')` for the monic derivative gcd; `D0=deg d_cusp`. The same letter d in the supplied setting denotes these different objects. Assume q>p, as in the repository's minimal-counterexample normalization.

Read: AGENTS.md; PLAN.md; docs/target.md; the relevant cusp, descent, trace and two-ended proof-graph nodes; immersed-source-cyclic-keller-reduction.md; local-boundary-cusp-lemma.md; descent-versus-boundary-cusp.md; cubic-actual-field-trace-polynomial.md; two-ended-dictionary-and-global-budget.md; gcd16-corner-normalization-and-controls.md; max-cusp-additions.md; obstruction-catalog-20260913.md, especially A6–A11, A25–A26, A38–A39 and B28–B31. Route/literature audits and the local nonproper-curve literature record were consulted. External statements below are inherited at their local quoted/checked scope; no primary-source/network verification occurred here.

The Nguyen degree-ratio adapter in opposite-terminal-cluster-and-simple-face-exclusion.md, section 1, uses ordinary degrees 4p,4q after a generic linear source normalization. For primitive Gamma its coordinate degrees are exactly p,q, so its normalized multiplier is d_deg. It gives no additional constraint on D0 or the cusp multiplicities. The polynomial curve itself is finite over the f-line and, once primitive, has one place at infinity; this conclusion does not confuse the weaker quoted statement that the whole nonproper set has one point at infinity with a branch count.

## Further named predictions before exact tests

P6 (curve control). Put h=r^4-3r^2+3, f=h^2, g=h^3+r^3. Predict degrees (8,12), primitive field C(f,g)=C(r), derivative gcd r, reduced-derivative Wronskian S(0)=108, and exactly one source cusp, of pair (2,3). At infinity, with t=1/r, set u=f/g, v=1/g. Predict ord(u)=4 and ord(v-u^3)=21, hence the infinity branch has pair (4,21), delta_infinity=30, and total finite delta=55-30=25. The cusp uses only 1 of this budget. Predict that the divided-difference resultant has the form nonzero_constant*r^2*B(r), deg B=48, B(0)!=0 and B squarefree; if confirmed it certifies 24 transverse nodes in addition to the cusp. Failure of the squarefree prediction will be retained as extra intersection multiplicity, not discarded.

P7 (semigroup control). Predict that the degree semigroup of C[f,g] is generated by 8,12,15; the degree-15 element is g^2-f^3. Its gap count should be 25, independently matching the genus calculation. Equality of the entire semigroup will require the proved codimension argument, not finite enumeration alone.

P8 (second end). The actual primitive-y norm identity has A_mu=constant*Gamma_0*product_B Gamma_B^(b_B*d_B), deg_Q A_mu<=p-1. Since deg_Q Gamma=p, predict that no opposite boundary prime B maps onto Gamma and Gamma_0!=Gamma. Other opposite images and their intersections with Gamma remain unrestricted by this argument.

P9 (fold control). For m=h_cusp+1>=2, F=r^m+w and G=r^(m+1)+(m+1)r*w/m have exact determinant -(m+1)w/m, local degree m+1 and discriminant branch G^m-F^(m+1)=0. Predict that its pullback is divisible exactly by w^2, and the residual factor restricted to w=0 has order m*(m-1) in r. This equals the branch Milnor number 2*delta. A claim that this positive intersection contradicts a reduced critical divisor must fail on this exact germ.

## Exact controller dictionary (PROVED HERE)

This verification concerns a source polynomial P, before any chart translation that could change the literal descent ring. Group its original monomials by h=b-2a, and set X=xy^2. Then

    P=sum_h y^h S_h(X),
    S_h(X)=sum_a p_(a,2a+h) X^a.

Since X=c+rw and y=1/w, the h-slice is w^(-h)S_h(c+rw). Distinct h have distinct weight for wt(r)=1, wt(w)=-1, so their negative w powers cannot cancel across slices. Taylor expansion at X=c proves that this is polynomial in r,w exactly when

    (X-c)^h divides S_h(X), for every h>=1.

This is necessary and sufficient; it also reconstructs membership in A directly. For h>=1 write S_h=(X-c)^h T_h. Then y^h S_h=r^h T_h(X), which is polynomial in the generators r,X=xy^2. For h=-k<0, original polynomiality already gives X^ceil(k/2)|S_-k; consequently y^(-k)S_-k is in the ring generated by x and xy, times a polynomial in X. This proves both directions of the controller's A criterion without using an unverified intersection assertion.

The x bound gives deg S_h<=p. Hence every nonzero positive h has h<=p and deg T_h<=p-h. The nonnegative part

    frak_f(r,X)=S_0(X)+sum_(h=1)^p r^h T_h(X)

has total degree at most p. The exact corner [x^p]P=y^(3p) gives T_p=1, so it is monic of degree p in r. Every negative slice vanishes at w=0, so f(r)=frak_f(r,c). Moreover 1<=k<=2p and X^ceil(k/2)|S_-k. These additional negative-slice conditions are retained, not replaced by arbitrary Laurent coefficients. Zero slices impose no nonzero-coefficient hypothesis.

Direct differentiation gives

    J_xy(r,X)=-(X-c)y^2=-r^2/(X-c),
    J_(r,X)(P,Q)=-kappa*(X-c)/r^2,
    J_xy(s,X)=1/(X-c), s=1/r,
    J_(s,X)(P,Q)=kappa*(X-c).

The full transform is

    P=frak_f(1/s,X)+sum_(k>=1) [s(X-c)]^k S_-k(X).

These are rational-coordinate identities on their domains. They do not create a polynomial Keller map in (s,X), and at X=c the displayed Laurent chart has to be interpreted with its original-coordinate dictionary. In particular original finite support is essential.

## Curve constraints (PROVED HERE, using the stated cusp lemma)

The boundary map is finite onto its affine image: r is integral over C[f], and hence C[r] is finite over C[f,g]. Its projective extension has only r=infinity over the line at infinity. The known field equality C(f,g)=C(r) therefore identifies A^1 as its normalization, proves primitive parametrization, and makes the projective degree n=q. Primitivity can also be recovered by one-variable Luroth with polynomial right-factor descent: a proper right factor would ramify at a finite source point, whereas the cusp lemma forces two coprime consecutive local orders there.

For each source cusp a let h_a=ord_a d_cusp. There may be several source cusps, or a cusp and a smooth branch, at the same target point. Count source cusps N_c, not necessarily distinct singular image points. Then

    1<=N_c<=D0=sum_a h_a<=p-1,
    delta_cusp(a)=h_a(h_a+1)/2,
    h_a+2<=mu.

The first lower bound uses global minimality and the immersed reduction. The last uses the local map degree and finite flatness of the actual normalization, not plane-curve genus. Keep also all polynomial restrictions

    gcd(d_cusp,L)=gcd(d_cusp,S)=1,
    deg L<=D0-1,
    d_cusp | kappa+L^2 S,
    S=U'V-UV', U=f'/d_cusp, V=g'/d_cusp,
    deg S=p+q-3-2D0.

The last degree equality follows from distinct degrees of U,V: their leading Wronskian coefficient is (p-q) times the nonzero product of their leading coefficients. No division by an individual value U(a) or V(a) is needed, so all first-row zero strata remain.

Write I_aff for the sum of pairwise intersection multiplicities of distinct local branches at all finite target singular points. The local delta addition formula, with the cusp lemma at every nonimmersed source point, and the genus formula give the EXACT equality

    sum_a h_a(h_a+1)/2 + I_aff + delta_infinity
        = (q-1)(q-2)/2.                                      (G)

In particular a cusp cannot be counted again as a self-intersection. Smooth/smooth, cusp/smooth and cusp/cusp collisions contribute to I_aff with their actual intersection multiplicities. The formula neither assumes ordinary nodes nor injectivity.

For fixed D0,N_c, writing D0=N_c*a+b, 0<=b<N_c, convexity gives

    sum_a delta_cusp(a) >= N_c*a*(a+1)/2+b*(a+1).

Thus this number must not exceed the right side of (G) after subtracting delta_infinity. This is a usable constraint only when the actual infinity characteristic is known.

There are two different semigroups. The pole-degree semigroup

    H_deg={deg_r H(f,g): H(f,g)!=0}

has finite complement in the nonnegative integers; its number of gaps equals dim_C(C[r]/C[f,g]), namely the TOTAL affine delta in (G). This follows from the degree filtration: each degree contributes one normalization basis vector, and contributes a subring vector exactly when that degree occurs. The local value semigroup at the projective infinity branch instead has number of gaps delta_infinity. Its starting coordinate orders in u=f/g,v=1/g are q-p,q, with subsequent cancellations required; it is not obtained by declaring the pole degrees p,q to be local vanishing orders.

Abhyankar–Moh–Suzuki needs the ring equality C[f,g]=C[r] (an embedding). Field equality only proves normalization and leaves a positive affine delta. Applying its divisibility conclusion under field equality is the first false curve-only implication; the explicit control below satisfies every premise of that weaker implication.

## Conductor and fold prediction before the next computation

P10. For the reduced implicit equation Gamma(S,T), monic in T, predict the polynomial identity

    C_gamma(r):=Res_z((f(z)-f(r))/(z-r),(g(z)-g(r))/(z-r))
              =Gamma_T(f(r),g(r))/f'(r).

For an exact primitive chart pair with J_rw=-kappa*w, write Gamma(F,G)=w^2 H(r,w). Predict

    H(r,0)=-(kappa/2)*C_gamma(r).                    (CF)

The coefficient identity uses precisely rows 0 and 1; the near-Keller control must satisfy it too. This makes it a discriminator of a proposed intersection contradiction, not a new full-descent exclusion.

## Exact infinity-separation budget (PROVED HERE)

The divided-difference resultant C_gamma is nonzero by primitivity. The displayed identity in P10 follows by multiplying (g(r)-g(z))/(r-z) over the p-1 other roots of f(z)=f(r); f is monic and Gamma is monic in T. It is polynomial by its resultant definition.

At a source point on a cusp branch of type (m,m+1), choose a generic linear first target coordinate and a complementary second coordinate. In a parameter with first coordinate t^m, the second coordinate starts with a nonzero multiple of t^(m+1). Multiplying its differences over the m-1 nontrivial m-th roots of unity gives order (m-1)(m+1) for the derivative of the branch equation. Division by the first-coordinate derivative, of order m-1, leaves m(m-1). Every other local branch through the image adds its intersection multiplicity. The ratio Gamma_T/f' is unchanged up to a nonzero constant by an invertible linear target change, so this calculates its order even when f' has a larger order in the original target coordinates. At smooth source points the own-branch contribution is zero. Consequently

    ord_a C_gamma = h_a(h_a+1)
                    +sum_(other branches b at gamma(a)) I(branch_a,b),
    deg C_gamma = sum_a h_a(h_a+1)+2 I_aff = 2 delta_aff.       (C)

Here h_a=0 at a smooth source point. This proves the conductor-degree formula in the exact singularity class supplied by the chart lemma; it does not assume every singularity is an ordinary node. In particular d_cusp^2 divides C_gamma.

There is an exact way to state the infinity budget without inventing missing approximate-root coefficients. For each p-th root of unity zeta, Hensel expansion at r=infinity gives a unique root

    z_zeta(r)=zeta*r+O(1), f(z_zeta(r))=f(r).

Exclude zeta=1. The difference g(z_zeta(r))-g(r) is nonzero, since an identically zero difference would give a nontrivial conjugate fixing C(f,g)=C(r). Let j_zeta be its highest Laurent exponent in r. For zeta^q!=1, j_zeta=q. For zeta in mu_(d_deg) minus {1}, put e_zeta=q-j_zeta>=1. No positive lower bound on j_zeta and no unproved finite cutoff are imposed. Taking degrees in the resultant product gives the EXACT identity

    2 delta_aff=(p-1)(q-1)-sum_(zeta in mu_d minus {1}) e_zeta,
    2 delta_infinity=(q-p-1)(q-1)+sum e_zeta.                  (I)

These e_zeta encode the actual later infinity separations. They are not determined by p,q or by D0. All zero coefficient strata that delay a separation increase the corresponding e_zeta and remain in (I). In particular

    sum_a h_a(h_a+1)+2 I_aff
       <= (p-1)(q-1)-(d_deg-1),
    delta_infinity >= ((q-p-1)(q-1)+d_deg-1)/2.                (IB)

This upper bound is too large to improve the coarse D0<=p-1 in the nondividing noncoprime sector: q>=p+2 and d_deg<p imply (p-1)(q-1)-(d_deg-1)>=p*(p-1). Even a single maximal cusp order p-1 fits this numerical bound. This is a feasibility observation about the inequality, not a construction of such a residual Keller pair.

## Why the fold intersection balances (PROVED HERE)

Write f'=d_cusp U, g'=d_cusp V, F_1=L U, G_1=L V. On the boundary there is a polynomial M with

    (Gamma_S(f,g),Gamma_T(f,g))=M*(-V,U),
    M=d_cusp*C_gamma.

The implicit derivative and its next derivative give

    Hess(Gamma)((U,V),(U,V))=M*S/d_cusp.

Expanding Gamma(F,G) through w^2, and substituting the exact row-one equation, gives

    [w^2]Gamma(F,G)
       =M*(U G_2-V F_2)+(L^2/2)*M*S/d_cusp
       =-(kappa/2)*M/d_cusp
       =-(kappa/2)*C_gamma.

The apparent divisions are performed in C(r) and give the displayed polynomial identities; no evaluation divides by d_cusp(a), U(a), V(a), L(a), or a higher-row value. The constant and linear w coefficients vanish. Since C_gamma is not zero, w^2 is the exact generic multiplicity of the pullback along E.

At a cusp whose image has no additional branch, the residual divisor H=0 therefore meets E with multiplicity h_a(h_a+1)=2 delta_cusp, the branch Milnor number. With collisions, the other-branch intersections are added exactly as in (C). Globally its intersection count along the affine E is 2 delta_aff. Positive residual intersection is compatible with J=-kappa*w: the residual inverse-image curve is not an additional critical divisor. A step identifying those two divisors is false on the exact canonical cusp maps in P9. No contradiction with genus or Milnor number follows from (CF); they count the same defect.

### Oracle discrepancy under investigation (19:49 UTC)

The first full checker run confirmed the controller dictionary, exact and finite-row cusp controls, the (4,10) primitive control, and the (8,12) conductor degree/root multiplicities, but failed the signed equality between the divided-difference resultant and Gamma_T/f'. This is not being ignored: the written product identity predicts equality with the standard resultant convention. Before using (CF) as a signed formula, compare the symbolic result with specialization and an independent Sylvester determinant. Root counts and degrees are insensitive to this sign, but the displayed scalar is not.

The discrepancy is resolved: the installed SymPy 1.14 `resultant` returns -1 for `(z+1,z^3+2)`, whereas evaluation at the root z=-1 gives the standard resultant +1; it returns -1 in the reverse order as well. For the control at r=1 the independent 18-by-18 Sylvester determinant is +791, while the raw lower-degree-first call returns -791. The checker now passes the larger degree first and applies the exact antisymmetry factor (-1)^(mn) itself, with both the linear-root and Sylvester oracles retained. The mathematical product formula (C_gamma=Gamma_T/f') needs no sign repair. Earlier root multiplicities and degree predictions were unaffected. All occurrences of Res in this candidate mean the standard Sylvester/product convention.

## Primitive degree-(8,12) hostile curve (exact control)

Take

    h=r^4-3r^2+3, f=h^2, g=h^3+r^3.

This is the boundary curve of the required near-Keller control, so one control tests both the abstract curve argument and the prescribed descent/row-one data. It is monic, depressed, and has degree gcd four with 8 not dividing 12. Its derivative gcd is exactly r. The transverse cusp expansion is

    ord_0(f-9)=2,
    ord_0(g-27-(9/2)(f-9))=3,
    (U'V-UV')(0)=108.

The primitive field equality has a direct proof. A conjugate z fixing f,g satisfies h(z)=epsilon*h(r), epsilon=+1 or -1. At any place over r=infinity, the first equation gives equal pole orders for z and r. If epsilon=-1, the second equation gives z^3-r^3=2h(r)^3, whose two sides have incompatible pole orders. Thus epsilon=1 and z^3=r^3. Writing z=omega*r, omega^3=1, comparison of the r^4 coefficient of h(omega*r)=h(r) forces omega=1. Characteristic zero gives field degree one. The exact polynomial gcd oracle independently returns z-r.

At infinity put A(t)=1-3t^2+3t^4. The exact projective-coordinate identities are

    u=f(1/t)/g(1/t)=t^4 A(t)^2/(A(t)^3+t^9),
    v=1/g(1/t)=t^12/(A(t)^3+t^9),
    v-u^3=t^21*(2 A(t)^3+t^9)/(A(t)^3+t^9)^3.

Thus the projective infinity branch has pair (4,21) and delta 30. It is important to remove v's initial cube of u: treating (4,12) as a final characteristic pair would be wrong.

The standard divided-difference resultant has degree 50, is divisible by r^2 exactly, and its quotient B(r) has degree 48, B(0)!=0, gcd(B,B')=1. These are exact polynomial gcd/resultant certificates, reproduced in the checker with its independent sign oracle. The point r=0 contributes conductor order 2 and no additional branch. At every other conductor root the parametrization is immersed and the conductor order is 1, so it has exactly one transverse partner. Hence there are precisely 24 ordinary nodes. The complete genus count is

    delta_aff=1+24=25,
    delta_infinity=30,
    25+30=(12-1)(12-2)/2=55.

The pole-degree semigroup contains 8,12 and 15 because

    g^2-f^3=2h^3 r^3+r^6, deg(g^2-f^3)=15.

The semigroup generated by 8,12,15 has Apéry set modulo 8

    (0,57,42,27,12,45,30,15),

with 25 gaps and conductor 50. Since the full degree semigroup also has 25 gaps by the normalization/genus calculation, containment is equality. The local infinity semigroup is instead <4,21>, with Apéry set modulo 4 (0,21,42,63), 30 gaps and conductor 60. The two genera add; they must not be identified.

In the infinity-separation dictionary, the three nontrivial common roots zeta in mu_4 satisfy h(z_zeta)=h(r). Their g differences are z_zeta^3-r^3 with nonzero leading coefficient zeta^3-1, so j_zeta=3 and every e_zeta=9. The other four p-th-root branches have h(z_zeta)=-h(r), giving j_zeta=12. Formula (I) reads 2 delta_aff=77-27=50, an independent explanation of the computed conductor degree.

This curve has every hypothesis of the curve-only inference under attack: primitive polynomial parametrization, one place at infinity, nondividing noncoprime degrees, precisely the chart-allowed cusp type, the Nguyen numerical degree ratio, and consistent genus/semigroup data. It is not asserted to be a nonproper component of a genuine Keller map; that would require the missing full source construction. It refutes the inference that the listed curve constraints imply immersion, not the full Keller statement.

## Complete source controls and their missing hypotheses

The exact max-branch family F_inf=f+alpha*w, G_inf=g+alpha*(q/p)*r*w, with f'=p*d_cusp and g'=q*r*d_cusp, has J=-alpha^2(q/p)w for every centred divisor, including all repeated-root strata. Its first component has the original pole alpha/y. For each N>=0 the polynomial S_N in the supplied note replaces w and produces original polynomials respecting the rectangle and row bounds when deg d_cusp>=N+2. Their exact determinant is

    -kappa*(w+(N+3)a_N r^(N+1)w^(N+2)
                +(N+2)a_N^2 r^(2N+2)w^(2N+3)),
    a_N=(-1)^N/c^(N+1).

The first defect is w^(N+2). Their p,q are consecutive; they refute a degree-independent finite-row argument, not by themselves a noncoprime-specific claim. The checker includes N=0,...,4 and a symbolic quartic divisor, and verifies original polynomiality, the corner, both rectangle bounds and the full displayed determinant.

The repository's exact primitive (4,10) critical-curve control separately shows that the complete determinant J=w can coexist with noncoprime nondividing critical degrees; its x=0 restriction contains y^(-2), so it fails complete descent. It prevents using the coprime degree pair of the preceding max-branch family as a reason to disregard the local/global distinction.

The required (32,48) near-Keller pair is reconstructed using the original polynomial lifts T1,T2 from gcd16-corner-normalization-and-controls.md, formulas (5)–(8). It has the exact curve (f,g) above, both source faces, the rectangles, complete polynomial descent, C(f,g)=C(r), C(r,P,Q)=C(x,y), and after common depression L=1 with

    -108+S=2r(F_2 V-U G_2).

Its determinant is 108w+w^2 J_2(r)+..., with J_2(0)=-1683/8. Direct differentiation of the actual original polynomials gives J_xy(0,0)=-257445/16 and J_xy(1,0)=-1715265/128. It satisfies (CF), which uses only the first two determinant rows, while failing the full Keller identity. Thus neither the genus/conductor calculation nor its fold interpretation exploits the missing higher-row condition.

The literal slice dictionary must be applied before the w-dependent depression. The near control is first checked in the literal ring A; its depressed multiplier and row bounds are then checked separately. No claim that depression preserves A is inserted.

## What the second end over Gamma actually does

**PROVED HERE as a consequence of the banked primitive-y trace theorem.** Let X_norm be the actual finite normalization of C[P,Q] in C(x,y), and let N=U union V be the open two-chart surface. Reserve X for xy^2 in the coordinate dictionary. The trace theorem proves that every prime B in X_norm minus N has

    b_B=v_B(y)>0, v_B(x)<0.

It also gives the nonzero primitive-y constant coefficient

    A_mu=constant*Gamma_0*product_B Gamma_B^(b_B*f_B),
    deg_Q A_mu<=p-1, deg_P A_mu<=q-1.                         (NORM)

Here Gamma_0 is the image of the original affine line y=0, Gamma_B is the reduced image of B, and f_B is its residue-field degree. Distinct B may have the same Gamma_B and all their exponents are added. Since deg_Q Gamma=p, no factor Gamma_B or Gamma_0 can equal Gamma. Thus:

    no opposite finite-target prime lies over the generic point of Gamma;
    the original y=0 line does not map onto Gamma.                       (SE)

This rules out a second missing divisor *over the same component*. It does not prove that there are no opposite divisors, that N=X_norm, or that no opposite image meets Gamma at a cusp. At a generic smooth point of Gamma, the boundary E contributes local degree two with residue degree one. All remaining mu-2 sheets lie in the original plane, are unramified, and have nonzero y. At a cusp of order h, E contributes h+2 sheets locally. Other boundary curves can pass over special intersection points of their distinct images with Gamma; all their local degrees must be retained in the finite-flatness sum.

Nguyen's degree ratio makes the normalized degrees of Gamma_B equal

    ((p/d_deg)*M_B, (q/d_deg)*M_B), M_B>=1.

Let a_axis=deg_x P(x,0), b_axis=deg_x Q(x,0), allowing either to be zero. The primitive source-axis parametrization gives these as the two projection degrees of Gamma_0 (zero exactly when the corresponding coordinate is constant). Applying (NORM) in both coordinates yields

    K_opp:=sum_B b_B*f_B*M_B
       <= min(floor(d_deg*(p-1-a_axis)/p),
              floor(d_deg*(q-1-b_axis)/q)) <= d_deg-1.          (NB)

No ramification index appears in this norm exponent; it is b_B*f_B, not rho_B*f_B. In particular N_opp<=d_deg-1. Without additional literal opposite-face hypotheses the bound d_deg-2 from the GGV corner note is unavailable. This reproduces and sharpens the interpretation of the two-ended counts without attaching an unproved GGV normalization.

## The assembled counts remain feasible

The global Euler/boundary and Picard inputs in the dictionary carry their recorded AUTHOR PROOF dependencies. The following consequences are CONDITIONAL on those inputs at their stated scope, rather than newly promoted theorems. For the pure triple-root edges N_int=0. Put

    W_opp=sum_B rho_B*f_B,
    R_opp=sum_B (rho_B-1)*f_B*delta_B,
    B_opp=sum_(B,z) b_B(z),
    delta_B=(p/d_deg)*M_B,

where the point correction b_B(z) is unrelated to the valuation b_B=v_B(y). If T is the number of geometric Q-poles on the projective generic P-fibre and g_P its genus, the full equations are

    mu=3+D0+W_opp+B_opp,
    T+2g_P=p-D0-1+(R_opp-W_opp)-B_opp,
    1<=T<=mu.                                             (BUDGET)

Thus D0<=mu-3-N_opp and h_a<=mu-2. If N=X_norm is separately proved, then W_opp=R_opp=B_opp=0 and D0<=p-2-2g_P. Applying this sharper inequality without proving finiteness is precisely an old forbidden inference.

If D0=p-1, (BUDGET) forces

    R_opp-W_opp>=B_opp+1+2g_P.

There must then be an opposite divisor of sufficient ramification/degree, and by (SE) its image is another component of the nonproper set. The inequality allows such a divisor; it supplies no contradiction.

A concrete arithmetic witness also avoids relying on a four-sheet model. Use the curve data p=8,q=12,D0=1, together with one opposite component of normalized coordinate degrees (2,3), b_B=f_B=1, rho_B=2 and B_opp=0. Take axis coordinate degrees (2,3), mu=6, g_P=2, two geometric Q-poles of orders 3,3, and y-zero orders 2,2 at those poles. Then

    W_opp=2, R_opp=2,
    mu=3+1+2=6,
    T+2g_P=2+4=8-1-1=6,
    2 + (1*1*2) + (2+2)=8,
    deg_Q A_mu=2+2=4<=7,
    deg_P A_mu=3+3=6<=11.

The pole-degree partition is 3+3=mu. With N=2, n_inf=2 and nu_P=0, the quoted Picard rank is 3, nonnegative. This is only an integer witness to the displayed necessary identities, not a surface, a map, or satisfaction of every repository theorem. It prevents promoting an arithmetic consistency argument into a realizability or exclusion claim.

## Final self-audit and first unsupported implication

VERDICT: FAIL WITH SCOPE for an immersion/exclusion claim based on this mechanism. The terminal JC2 claim and arbitrary cuspidal triple-root case remain OPEN. No smaller polynomial Keller counterexample was constructed.

The exact first false implication in the embedding shortcut is

    C(f,g)=C(r) and one place at infinity
        ==> C[f,g]=C[r].

The primitive (8,12) control has normalization defect 25 and satisfies every premise of that weakened curve-only shortcut while refuting its conclusion. After repairing field equality to normalization, the genus and fold arguments survive as the identities (G), (I), (C) and (CF). They provide necessary constraints, not immersion.

The exact first unsupported global step is now:

    the complete finite descended Keller pair forces an infinity-separation
    or opposite-end restriction incompatible with
    sum_a h_a(h_a+1)+2 I_aff
       =(p-1)(q-1)-sum e_zeta, with D0>0.

No such additional restriction has been produced. In particular the claimed inequality needed for a genus contradiction would be

    sum e_zeta > (p-1)(q-1)-sum_a h_a(h_a+1),

which contradicts (I) for an actual curve, but is not forced by the supplied degree ratio, cusp lemma, or counts. The (8,12) control instead has 27<77-2, with the gap accounted for by its 24 nodes. The local fold/Milnor substitute supplies exactly the conductor already counted in genus; it does not add an independent positive term.

The complete determinant and global finite-support descent distinguish the actual Keller hypothesis from the supplied hostile controls. Neither the exact Jac=w controls that fail A-membership nor the near-Keller control that fails row two is a counterexample to that full hypothesis. Constructing an all-hypothesis counterexample to the complete Keller claim would itself solve the terminal mission negatively. The controls here satisfy every hypothesis actually used by the failed curve-only or local intersection implications, with the omitted global condition identified explicitly.

REOPENING CONDITION: a proved new restriction using the complete original polynomial pair and the full descent ideal, including the coupling at t=rw=-c (X=0), that constrains the actual infinity separations or excludes the remaining distinct opposite components. Alternatively construct the full polynomial cyclic/replacement coordinates at a cusp and prove their constant Jacobian, strict ordinary degree loss and noninvertibility. An embedding theorem, additional finite rows, or a genus restatement supplies none of those premises.

No repository file has been modified and no state-changing git command was run. A read-only revision query observed branch chris at 1fc906a7448e459430cf5518c5413ee587bb83e4. Source files can be concurrently updated by the controller; this lane's inputs are the read contents named above. No model, agent or external network was invoked.

## Input fingerprints captured during final audit

Read-only SHA256 snapshots; no repository claim state is updated.

```text
1eb93951851efcf5169cd90e67a2bd777fbb6148c8ca15936526782f439b289c  AGENTS.md
93819464a6bbf9d907792e7f422f82ec56aee58ca887516c158d81e8294ffd15  PLAN.md
046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab  docs/target.md
4a79864b62f5328d73f84d4121210bd91c6e1ca20a7c9a90cb98c3b9ff47878f  docs/proof-graph.yaml
647f54a9eb34d0f66b52764a7dd9404596a729f04fabf47bff9ae1597d0f5779  research/general-pq-carry-20260911/local-boundary-cusp-lemma.md
8e5124a2c79619860190ce033e1a8f4e62c4b7bec4b53a19e879cbdbc60d38fa  research/general-pq-carry-20260911/immersed-source-cyclic-keller-reduction.md
310233dbf99b4a68cab02791ce42261c53dc4e1de80b352f1c3993d33d75ff0f  research/general-pq-carry-20260911/descent-versus-boundary-cusp.md
dd141b3f12d4be827e1030ff15f8e976edfb5c16f846c6e173e74e7e22717472  research/general-pq-carry-20260911/cubic-actual-field-trace-polynomial.md
9ae5c0d216668f60c87ce32f725043c334a320588d9f043811afbb996e4fa803  research/general-pq-carry-20260911/two-ended-dictionary-and-global-budget.md
ecdd1cb0643f5dc38861c81b8f9f5b1d7986ccd5d99818d9fb2c1b4fd8f04edf  research/general-pq-carry-20260911/gcd16-corner-normalization-and-controls.md
936aee6b83b115fddcb62b44bafdec3fe31cdf1cafb0b9406e83582fda76d969  research/general-pq-carry-20260911/obstruction-catalog-20260913.md
b200a6dc85e781bc1f9639ab05823ef733af7b23798351bdc9e41efaa95b9627  research/general-pq-carry-20260911/opposite-terminal-cluster-and-simple-face-exclusion.md
20610fe5922704549b36bf3e31138773c3b465e97caa14b5c26630e62b47c45d  max-cusp-additions.md
```

## Verification and delivery

The final checker returned exit status zero with **332 exact checks and no failures** under Python 3 / SymPy 1.14. Checked scopes: the complete slice dictionary and coordinate signs; a genuine automorphism with all four inverse identities; symbolic and repeated-root cusp divisors; all prescribed approximant determinant terms for N=0,...,4; the primitive noncoprime (4,10) chart; the degree-(8,12) curve's primitive field, conductor, node multiplicities, infinity cancellation and both semigroups; canonical local folds for m=2,...,8; complete near-Keller descent, faces, fields and first failed determinant row; the conductor/fold identity by a separate truncated-substitution implementation; Laurent controls; and the explicitly arithmetic two-ended witness. No actual-source applicability is inferred from a finite control.

The written arguments received a self-audit in this run. No independent review is claimed. The exact resultant-backend sign discrepancy and its independent correction are documented above and tested in check_candidate.py. Verification output is check.log, confined to this same scratch directory.
