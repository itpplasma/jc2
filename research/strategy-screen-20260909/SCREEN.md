# Ten JC2 strategies, adversarially screened to three

9 September 2026. Initial mathematical input: `06ebdb543ab77b4a8588f509cc9733a763b68ee3`; pre-write refresh: `97471a3441c53228504dd62a4ca8578400f2368c`. The intervening squareline-deformation and cubic-control-iterate results are preserved. This is a bounded research screen requested by the user, not a terminal proof or a replacement dashboard. `PLAN.md` remains the sole live dashboard.

**JC2 remains OPEN.** The target is exactly `docs/target.md`, including all four polynomial inverse identities, or a genuine plane Keller counterexample. A surviving strategy means that the specific obstruction tests below have not disposed of it; it is not an estimated probability of success. Seven proposed mechanisms are eliminated from this allocation, not seven entire mathematical subjects.

Status convention: the elementary arguments below are PROVED HERE at author level, with independent review pending. Existing reviewed results are identified as repository inputs, not re-certified by this run. The all-degree, global-incidence and global-dynamics producers are OPEN. Exact computer replay is not independent review. No historical novelty is asserted.

## 1. The ten candidates and the screening decision

| ID | Proposed mechanism | Decisive screen / first missing implication | Decision |
|---|---|---|---|
| S1 | Make the full normalization smooth/free, then extend the inverse frame and kill its discriminant | The actual three-variable control has smooth finite free normalization and a genuine lifted-derivative pole. Smoothness and freeness do not supply the plane gate. | ELIMINATE this implication: REFUTED |
| S2 | Exact fiber differential plus constant units, then Hodge splitting or genus zero | The reviewed genus-two closed affine plane curve already has both standalone properties. A mixed Hodge extension cannot simply be split by polarization. | ELIMINATE the standalone-fiber argument: REFUTED |
| S3 | Detect every boundary component by all target-polynomial volume moments | On the complete surface X_(d+1,d), the finite free target subring C[z,w^d] misses the entire resonant congruence class of a nonzero functional. | ELIMINATE finite-subring detection: REFUTED |
| S4 | Escape the coprime nondividing case by longer target automorphisms or a cyclic-root numerator | The target-coordinate minimum includes temporary degree increases; the attractive root numerator is not in the original field. Lower-weight binomial repairs have a positive critical-algebra length. | ELIMINATE these reducers, not every possible source/mixed reduction |
| S5 | Integrate the Hamiltonian sl2 frame by its rank and fixed-point properties | The current reconstruction theorem recovers exactly a Keller pair. Local finiteness/algebraicity is still missing, not supplied by the Lie relations. | PARK: re-encoding, not a new producer |
| S6 | Use zero p-curvature of the inverse coordinate frame to force degree one | Section 2 proves that this vanishing is automatic for every finite separable algebraic extension in characteristic p. The noninjective three-variable control passes it too. | ELIMINATE p-curvature vanishing alone: insufficient information |
| S7 | Obtain Gaussian coercivity from a uniform pointwise inverse-Levi bound and constant determinant | A polynomial shear has determinant one while the least Levi eigenvalue tends to zero. This kills the proposed pointwise estimate, not every possible integrated/domain-sensitive estimate. | ELIMINATE this analytic shortcut: REFUTED |
| S8 | Prove the complete finite inverse-tail identities through universal coefficient-ideal certificates, with an all-degree rule | The finite consumer and universal quadratic starter are exact. No higher-jet-order argument or unproved degree descent is used. The all-degree certificate rule is missing. | SURVIVES; priority 1 |
| S9 | Propagate leading-coefficient information globally across every source and missing divisor of the incidence hypersurface | Local propagation fails, but its witness has a different actual source pole. The genuine global lemma is not refuted. Section 4 closes the autonomous inverse-gradient and ruled-pencil subcases. | SURVIVES; priority 2 |
| S10 | Couple the actual escaping boundary to the zero-thinness eigenvaluation, retaining the complete valuation/compactification data | Raw escaping valuations are not normalized infinity orbits. Section 5 sharpens the divisorial branch to total ramification with trivial residue extension and an exact residue eigen-equation. Local models still satisfy it. | SURVIVES; priority 3 |

This is one new inverse-certificate producer and two sharply delimited continuations of current global work. It is deliberately not ten allegedly unprecedented approaches. S8 must not duplicate the retired jet-order termination argument; S9 must not repeat the selected-prime proof; S10 must not repeat discrepancy growth on an escaped affine orbit.

### Existing negative results retained, with their exact scope

S1 uses `docs/control-normalization.md`. Its printed map and collisions were independently recomputed in this run, as were the inverse-frame identities. The full normalization proof is the existing repository argument. This is a negative control in dimension three, **not** a plane counterexample.

S2 uses `research/exact-constant-unit-curve-20260909.md`, its audit, and `research/hodge-boundary-extension-20260909.md`. The genus-two construction and its unit-group audit are prior repository results; their full arithmetic audit was not rerun here. They do not realize a polynomial Keller family. A future family-specific argument must use the coupled companion, not merely rename those two fiber properties.

S3 uses `research/finite-subring-zero-moments-20260909.md`. Its exact formula is

    L(z^a w^b) != 0 only when b = d(a+1)-1.

For b=dj this is impossible modulo d, whereas L(w^(d-1))=-1/d. Finiteness, an original source coordinate as one target, and individually noncomposite target generators do not repair this mechanism. The surface has an explicit interior critical locus, so the actual Keller-specific question is not refuted.

S4 uses `docs/target-coordinate-minimum.md`, `docs/source-degree-ratio.md`, `research/source-root-obstruction-20260909.md`, and the independent inversion handoff. For the cancelling binomial r^b-s^a plus arbitrary lower-weight terms, the critical algebra has length (a-1)(b-1)>0. This rules out a Keller companion for that proposed coordinate. The handoff also gives legal polynomial jet corrections that increase polynomial degree while improving jet order. None is evidence for global termination.

S5 uses `research/keller-sl2-reencoding-20260909.md`. Dropping this proposal from the shortlist does not prove local finiteness false; it says that the available hypotheses have not supplied it.

## 2. Two independently derived negative screens

### 2.1 Automatic p-curvature of an algebraic inverse frame

Let k have characteristic p>0, K=k(r_1,...,r_n), and L/K be a finite separable extension. Extend each coordinate derivation partial_i uniquely to D_i on L. In characteristic p, D_i^p is again a derivation: the intermediate binomial coefficients in its Leibniz expansion vanish. On K it equals partial_i^p=0. Any derivation of a separable algebraic extension that vanishes on K vanishes on L: differentiating the separable minimal equation of an element proves this immediately. Consequently

    D_i^p = 0 on L.

Thus the associated coordinate p-curvatures vanish automatically. Whenever the inverse frame preserves the original polynomial source ring, the same identity holds there. This calculation supplies no assertion that the frame preserves a different finite-normalization ring, and no assertion that the extension degree is one.

The exact three-variable control has Jacobian -2 and its displayed collisions survive modulo 3 and 5. The script checks all nine equations D_i^p(x_j)=0 at each of these primes. Its noninjectivity is therefore compatible with the proposed arithmetic test. A usable arithmetic successor would need a genuinely new plane-specific integral, boundary, or tameness argument; zero p-curvature itself is not that argument.

### 2.2 Constant determinant is not uniform pointwise coercivity

For the complex polynomial shear F_N(x,y)=(x,y+x^N), N>=2, let Phi=|F_N|^2. Its Levi matrix is (DF_N)^* DF_N. At x=R, put v=N R^(N-1). Then

    DF_N = [[1,0],[v,1]],
    det Levi(Phi)=1,   trace Levi(Phi)=2+|v|^2.

The smaller positive eigenvalue tends to zero as |R| tends to infinity. Hence a uniform lower eigenvalue bound, or a uniform upper bound for the inverse Levi matrix, does not follow from the Keller determinant condition, even for an automorphism. This does not refute a correctly formulated integrated Gaussian estimate with its domain and boundary flux retained; that broader producer remains unresolved in the current dashboard.

## 3. Survivor S8: a finite exact inverse-certificate target

### 3.1 The universal coefficient problem

Translate the source origin and subtract its target image, then compose with the inverse linear Jacobian at that point. These are explicit affine automorphisms. It suffices to handle normalized maps

    F(X)=X+H(X),   H in (X)^2,   deg F <= d,   det DF=1.

All four inverse identities are transported back through the same affine maps. No nonlinear normal form is assumed.

Let C_d be the rational polynomial ring in every coefficient of the two components of H, for all monomials of degrees 2 through d. Let I_d be generated by every coefficient of det DF-1. The identity linear term gives a unique formal inverse over C_d itself. Write G_[d] for its truncation through total degree d and define the finite polynomial residual

    E_d(Y) = F(G_[d](Y))-Y,       deg E_d <= d^2.

The concrete positive producer is an all-degree certificate for

    every coefficient of E_d belongs to radical(I_d).       (IC_d)

Direct membership in I_d is a stronger, convenient sufficient target, but is not silently identified with radical membership. A nonreduced coefficient-scheme obstruction to direct membership would retire only that stronger version. Finite-field samples and successful automorphism samples establish neither membership assertion.

Why this is sufficient: at any complex Keller specialization, (IC_d) makes F(G_[d])=identity as a polynomial identity, not just modulo a power of the maximal ideal. Formal inverse uniqueness then gives G_[d](F)=identity. In the plane this proves separately the two components of each composition, exactly the four required identities.

Why degree d is a sensible plane-specific target: a *known* plane polynomial automorphism of degree at most d has inverse degree at most d. One elementary proof takes the inverse image of a generic target line. Its degree is at most d. Parametrizing it by the polynomial inverse restricted to that line gives a birational polynomial parametrization; intersection with a generic source line has degree equal to the maximum degree of its two components. A generic target-line direction sees the full degree of the inverse. This proves the bound only after automorphy, and is not used to assume (IC_d).

This finite formulation is a consumer, not a solution. The missing mathematics is a uniform-in-d production rule for the certificates, using the two-variable determinant relations. Merely calculating the formal inverse or listing (IC_d) is not terminal progress.

### 3.2 Universal quadratic starter, including both compositions

For d=2, H is homogeneous quadratic. In C_2/I_2 the different homogeneous parts of det(I+DH)=1 give

    trace(DH)=0,    det(DH)=0.

Cayley-Hamilton gives (DH)^2=0, while Euler gives DH X=2H. Thus DH H=0. If D=H dot partial, then D(H)=0. Differentiating once more and using homogeneity gives

    0=D^2(H)=Hessian(H)[H,H]=2H(H).

The exact quadratic Taylor formula therefore yields H(X+H)=H(X-H)=H(X). Consequently

    F(X-H)=X,    (identity-H)(F(X))=X.

This is an identity over the actual quotient coefficient ring, not just its complex points. The script independently reduces every nonzero coefficient of both composition residuals modulo the full six-parameter quadratic Jacobian ideal, and reconstructs every reduction from its Groebner-basis quotients. This is a known low-degree phenomenon re-derived as a starter; no new low-degree theorem or all-degree extrapolation is claimed.

### 3.3 Dimension gate and falsification standard

The actual three-variable quadratic automorphism

    T=(x+y^2,y+z^2,z)

has inverse

    T^-1=(r-(s-t^2)^2,s-t^2,t),

of degree four. Its degree-two inverse truncation fails the exact composition test. Thus the proposed degree-d cutoff cannot be dimension-independent even on automorphisms. The separate noninjective three-variable control is also retained. An all-degree proof must visibly use binary determinant/coefficient structure, not an n-variable argument smuggled through a finite-degree computation.

## 4. Survivor S9: global incidence, not selected-prime propagation

Use the exact setup of `research/incidence-coefficient-propagation-20260909.md`. For P,Q in C[t,z], J=P_t Q_z-P_z Q_t !=0, assume t is primitive for C(t,z)/C(P,Q). Let

    H(T;r,s)=sum_(i=0)^mu h_i(r,s) T^i

be its primitive irreducible equation. The proposed global lemma assumes

    (h_0,...,h_mu)=C[r,s],
    a=P_z/J in C[t,z],   b=Q_z/J in C[t,z],

and seeks h_mu in C*. It is OPEN. The current full-normalization ruling supplies the incidence/primitive-direction adapter for two independent generic source directions of an actual Keller map. If the lemma makes both directions integral over C[P,Q], then the entire source ring is finite; the finite-etale degree-one consumer gives polynomial inversion. Do not assume the missing boundary regularity to prove the lemma.

The exact prior obstruction is

    v_d(h_mu)=sum_(q|d) f_q max(-v_q(t),0),
    min(v_q(a),v_q(b))=-m_q-e_q when m_q=-v_q(t)>0.

Every pole, normal index and residue degree belongs to the SAME full normalization. The coefficient ideal adds codimension-two information beyond primitivity, but does not magically change this codimension-one identity.

For P=z, Q=t^2 z+t, the equation H=rT^2+T-s has unit coefficient ideal. The inverse derivatives are regular above the selected retained divisor z=0, yet r does not divide the coefficient 1. There is a different actual source critical divisor 2tz+1=0. This witness refutes local propagation, not the full global hypothesis. The script replays its missing projective root and the exact pole order two.

### 4.1 Autonomous inverse-gradient rigidity

There is a useful exact starter. Suppose the same a,b both lie in C[t], rather than merely C[t,z]. Let D_r,D_s be the commuting lifted field derivations. Since D_r(t)=b(t), D_s(t)=-a(t), commutation implies

    a b'-b a'=0.

The pair is not identically zero. Thus a=A h(t), b=B h(t) for constants A,B, not both zero. Set c=BP-AQ. Its z-derivative is zero, so c belongs to C[t]. The determinant identity gives

    1=P_t b-Q_t a=h(t)c'(t).

Both factors are polynomials; therefore h is a nonzero constant and c is affine linear with nonzero slope. Hence t is an affine linear combination of P,Q. This proof needs neither an assumption at a missing divisor nor the coefficient-ideal hypothesis.

In particular, the global lemma holds for maps affine-linear in z. Write

    P=p(t)+u(t)z,   Q=q(t)+v(t)z.

Since J divides u and v, deg_z J=0. The coefficient of z in J gives u'v-uv'=0, so u=A h, v=B h. Then J=h(Bp'-Aq'), and polynomiality of u/J and v/J forces Bp'-Aq' to be a nonzero constant. Thus t again descends affinely. This is a restricted algebraic starter, not the unrestricted incidence proof. A possible counterexample to the global lemma must escape these autonomous/ruled cases.

## 5. Survivor S10: sharpen the dynamical branches without deleting boundary

The current reviewed packet `research/keller-iteration-discrepancy-20260909.md` supplies, for a hypothetical plane counterexample,

    1 < mu <= lambda,   lambda is an integer,
    A(nu_*)=0,
    nu_* divisorial or infinitely singular,
    divisorial implies lambda=mu.

The escaped missing divisor has raw forward orbit on affine curves, with constant normal index. It is outside the positive-denominator invariant subtree used for normalized infinity dynamics. Its successive curve-normalization degrees are eventually one. Repeating any of these facts as a contradiction is forbidden.

### 5.1 Divisorial saturation

If nu_* is divisorial, take its primitive valuation v. Its normal index under F is lambda=mu. Apply the full DVR fundamental equality to the actual degree-mu extension:

    sum_(q|v) e_q f_q=mu.

The eigenvaluation already contributes e=mu. Therefore its residue degree is one and there are no other extensions of v. This is total ramification at that valuation, with a degree-one rational map h on its rational boundary divisor E. It is not an unramifiedness conclusion.

### 5.2 Exact residue eigen-equation

For this branch, A(v)=0 means the rational form omega=dx wedge dy has a simple pole along E. Its residue eta is a nonzero rational one-form on E. It is exact. Indeed write the rational primitive alpha=x dy in local Laurent form

    alpha=A(z,w) dz+B(z,w) dw,   E={z=0}.

In d alpha, the coefficient of z^-1 dz wedge dw is -d_w A_(-1)(w): a z-derivative of a Laurent series contributes no z^-1 term. Hence eta=dR for a nonconstant rational function R on E.

The pullback identity F*omega=kappa omega and normal index mu give

    mu h*eta=kappa eta,
    R composed with h=(kappa/mu)R+c.                    (RE)

One may start the whole dynamical analysis with determinant one by composing the original map with an explicit target linear automorphism. Its dynamical degree must then be recomputed; this is not an assertion of invariance under postcomposition. For that normalized map, (RE) has multiplier 1/mu, which is not a root of unity.

After subtracting a constant from R, its zero/pole divisor is a finite h-invariant set. The degree-one map h cannot have finite order; a parabolic Mobius map has only one finite orbit and cannot support a nonconstant rational eigenfunction with multiplier different from one. Thus, in a Mobius coordinate w,

    h(w)=a w,   R(w)=C w^m,   a^m=1/mu,

with m a nonzero integer (made positive by exchanging 0 and infinity). This is a necessary restriction on the divisorial branch, not its exclusion.

**Immediate negative test:** the local germ (z,w) -> (z^mu,w/mu) preserves (dz/z) wedge dw exactly. It realizes the total-ramification and residue identities locally. Therefore those identities alone cannot close the branch. A successful proof must use the original affine plane and the other divisors/indeterminacy data globally. In particular, do not invent three invariant marked residue points without proving that they exist and are invariant.

### 5.3 Infinitely singular branch

The existing normal form remains compatible with the volume identity:

    G(z,w)=(z^lambda,(kappa/lambda)z^((lambda-1)r)w+B(z)),
    omega=u_0 z^(-r-1) dz wedge dw,    r>=1.

The script checks this compatibility, as well as genuine Henon automorphisms with degree growth greater than one. Neither infinitely singular eigenvaluations, large polynomial degree growth, nor this local volume equation can be excluded wholesale. The remaining task is a global incompatibility between mu>1, the actual missing boundary, and this branch; no such theorem is asserted here.

## 6. Evidence, provenance and handoff

Run `python research/strategy-screen-20260909/check_screen.py` from the repository root. The final script has 166 exact assertions and two fresh-process replays with identical JSON; `evidence.json` records the script SHA-256. The checks include universal quadratic coefficient reductions, all four inverse identities on the plane fixtures, the three-variable map/collisions/frame, p-th powers at two primes, incidence poles, the ruled fixture, and both infinity-volume controls. They do not prove any of the three open producer statements. They are not a rerun of every older repository audit.

Primary literature consulted for this screen:

* Charles Favre and Mattias Jonsson, *Dynamical compactifications of C2*, Annals of Mathematics 173 (2011), 211-249, DOI 10.4007/annals.2011.173.1.6. Publisher PDF: https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n1-p06-p.pdf . The valuation/type statements and Proposition 2.8 were read; printed pp.221 and 223 were also visually checked. Proposition 2.8 supplies a counterexample criterion, not an exclusion theorem. The new saturation/residue calculations above are independently derived additions, not quotations from that proposition.
* *A degree bound for strongly nilpotent polynomial automorphisms*, arXiv:2110.12462v4, https://arxiv.org/html/2110.12462v4 . Its introduction states the classical inverse-degree bound for actual polynomial automorphisms. It is not an all-degree Keller inversion premise here; the plane bound was re-derived above. Strong nilpotence is not assumed for an arbitrary Keller map.
* Gao, *Counterexamples to the Jacobian conjecture in dimensions greater than two*, arXiv:2608.00222v1, https://arxiv.org/html/2608.00222v1 , Section 3.4 and Appendix A.1. This provides the published provenance of the three-variable control, attributed there to Alpoge. Its displayed polynomial formulas were independently implemented and tested. No external implementation, prose, formalization or test code was copied.

Detailed next operations, proof obligations, kill tests and work separation are in `FOLLOW_THROUGH.md`. Read the current `PLAN.md` before execution; this document is a dated screen and must not override concurrent mathematical results.
