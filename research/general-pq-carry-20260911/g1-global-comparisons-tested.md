# G1: three global comparisons tested against (GAP)

13 September 2026. **AUTHOR PROOF (Astra one-shot, lane L-G1; 326 exact
SymPy assertions); independent audit pending.** Outcome: no global
comparison closing (GAP) of `escaping-divisor-kummer-specialization-obstruction.md`;
the automorphism controls A40 and B1 survive every step. Durable content:

1. **Norm and trace of the detector.** With h=D_P^K(V)=P^(-K)H(Y) and l,u
   the least and greatest nonzero exponents of H, Tr(h)=0 and
   Norm(h)=(-1)^((p-1)l) P^(l-Kp) B(P) with B(0)!=0, deg B=u-l; the pole
   at P=0 is balanced by finite zeros and by infinity, and the order along
   the escaping divisor E is zero. The invalid implication is "the norm
   descends to C(x,y), therefore it is regular on the affine plane"; B1
   disproves it directly.
2. **Global residues on the P-line.** The pairing G(P,z) Tr(h w(Y)) dP with
   a full-moment coefficient G obeys reciprocity, but the moving zeros of
   the boundary-value polynomial contribute poles; in the rational Keller
   control one pairing has affine residue 63/64 balanced by moving residues
   -63/64, and another character weight has zero residue despite the pole.
   Proved obstruction: regular character weights cannot detect the highest
   detector mode (for p=4, q=6, V=Y^10, h=15/(8Y^2) has a pole but every
   integral-weight trace is polynomial and h dP=(15/2)Y dY is regular);
   trace duality permits the inverse-different lattice, larger than the
   regular-function lattice; complete marked moments cancel apparent
   vertical discriminant poles automatically.
3. **Integrality and polynomial parts.** The character connection is
   d/dP+i/(pP); expressing the unscaled detector in the integral C[P]-lattice
   already assumes the missing regularity; the complete equality
   [U_box]_+=Q gives the exact relation [V]_+ = PQ + kappa xy/(p Delta) + rho,
   so positive-part projection is not C[P]-linear and (B1) does not
   commute with transverse differentiation; the two leading source-end
   scalar equations agree.

First unresolved implication: a bound or vanishing for the moving
residues, the additional boundary contributions and the poles of a
meromorphic character weight, derived from the complete original
polynomial Q. G1 and JC2 remain OPEN.

Frozen lane files: candidate SHA256 `c4f07ac2fddde12542f9e990e5e2d2d88057366dcaef17a5983cd2f54025bf52`, checker SHA256 `21e89d45d929a28befc04d22c67d0d69618a3073ca834b257714bbe91d1b0197` (copied
verbatim as `check_g1_global_comparisons.py`).

The lane text follows unchanged.

---

# G1 global comparison: bounded single-run candidate

Started 2026-09-13 19:34 UTC. Repository branch chris; repository read-only. All generated files remain in this scratch directory. No web or delegation.

MODE: DISCOVER, with each proposed mechanism subjected to FALSIFY before use.

TERMINAL CLAIM: Original unrestricted JC2 over C, with all four polynomial inverse identities, or an exact genuine plane Keller counterexample. OPEN.
ESTABLISHED: The supplied frontier has an integral finite Magnus packet V=P U_box on Y^p=P. Its transverse detector has an affine Kummer pole. Local escaping-divisor specialization cannot transfer the required character information. Qualitative nonvanishing follows from p not dividing q.
FIRST GAP: A global quantitative comparison using equality of the COMPLETE actual polynomial Q with an original plane polynomial, both source ends, nondividing degrees q>p>=2, and an escaping divisor E with Q finite, that forces additional vanishing or degree reduction.
FALSIFIER: A40: P=x+y^(beta p), Q=y+P^k, auxiliary Y^beta=P; B1: P=x+y^n, Q=y+P^k. They must remain survivors. Any proposed universal implication refuted by these stops at that implication.
FORBIDDEN INFERENCES: Integrality is not derivative regularity; coefficient descent is not plane descent; local specialization across t-torsion/torsion-free modules is unavailable; invariant data do not force a forbidden character; retain all constants and zero strata; finite tests do not prove universal claims.
CHECK: In order: (1) Kummer norm and trace of the detector and its divisor; (2) a whole-target-line residue pairing with the full-moment class; (3) integral coefficient relations from the positive part condition. State each prediction before its corresponding exact computation, beginning with A40 and B1.

## Reading and notation

At the initial freeze the exact extraction below was pending. The working packet states the assigned question; subsequent sections record predictions, outcomes and their precise scope.

## 1. Construction 1: norm and trace (prediction before computation)

The mandated escaping-divisor obstruction and finite-packet note have been read in full; the full-moment transfer, two-ended dictionary, PLAN P1 and relevant proof-graph nodes supply the typed global setting. Write s=P, f(Y)=V, M=p+q, K=floor(q/p)+2 and v_m=a_(m-p). Define

    h(Y)=D_s^K f(Y)=s^(-K) H(Y),
    H(Y)=sum_(0<=m<=M, p does not divide m) b_m Y^m,
    b_m=(m/p)_falling(K) v_m.

Prediction N1 (all zero strata retained): Tr(h)=0 identically. If H!=0 and l,u are its least and greatest active exponents, then

    N(h)=s^(-K*p) Res_Y(Y^p-s,H(Y))

has pole order K*p-l at s=0, zero order K*p-u at s=infinity, and u-l finite nonzero zeros counted with multiplicity. It lies in C[s,s^(-1)] and is generally NOT in C[s]. These poles are permitted poles of an original-plane rational function; norm descent does not itself give regularity.

First hostile prediction, A40: distinguish its auxiliary exponent beta from the packet exponent p. On the genuine automorphism P=x+y^(beta*p0), Q=y+P^k, the auxiliary Y^beta=P is not the actual monic root furnishing [U]_+=Q. The chosen twist W=Y/(P-a)^M0 should have trace zero and norm (-1)^(beta-1)*P/(P-a)^(beta*M0). Its derivative still has permissible descended rational poles. Testing the actual packet instead uses Z^(beta*p0)=P and V=P^(k+1)+P*Z.

Second hostile prediction, B1: with n>=2, k>=1, the actual packet V=P^(k+1)+P*Y, Y^n=P, K=k+2 yields

    h=c Y^(1-n*(k+1)), c=(1+1/n)_falling(k+2),
    Tr(h)=0,
    N(h)=(-1)^((n-1)*(1-n*(k+1))) c^n P^(1-n*(k+1)).

The inverse map is y=Q-P^k, x=P-(Q-P^k)^n. These affine norm poles cannot exclude an automorphism. A40 and B1 have dividing actual coordinate degrees and no escaping divisor with Q finite; neither has the residual two-ended source shape.

Planned exact oracle: direct differentiation on the root field, multiplication matrices over C(s), and determinant/trace, independently compared with resultants and the valuation predictions. This test precedes any use on the formal actual residual packet, for which no numerical polynomial Keller realization is available.

### 1.1 Exact argument on the finite normalization (AUTHOR PROOF, scoped)

Let X be the finite normalization of C[P,Q] in L=C(x,y), and X' its normalization in L(Y). Neither X nor X' is replaced by the source plane. With l,u as in N1, write H(Y)=Y^l H0(Y), H0(0)=b_l!=0. Since the norm is the product over all p embeddings, including multiplicities when H generates a smaller subfield,

    N(h)=(-1)^((p-1)*l) s^(l-K*p) B(s),
    B(s)=Res_Y(Y^p-s,H0(Y)),
    B(0)=b_l^p,  deg B=u-l.

The degree follows by taking the leading term of H on every branch at infinity; its nonzero product cannot cancel. Equivalently, every nonzero root c of H0 contributes a zero at s=c^p with its full multiplicity; collisions of pth powers add multiplicities. Thus no squarefreeness, maximal generated subfield or generic coefficients are assumed. If H=0, h and its trace and norm are zero, with no divisor assigned to the zero function. The composition coefficients of f, including v_0=a_(-p), are entirely free and absent from h.

Writing B(s)=b product_(a!=0)(s-a)^(n_a), the exact divisor on X is

    div_X N(h)=-(K*p-l) div_X(P)
                  +sum_(a!=0) n_a div_X(P-a).

This formula retains every vertical multiplicity on X. On the original affine plane each P-a fibre is smooth and reduced: simultaneous vanishing of P_x,P_y would contradict the constant Jacobian. Hence the pole at a generic affine P=0 component has exactly the asserted order. On any projective model making P a morphism to P1, the omitted fibre at infinity occurs with coefficient K*p-u. At a horizontal escaping divisor E, P is transcendental in the residue field, so N(h) is a unit; its valuation is zero. No boundary-budget term has been created.

The first failed inference is

    N_(L(Y)/L)(D_P^K V) in L, with P,Q in C[x,y]
         => N_(L(Y)/L)(D_P^K V) regular on P=0.

This is false on B1. Norm sends an integral element to an integral element; h is not integral. D_P preserves C[x,y], but its extension sends Y to 1/(p Y^(p-1)) and need not preserve the integral cover ring. Clearing the pole gives the integral H and the polynomial norm B(s)s^l; dividing that polynomial by s^(Kp) simply restores the pole. This failure is not repaired by replacing X with its finite normalization. A residual-specific additional divisibility of Res(Y^p-P,H) by P^(Kp) would kill H, but none has been established. Norm/trace alone contains no marker for Q or E beyond the already supplied constants and degree bound.

## 2. Construction 2: whole-P-line residue pairing (prediction before computation)

Let G(P,z) be a PBW coefficient of the full-moment class, for instance a coefficient G_b(P,z)=sum_E Res_E(b dQ/(z-Q)), with an actual source polynomial b. For a finite Laurent weight w(Y), the natural descended rational differential is

    Omega_w = G(s,z) Tr_(C(Y)/C(s))(h(Y)w(Y)) ds.

This is a concrete global pushforward; it is not an impossible local E-to-F module map. It uses the packet as a new noninvariant input and traces a character-balanced product. For w=Y^j,

    Tr(hY^j)=p sum_(m+j divisible by p) b_m s^((m+j)/p-K).

Prediction R1: on A40 and B1 the genuine full-moment class is zero, because their generic P fibres have no missing finite-Q places. Thus Omega_w=0 even though h!=0. Pairing with the artificial constant G=1 instead can have a nonzero residue at zero, exactly balanced by infinity; it cannot be assigned to an original escaping divisor.

Prediction R2: on the actual packet, G is regular at s=0 over C(z), since every allowed denominator g(s,z) dominates the P-line and is coprime to s. A nonzero weighted residue there is a Taylor-coefficient pairing, not an extra divisor. Global reciprocity on P1 over C(z) reads

    Res_0 Omega_w + Res_infinity Omega_w
      + sum_(finite a!=0, g(a,z)=0) Res_a Omega_w = 0.

The last sum is indispensable; the roots and multiplicities are retained after algebraic extension. Horizontal support means exactly that these additional moving poles are allowed, not that their residues vanish. The predicted first gap is an independently proved vanishing or quantitative bound for these moving-pole and infinity contributions from COMPLETE original-polynomial Q. Without that bound the formula is reciprocity, not a restriction on a_r.

Named rational-control discriminator: use r=xy^3-y, P0=r^4+r and Q0=r^6-1/(2(4r^3+1)y^2), with J=1 but nonpolynomial Q0. The marked coefficient for b=y^2 is

    G(s,z)=-Tr_(C(r)/C(s)) 1/((4r^3+1)(z-r^6)).

It is computable by a multiplication matrix in r^4+r=s. Pair with w=Y^3 and the supplied p=4,q=6 packet. Prediction: its nonzero P=0 residue is balanced by finite moving poles (and any infinity term), so the same global residue theorem remains consistent. This control is not an all-hypothesis residual example and cannot refute an argument that actually uses Q polynomiality.

### 2.1 First residue test: a zero stratum, and a corrected prediction

The first exact run confirmed Construction 1 (209 assertions) and the A40/B1 residue controls. It FALSIFIED the predicted nonzero residue for the initial weight w=Y^3 in R2. This is retained as an actual failed prediction, not edited away. Its reason is exact: the boundary data are equivariant under r->zeta*r, s->zeta*s, zeta^3=1, while r^6 and 4r^3+1 are invariant. Consequently G(s,z) belongs to C(s^3,z), and G_s(0,z)=0. The trace factor for w=Y^3 is -105/(1024*s^2); the residue at zero is therefore zero. A pole need not yield a nonzero residue.

REPAIR prediction R2b, before recomputation: retain this zero pairing, and also test w=Y. Its trace factor is 63/(32*s). At s=0 the roots of r^4+r are r=0 and the three roots r^3=-1, so

    G(0,z)=-(1/z-1/(z-1))=1/(z*(z-1)).

The corrected affine residue should be 63/(32*z*(z-1))!=0, generically in z. The infinity residue should vanish. After the independently declared specialization z=2, the six moving poles should sum to -63/64, balancing the affine residue +63/64. This exposes exactly the moving-pole terms that a purported contradiction would have to discard. The marked rational boundary formula is used at its residue scope, not promoted to a full-moment theorem for a nonpolynomial map.

## 3. Construction 3: the integral coefficient lattice and actual polynomial part (prediction before computation)

Write the full packet uniquely in the integral C[s]-basis

    f(Y)=sum_(i=0)^(p-1) Y^i F_i(s),
    F_i(s)=sum_(j>=0, i+p*j<=p+q) v_(i+p*j) s^j.

Prediction L1: the transverse connection on its i-th character is

    D_s(Y^i F_i)=Y^i (d/ds+i/(p*s))F_i,
    D_s^K f=sum_i Y^i sum_j v_(i+p*j)
                    (j+i/p)_falling(K) s^(j-K).

F_0 is killed. All terms for i!=0 have strictly negative s exponent; their coefficients cannot cancel across distinct j. Thus expressing D_s^K f as a C[s]-linear combination of the integral monomials Y^(r+p) is already equivalent to eliminating every noncomposition coefficient. Integrality supplies this expression only AFTER multiplying the detector by s^K. The unmultiplied expression requested as a possible construction is the missing regularity statement itself, not a consequence of integrality.

Prediction L2 on A40/B1 first: in B1's y-expansion, pi_+(U)=Q but

    pi_+(P*U)=P*Q+(x/n)*y,
    pi_+(P*(U-Q))=(x/n)*y !=0.

The actual A40 packet has this same formula with n=beta*p0. Thus positive-part projection is not C[P]-linear. Also its selected branch is essential: on Y->xi Y,

    pi_+(P^k+xi Y)=P^k+xi*y,

which differs from the original Q if xi!=1. Averaging the equality pi_+(U)=Q over Kummer conjugates is invalid without transporting the valuation/embedding. This is not a field automorphism of the completed Laurent field fixing its dense original rational subfield.

Prediction L3 on the ACTUAL residual packet, using the full equality U_box-B=S and not merely its leading symbol: with A monic depressed of degree n=beta*p,

    S=sigma*t^(1-n)+rho*t^(-n)+O(t^(-n-1)),
    pi_+(A*S)=sigma*t+rho,
    pi_+(V)=P*Q+(kappa/(p*Delta))*x*y+rho.

Here sigma=kappa*z^Delta/(p*Delta), t=z^alpha*y, x=z^beta and kappa0=0. No later coefficient is set to zero: it contributes only negative powers after multiplication by A. The full polynomial condition supplies a definite nonzero multiplication/projection commutator, rather than the vanishing required by a naive C[P]-linear argument.

The two source ends constrain the same retained coefficients through their established common-coefficient-ring comparison; they do not make projection an integral-lattice map at P=0. For pure opposite leading edge, the leading horizontal and vertical Keller scalar equations predict the SAME coefficient c=kappa/(p*Delta), not opposite coefficients that would cancel. We will verify both symbolic leading scalar equations. No pure opposite edge is assumed for the squarefree alpha=1,g=1 stratum.

Planned checks: compute the actual B1/A40 positive parts by exact binomial expansion; compute the projection commutator and its noncommutation with D_P directly; independently differentiate complete symbolic lattice packets; verify the monic-depressed product identity with arbitrary retained tail coefficients; check both scalar equations and a two-ended integral Kummer composition control. No nonzero source polynomial residual Keller example is asserted or fabricated.

### 3.1 Additional discriminators before computation

For B1 with n=3,k=2, writing the polynomial projection in the original target coordinates (s,z) predicts

    D_s^4(pi_+(V))=-48*z^2+480*z*s^2-560*s^4,
    pi_+(D_s^4(V))=0.

The first derivative acts holding the original Q=z fixed. This is a concrete failure of derivative/projection commutation, not just a module-theoretic warning.

A two-ended weaker-hypothesis control retains nondividing degrees and complete polynomial Q but has zero Jacobian. Put R=x*y^3-y, P=R^4+1, Q=R^6, Y^4=P and

    U=Y^6-(3/2)Y^2+(3/8)Y^(-2), V=P*U.

Prediction: U-Q=-(1/16)R^(-6)+O(R^(-10)) on the selected branch at infinity. Thus both x- and y-positive parts equal the COMPLETE Q, the pre-scalar window is zero, and the detector remains nonzero. The escaping chart y=1/w, x=r*w^3+w^2 has finite residues P=r^4+1,Q=r^6. The exact failure is J(P,Q)=0 (hence sigma=0 and algebraically dependent target coordinates), so neither the Keller full-moment theorem nor the finite-normalization boundary budget applies. This is not a residual counterexample. It tests only the proposed deduction from integrality plus polynomial parts at both ends.

## 4. Stronger repair test: trace duality sees the different, not function regularity

After the three constructions, a natural attempted repair is to test ALL integral character weights, not just the trace. The following scoped limitation is sharper than saying that one trace vanishes.

AUTHOR PROOF, local at s=0. For a finite Laurent h(Y), the conditions

    Tr(h*w) in C[s] for every w in C[Y]

hold if and only if h belongs to Y^(1-p) C[Y]. It suffices to test w=1,Y,...,Y^(p-1). To prove this, separate h by powers modulo p. If its least exponent e is <=-p, choose the unique j in {0,...,p-1} with e+j divisible by p. Then Tr(hY^j) has a nonzero negative least s-power; no higher exponent can cancel it. If e>=1-p, every surviving e+j divisible by p is nonnegative. The same argument gives the completed/local version. This is the elementary trace-dual (inverse different) lattice; it is strictly larger than the integral function lattice.

For the actual detector h, its highest active root exponent is

    e_top=p+q-K*p=b-p,  b=q mod p, 1<=b<=p-1.

This pole lies INSIDE the trace-dual lattice. More generally all detector modes with m>(K-1)p are invisible to affine residue tests with regular weights, despite their negative function valuation.

Indeed write w(Y)=sum_(j>=0) w_jY^j and G(s,z)=sum_(ell>=0)G_ell(z)s^ell, with G regular at zero. A direct coefficient calculation gives the finite formula

    Res_(s=0)(G Tr(h*w) ds)
      =p sum_(m+j+p*ell=(K-1)*p) b_m w_j G_ell(z).       (R-exact)

In particular m>(K-1)p never occurs. Equivalently h ds has coefficient p*b_m*Y^(m-(K-1)*p-1) dY, which is regular for all those top modes. Without a weight, h ds=d(D_s^(K-1)f) is exact and has zero residue at every point even when lower poles occur.

Prediction D1, before the final repair oracle: for p=4,q=6,V=Y^10,

    h=15/(8Y^2), N(h)=50625/(4096*s^2),
    (Tr h,Tr hY,Tr hY^2,Tr hY^3)=(0,0,15/2,0),
    h ds=(15/2)Y dY.

Thus every integral-weight trace is polynomial, while h has an affine function pole. The regular differential cannot contribute an affine residue. This is a packet-algebra control, not a purported actual residual pair (the source single-mode exclusion is retained).

Prediction D2: direct differentiation and residue extraction for a complete symbolic p=4,q=6 packet, arbitrary polynomial weight of degree <=3 and arbitrary Taylor coefficients G_0,...,G_3 will verify (R-exact), retaining every coefficient zero stratum. The residue will contain no v_9 or v_10. A pure top-block multimode packet at p=5,q=8 will similarly have all five basis traces regular. To detect a top mode b-p by a simple residue requires a weight with a pole (for example Y^(-b)); its added pole is extra data requiring the very global control sought by G1.

## 5. Complete full-moment coefficients: the apparent-discriminant repair also stops

A possible improvement of Construction 2 is to exploit that the ACTUAL source observable

    h_*=-kappa^(-1) D_P^(K-1)(y^2 f'(R))

is polynomial in the active-cubic setting, so its full-moment coefficient has no vertical discriminant denominator. The relevant question is whether this coefficient ownership imposes a new condition on the marked values D_s^K f(r_E).

AUTHOR PROOF, algebraic trace scope. Let K0(r) be any monic polynomial of degree p, L0(r) any polynomial, and g(s,z)=Res_r(K0(r)-s,z-L0(r)). In the quotient C(s,z)[r]/(K0-s),

    Tr A(r)/K0'(r) = [r^(p-1)] (A(r) mod (K0-s)).

For polynomials A this follows from the Lagrange interpolation formula over the generic separable fibre. With A=f'(r)/(z-L0(r)), inversion by the adjugate of multiplication by z-L0 has denominator g and coefficients in C[s,z]. Therefore

    M_f(s,z)=Tr f'(r)/(K0'(r)*(z-L0(r)))
         lies in C[s,z,g^(-1)],
    partial_s^(K-1) M_f lies in the same ring.

This proof inverts g, not disc(K0-s), and does not discard critical fibres, repeated critical points, coincident target values or a smaller generated subfield. The polynomial g is the full resultant here, with its multiplicities; localization is unchanged by replacing it with its reduced support.

In an ACTUAL cubic pair, covariance gives the following MARKED contribution from the x=0 escaping divisor E:

    G_(h_*,E)=partial_s^(K-1) M_f.

Before grouping any coincident target values, its coefficient of the simple pole on a split generic value branch is D_s^K f(r), but its higher z-poles must also be retained. The whole target coefficient is

    G_(h_*)=partial_s^(K-1) M_f + G_(h_*,other),

where every other finite-Q boundary contribution remains. In particular the opposite end can have polar R, so y^2*f'(R) need not be regular there. No equality with the first summand alone, no N=X hypothesis, and no disjointness of its target image from other images is assumed. The no-vertical-discriminant property of the complete-in-z MARKED summand holds by trace algebra for arbitrary K0,L0,f. It is therefore not a new original-plane polynomial-Q test; retaining the other summand only adds uncontrolled data.

Prediction M1, before the final check: in the rational boundary control K0=r^4+r,L0=r^6 and the supplied finite f, the complete-in-z marked coefficient partial_s^2 M_f has denominator dividing g^3, with no factor disc(K0-s). Thus this natural use of full-moment coefficient ownership still fails to detect that Q0 is rational and h_* is not an original polynomial. It cannot prove the missing G1 comparison.

For a transparent local algebra control (not a residual pair), K0=r^2,L0=r,f=r^5+r should give

    M_f=(5s^2+1)/(z^2-s),
    partial_s^2 M_f=2*(5z^4+1)/(z^2-s)^3.

Taking only the marked simple-pole terms instead predicts

    Tr (D_s^3 f(r))/(z-r)=(15*s^2+3)/(4*s^2*(z^2-s)).

The apparent vertical poles cancel only in the complete coefficient. Dropping the higher target poles would manufacture a false condition.

## 6. Input freeze and scope review

Initial read began at 2026-09-13 19:33:58 UTC on clean branch chris. Read-only reflog inspection identifies its base as `0d8332cf80518223059c15e86b6bb1981ba982cf`. Concurrent work advanced HEAD to `e30a368e29617f057ea3329891cffb5f581e3088`; no checkout, fetch, merge, commit, index update command or other state-changing git command was run by this lane.

- `AGENTS.md`: SHA256 `1eb93951851efcf5169cd90e67a2bd777fbb6148c8ca15936526782f439b289c`; unchanged from initial base.
- `docs/target.md`: SHA256 `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab`; unchanged from initial base.
- `research/general-pq-carry-20260911/escaping-divisor-kummer-specialization-obstruction.md`: SHA256 `2a39911c2e6145f078126ee05d559fa1a28442cab90d92c55a896f9379b53954`; unchanged from initial base.
- `research/general-pq-carry-20260911/finite-magnus-transverse-packet.md`: SHA256 `fa21d079598d6df4feb51f4ef51d0512c755ba6ea628afa7688e2271160f7df6`; unchanged from initial base.
- `research/general-pq-carry-20260911/dc2-full-moment-boundary-transfer.md`: SHA256 `e19b2521f85ecc736ac00d3a006561fa7da94b461ff11e37463c90d592cefc45`; unchanged from initial base.
- `research/general-pq-carry-20260911/two-ended-dictionary-and-global-budget.md`: SHA256 `9ae5c0d216668f60c87ce32f725043c334a320588d9f043811afbb996e4fa803`; unchanged from initial base.
- `research/general-pq-carry-20260911/frontier-efficiency-audit-20260912.md`: SHA256 `b78f6ea56c56d084592ef8509951d9f7a60c333cdcf81107bb7a45a5328a65cc`; unchanged from initial base.
- `research/general-pq-carry-20260911/literature-transfer-audit-20260912.md`: SHA256 `8b24e8473ecc4e0549659e8bddeaa1c7909fd073a0fa6fb1a6c355aab500781a`; unchanged from initial base.
- `research/general-pq-carry-20260911/chris-wave-handoff-20260913.md`: SHA256 `d281ba307c3734ff640e39cd4071f5ea0fa8b9aff1761a91742d37f94c3fa174`; unchanged from initial base.
- `research/general-pq-carry-20260911/obstruction-catalog-20260913.md`: SHA256 `936aee6b83b115fddcb62b44bafdec3fe31cdf1cafb0b9406e83582fda76d969`; unchanged from initial base.
- `research/general-pq-carry-20260911/source-euler-finite-reconstruction-20260913.md`: SHA256 `b6579fa72e934afa0917bb8a9a13604ee566aeb59390dd2369a22964e6e8d335`; unchanged from initial base.
- `research/general-pq-carry-20260911/integral-characteristic-magnus-contact.md`: SHA256 `31051fcec2b4564988a11b850162c3b95efa99797bf97ae65fc2771ab0f7ead4`; unchanged from initial base.
- `research/general-pq-carry-20260911/horizontal-corner-comparison.md`: SHA256 `b7feef233e8a18b32f0c183023b164545b5dd0015b1f001c9c52cb9fae624891`; unchanged from initial base.
- `research/general-pq-carry-20260911/norm-v-pq-not-degree-descent.md`: SHA256 `4c85b7309030b6705472c80ceb25964615c790fcf00146b13a40e97e7d460153`; unchanged from initial base.

Substantive input changes from initial base: [].

### 6.1 Mathematical self-review and disposition

MODE: REVIEW. RESULT: no residual-specific producer; exact obstructions and comparison formulas at their stated scopes.

1. Construction 1 stops at `descended rational norm => affine regular norm`. This is false on genuine A40/B1 automorphisms. The complete divisor formula proves where the pole and compensating zeros actually lie; none is a new horizontal boundary contribution. Both the norm and trace forget the marking needed for G1.
2. Construction 2 constructs a legitimate global rational differential, but stops at removing or bounding its moving finite-pole and infinity contributions. The rational boundary control has the exact marked function

       G(s,z)=(2s^3+(z-1)^2)
          /(s^6-2s^3z^2-6s^3z+z^4-3z^3+3z^2-z).

   With weight Y, its affine residue is 63/(32z(z-1)); at z=2 the six moving residues sum to -63/64 and the infinity residue is zero. The initial weight Y^3 has zero residue, retained explicitly. More strongly, (R-exact) proves that every regular-weight test misses the unavoidable highest detector mode. A meromorphic dual weight can expose it, but introduces an extra pole requiring independent global control. The complete marked full-moment coefficient has no vertical discriminant denominator automatically; this does not certify polynomiality of the original Q. Contributions from other finite boundary divisors remain throughout.
3. Construction 3 stops at treating the positive-part equality as a C[P]-linear lattice condition. The actual equality gives

       [V]_+=P Q+kappa*x*y/(p*Delta)+rho,

   rather than a vanishing projection commutator. A C[P]-linear expression for the unscaled detector in the integral monomial lattice is precisely the missing regularity premise. Both-end leading scalar equations agree and produce no sign contradiction. The two-ended composition control explicitly fails the nonzero-Jacobian/scalar hypothesis; A40/B1 explicitly fail the nondividing-degree and residual two-ended/escaping-E hypotheses. None is excluded or called an all-hypothesis countermodel.

The strongest surviving conditional suffix is unchanged: if a new ORIGINAL-POLYNOMIAL argument forces the detector into the integral function lattice at one affine F, the diagonal detector kills every noncomposition coefficient and contradicts the actual scalar carrier. The norm, regular trace-dual lattice, whole-line reciprocity, and polynomial-part projection constructed here do not force that inclusion. No new theorem using all residual hypotheses to exclude or reduce their source ideal has been proved.

Precise first missing comparison for the most developed route: relate the COMPLETE original Q to the residues at the moving zeros of the full boundary-value polynomial g(s,z), all other boundary components, and the added poles of any meromorphic Kummer weight, by an independently proved vanishing or strict bound. Existing finite infinity contact and boundary budgets supply none of those weighted residue bounds. Omitting these terms is false in the explicit rational control. This is a named unproved bridge, not a purported new criterion closing it.

Evidence classes: imported packet/obstruction results retain their repository labels; the displayed all-parameter norm, residue-coefficient, trace-dual and projection arguments are AUTHOR PROOF / self-reviewed at their precise algebraic scopes. The finite exact checks are supplementary behavioral oracles. There was no independent agent review or external search. No finite sample, rational Keller map, composition map, auxiliary cover or localized inverse is promoted to original unrestricted JC2 evidence. G1 and JC2 remain OPEN.

Self-review corrections are visible: the failed nonzero-residue prediction was preserved; the marked complete-in-z moment is separated from the full target coefficient by G_(h_*,other), since opposite finite-Q contributions cannot be deleted. No genericity assumption or saturation removed a coefficient or critical stratum.

### 6.2 Final executable evidence

The final consolidated checker passed 326 exact assertions on Python 3 / SymPy 1.14.0. It uses only its own scratch-local code and SymPy, with no repository imports or writes. It checks literal automorphism inverses, derivatives, field multiplication determinants, independent resultant and Bezout identities, full symbolic coefficient windows, exact Laurent projections, all six moving residues without choosing numerical roots, and the trace-dual and complete-moment repairs. No computation is offered as a universal proof.

Concrete actual-control norms: for A40 with beta=3,p0=2,k=2, the genuine packet uses Z^6=P and h=(385/1296)Z^(-17), so Norm(h)=-(385/1296)^6 P^(-17). For B1 with n=3,k=2, h=(40/81)Y^(-8), so Norm(h)=(40/81)^3 P^(-8). Both traces vanish and both maps have their four polynomial inverse identities. The auxiliary A40 Y^3=P twist was checked separately and was never substituted for that actual packet.

Final checker SHA256: `21e89d45d929a28befc04d22c67d0d69618a3073ca834b257714bbe91d1b0197`.
Final report SHA256: `d1afe6c45ed48d7ad4ff905d4807009b33f21ad0ff7462f70e9e4818559c29ac`.
