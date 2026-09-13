# Consolidated obstruction catalog — JC2 producers G0, G1, global-producer

13 September 2026, at main `2aecffc`. Consolidated from the repository's own
recorded refutations, controls and dead ends by a read-only sweep; it adds no
new mathematics and is subordinate to `PLAN.md` and `docs/proof-graph.yaml`.
Line numbers refer to the files at that commit. Scope: everything RECORDED in the repo as a refuted inference, falsifier, hostile control, or dead end that bears on the two OPEN producers for general g*Delta>2, plus the older boundary/normalization global-producer route. Deduplicated; each item lists all locations found.

Producer key: G0 = direct-coupled-source-digit-producer + direct-multimode-euler-source-ideal-producer; G1 = direct-residual-transverse-regularity-producer; GP = global-producer (boundary/normalization); CC = cubic-cusp sub-task of G1.

## A. Refuted inferences (proven NOT to follow)

A1. Integrality of the Magnus packet does NOT imply transverse regularity. Universal. proof-graph.yaml:340-346 (dead-end-integrality-implies-transverse-regularity, REFUTED-SCOPED, HARD); finite-magnus-transverse-packet.md §6.1; PLAN.md. Example: P=x+y^n, Q=y+P^k, V=P^(k+1)+P^(1+1/n); at K=k+2, D_P^K(V) has a pole at P=0. Blocks G1. Reopen only with an argument explicitly using residual hypotheses absent from that automorphism.

A2. Regularity of the first (or second) derivative does NOT imply order stability. Y^2=P, V=Y^5: D_P^3(V)=15/(8Y). Blocks G1.

A3. Seidenberg does NOT give derivation-stability after adjoining a root in a larger field. Y^p=P, D_P(Y)=1/(pY^(p-1)). Blocks G1.

A4. Discriminant zeros of a chosen order are NOT normalized ramification. Y^2=P, V=Y(P-a)^M: disc=4P(P-a)^(2M), branches only at 0, infinity. Blocks G1.

A5. Nonnegative source-boundary/endpoint orders do NOT imply v_{E_0}(D_P^K(V))>=0 at the affine Kummer divisor over P=0. Example P=u*v-1, Y^p=P: v_{E_0}(D_P^K(Y))=1-pK<0 while both boundary attachments have order pK-1>0. cubic-target-ring-descent-obstruction.md. Blocks G1.

A6. Conductor/target-ring descent does NOT give R in C[P,Q], R in Frac(C[P,Q]), or target properness (cubic). Blocks G1/CC.

A7. C[x,y] is NOT integral over C[P,Q,R] in the actual cubic model (w=1/y: v(x)=2, v(R)=0, v(y)=-1, v(P),v(Q)>=0). Finite-target-order option closed. Blocks G1/CC.

A8. Affine-modification class-group balance gives NO cubic contradiction: N=C[x,xy,xy^2,xy^3-cy], div_N(x)=F+2E, Cl(N)=Z[E], K_N~E=div_N(dP^dQ). Blocks G1/CC.

A9. Direct module identification between the integralized Magnus principal part and the DC2 full-moment target is IMPOSSIBLE (C[P]-torsion). E (horizontal escaping divisor) and F (affine Kummer divisor Y=0) are distinct divisors on distinct models. dc2-full-moment-boundary-transfer.md. Blocks G1.

A10. Polynomial slice for R=x*C(y)+B(y), C nonconstant, is REFUTED (rational-cubic-right-factor-reduction.md §5). Blocks G1/CC.

A11. Nondividing critical-degree pair alone does NOT give original-plane descent: Jac=w control with critical degrees (4,10) fails the descent ring C[r,rw,w(c+rw),w^2(c+rw)]. Blocks G1/CC.

A12. Norm(V-PQ) is NOT a decreasing degree invariant, no universal division by P. norm-v-pq-not-degree-descent.md. Blocks G1.

A13. Regularity on the cover Y^p=P is NOT membership in the original fixed field. Blocks G1.

A14. The diagonal detector does NOT prove the residual ideal implies its regularity premise; active-gcd, Q integrality, contact, effective root, common-corner, generic Keller identities, integrality, D_Q stability, full-rank detector all insufficient. Blocks G1.

A15. S_force=0 does NOT follow from the moving-D rows (H invertible absorbs S_force). Blocks G0.

A16. Higher marked-ideal tests do NOT force S_force=0: Rhat=W^3+A X^2 W+B X^3-c X W+C X^2 has m-order two; r=-p mode invisible. Blocks G0.

A17. Endpoint flux annihilation REFUTED in cubic chart: b_(1-n)=-kappa z^2/(2p), z^(-1)J_(z,t)(A,B)=3 kappa != 0. Blocks G0.

A18. Isolated-face, fixed-D, pre-scalar-only rank arguments REFUTED. Blocks G0.

A19. Full-window source-line kernel is nonzero with nonzero scalar flux; all-digit-zero stratum satisfies the recursion but flux is H. Blocks G0.

A20. Canonical square-convolution digit defects are NOT the Euclidean remainder; naive gcd-root digit defects not two-ended-strict; raw endpoint convolution not canonical D-adic digits (three REFUTED files; countercontrol p=6,q=9, A_0=G^2). Blocks G0.

A21. Leading degree is NOT the first Laurent-tail order (actual-first-orders.md REFUTED). Blocks G0.

A22. Nonprimitive positive-part normal form and endpoint mode lattice are REFUTED and retracted (d=4,e=2,J=t^4+t+1: J^(1/2) has polynomial part t^2). Must never be revived. Blocks G0/G1.

A23. Marked endpoint powers need not divide canonical gcd-root digits. Blocks G0.

A24. The complete formal positive Magnus expression has identically zero weighted bracket term by term; scalar production must enter via negative projection, carry, another inverse sector or the opposite endpoint. Blocks G0.

A25. Semigroup/conductor/ramification/blowup data alone cannot yield the strict fixed-Keller inequality (boundary-semigroup-contact-obstruction, FALSIFIED-SCOPED). Blocks GP.

A26. Euler-characteristic/Suzuki route is a REFUTED FAMILY: chi(C_aff)=1-mu(1-chi(Delta)) reduces identically to the pointwise budget + finite flatness. docs/obstructions.md:139-150. Blocks GP.

A27. Class group and finite conductor algebra reach NONE of ((Ehat_j)^2, a_B, Camacho-Sad index); Camacho-Sad/Zariski bounds from above, closure needs from below. Blocks GP.

A28. Finite normalization is NOT a no-poles theorem (three-variable control D_a(W)=2c/(3ct^2-4t+b)). Blocks GP.

A29. No nontrivial Galois intermediate field does not imply nonsolvable monodromy or degree one (S_3 example). Blocks GP.

A30. Three generic-fiber inferences REFUTED (transverse-direction b=0; adjunction forcing e_j=1; fiber component avoiding ramified lines by general position); y^2=x^3+r^m rank refutation WITHDRAWN. Blocks GP.

A31. Every constant linear Lagrangian polarization of the graph is obstructed; descent of dG=y dx+P dQ is equivalent to Q=a y+b(x). Blocks GP.

A32. Exactness of canonical form + positive canonical boundary + A^2 open + finiteness + normality coexist without a Keller map (X_d=P1xP1 minus S_d). Blocks GP.

A33. Every integral primitive presentation has conductor meeting U whenever normalization ramifies. Blocks GP.

A34. Stafford transfer fails at the logarithmic-actor/pencil condition (at most one GOOD scalar). Blocks GP.

A35. Operator slices: both division indices equal mu; mu=1 does not follow. Artin-Schreier defeats omitted hypotheses. Blocks GP.

A36. "Prove doubled-Hessian rank<=6" is FALSE (span seven for an explicit automorphism). Blocks HC4/H6.

A37. Local cyclic divisor torsion does NOT become global torsion in the free boundary class group; no nonconstant unit on U constructed. FIRST missing global implication for GP.

A38. Local classification cannot rule out extremal quotient germs (QS/QSE realize every extremal pair). Blocks GP.

A39. Orevkov's nodal-curve theorem cannot be imported (2003 correction withdraws the JC reduction). Blocks GP.

A40. "Cover pole / nonvanishing Kummer projector => original-plane dicritical valuation" is FALSE even on an automorphism base: P=x+y^(beta p), Q=y+P^k, Y^beta=P, R=Y/(P-a)^M, T=Q+R. g1-affine-kummer-pole-countercontrol.md. Blocks G1.

A41. Riemann-Hurwitz, endpoint data and source action do NOT force Keller-sheet fixed-field invariance (P=x,Q=y, u^2=P^2-1 cover). Blocks G1.

A42. Endpoint regularity does NOT imply all-divisor regularity (two-ended endpoint regularity countercontrol; "forbidden as an inference"). Blocks G1.

A43. Endpoint proper-power symbols do NOT imply B+S_- in the original fraction field. Blocks G1.

A44. Conductor membership + endpoint-supported divisor + source invariance do NOT imply descent (nodal v^2=x(x-a^2)^2 and cusp x=s^2,v=s^3, W_m=s^m). Blocks G1.

A45. Carry-map discriminant/Fitting shortcut falsified for every beta>=3. Blocks G0.

A46. One-variable rational-map degree cannot control source-dependent D (p=2,beta=3 moving-D state). Blocks G0.

A47. Approximate-root polynomiality cannot erase later source terms; nonmonomial hypothesis in left-face theorem cannot be dropped (R=x^3y^5-3xy^2, P=R^3+y; P=x^2y^6+6y^3 with root xy^3+3/x). Blocks G0/G1 inputs.

A48. Square maximal corner does NOT suffice for corner-only descent: P=(xy^5-y^3)^2+y^5, (sqrt P)_+=xy^5-y^3+1/(2x). Blocks G0/G1 inputs.

A49. Rational symplectic identity/field attachment cannot replace global polynomiality: P=x^3y^6-x^2y^3, Q=1/(xy^2), J=1 produces a graph at infinity. Blocks G1 (opposite boundary).

A50. Degree-only / same-field / projection-drop data are not a contradiction; C(R,P,Q)=C(x,y) does not put R in the target field. Blocks G1.

## B. Hostile controls / falsifiers a producer must visibly avoid

B1. P=x+y^n, Q=y+P^k (all n>=2,k>=1): genuine automorphism, integral finite packet, transverse pole at K=k+2. Named G1 FALSIFIER. Any producer must visibly use residual nondividing-degree/two-ended hypotheses absent here.
B2. P=u*v-1, Y^p=P: endpoint orders pass, affine Kummer divisor pole. Blocks valuation transfer.
B3. P=(xy^5-y^3)^2+y^5 (corner-only descent).
B4. Y^2=P, V=Y^5 and V=Y(P-a)^M.
B5. Minimal hostile normalized model s=w, t=Rw, U0=C[s,t]: C(s,t)=C(R,w), R=t/s not in U0, J=-w.
B6. Affine Kummer pole family T=Q+Y/(P-a)^M.
B7. q=2p-1, beta=2 one-digit local family A=(t^2)^p+c(z)t: rejected only by the GLOBAL beta2 source chart via z-valuation.
B8. Multiple-digit collision states p=4,q=7,beta=2 and p=3,q=5,beta=2: index-by-index cancellation invalid.
B9. Coupled two-digit scalar flux at p=3,q=5,beta=2 from a SINGLE Magnus expression.
B10. Linked cancellation in the moving-D face, all p>=3,beta>=3,Delta=beta-1.
B11. Common-Magnus moving-D carrier p=2,beta=3,q=3.
B12. Laurent hatted collision, every beta>=3, alpha=1, p=4 (U=z t^(beta-1)).
B13. Pre-scalar tail defect p=2,q=3,beta=2.
B14. Beta2 shifted pre-scalar p=2d,q=3d constant digits: F=G^2-4a/3, R_1..R_2d=0, F not square.
B15. Deep common-factor bracket control H=w+gamma x/6: rows x^0..x^9 zero, first constant gamma/72 at x^10; long control rows x^0..x^60 zero. Falsifies fixed-row recursion.
B16. Extra-H jet and delayed-R jet controls.
B17. Delayed fresh-jet Rees control on G=w^(3m).
B18. Proper-power square syzygy H=W, R=W^4.
B19. Higher-band families beyond (72,108): Rees descent pole x^(-3M); factor tail S=F^2 pole x^(-6M); source-Rees nonzero intermediate row.
B20. Pure-monomial infinity balance, infinite (4,5,4M) family.
B21. Formal-tail/algebraic-tail recurrence controls (A=t^(beta p)+c).
B22. Carry-corrected mode ideal fixed (8,12), d=4, G=J^2.
B23. Chart-boundary rho composition family (J=0).
B24. Moving spectral Kummer nonsquare U^2-H Qbar=x^rho V.
B25. p=6,q=9 canonical square-defect endpoint controls.
B26. Source-width isolated carrier: isolation NOT universal.
B27. (75,125) public frontier (W. Strinz draft): exact local carrier obstructions but carrier NOT attached to the actual standardized pair; deeper-contact strata positive-dimensional. Mandatory stress test.
B28. GP controls: w^2=r^3-s^2 double cover; (x^2-(4/3)y^6, xy+y^4) with Jacobian 2(x+2y^3)^2; disjoint fold summands; F_2^3 transvections; PGL_2(F_3), PGammaL_2(F_4); degree-three plane control at target (4/27,4/3,1).
B29. Exact plane curves of every positive genus (exactness of Y dX does not force rationality).
B30. Named G1-lane control set: Keller identity does not see an auxiliary Kummer summand in the P-constant field; endpoint regularity does not exclude hidden affine poles; affine regularity on an auxiliary cover is not C(x,y)-membership; conductor + endpoint divisor + source invariance need not annihilate a Kummer character; semigroup/conductor bookkeeping admits hostile models. "Any proof of NV-1 that also proves those auxiliary examples is wrong."
B31. Permanent checklist (terminal-transport-support-work-packet.md:41-56): a new finite-row argument is not credible until it explains why these controls do not simply postpone the first nonzero row.

## C. Parked / blacklisted lanes and reopen conditions

| Lane | Disposition | Reopen condition |
|---|---|---|
| fixed (72,108) beta5/beta7 | regression only | theorem for an infinite family beyond that pair |
| beta7 s>=15 casework | parked | G0/G1 invariant or universal descent |
| deeper bracket rows / fixed-row recursion | parked | finite-depth theorem from an independent monotone invariant |
| nonprimitive positive-part mode lattice | RETRACTED | full-element Kummer/tail proof repairing the positive-part error; "must never be revived" |
| semigroup/conductor alone | falsified as terminal producer | coupled to determinant-one actual-pair/dicritical constraint giving a strict inequality |
| endpoint regularity alone / endpoint-only E-ideal | falsified | actual plane fixed-field identification/pole control added |
| operator/Weyl division index | consumer | new plane-specific theorem forcing mu=1 |
| HC4/H6 doubled-Hessian | conditional shortcut | genuine span-seven theorem or two-sided lowering transform |
| boundary canonical-degree balance / global-producer | PARKED-WITH-REOPEN-CONDITION | new fixed-map inequality not realized by nodal/cuspidal controls |
| nonprimitive c_*>1 | G1 consumer/stress stratum | after complete retained element + projectors + plane fixed field exist |
| universal higher band | G0/G1 stress stratum | universal T producer, source-character/pole-budget theorem, strict degree-loss invariant, or theorem beyond (72,108) |
| saturated-balance / Sigma transport | local engine | only to create a factor cut feeding G0/G1 |
| Chang-Wang group-action lane | conditional | explicit dictionary or record mismatch and STOP |
| Abhyankar-Assi contact lane | conditional | do not keep alive if it only renames gcd(G,G')|K_rho |
| rational-fibre / one-place consumers | consumer only | after geometric hypotheses proved for the actual P/pencil |

Forbidden compute churn: bracket cancellation to arbitrary depth; finite-field campaigns without a separating prediction; more fixed (72,108) elimination; sampled generic rank called universal; saturation discarding zero strata; CAS replay as independent proof.

Soft dead ends BYPASSED (not retracted): dead-end-arbitrary-completion-algebraicity-prerequisite; dead-end-unknown-cover-for-finite-packet.

## D. Recorded first gaps (verbatim from the repo)

D1 (G1, proof graph): derive one-divisor transverse regularity or a genuine Keller degree reduction using the complete source deformation, general polynomial effective root, all-polar local roots and common-corner restrictions; for g*Delta=2 the cubic has C(R,P,Q)=C(x,y), which does not put R in the target field. minimal_missing_lemma: use further original polynomial coefficients and descent to exclude or genuinely reduce the cuspidal squarefree and triple-root models.
D2 (G1, PLAN): the regularity producer is OPEN: full actual residual/source/two-ended polynomial hypotheses => v_E(D_P^K(V))>=0, or an independent contradiction/strict degree drop.
D3 (G1, packet §7): prove (24) at one generic divisor above P=0 from the additional residual/source/two-ended data, or degree loss by a different invariant; first show where nondividing degree and two-ended hypotheses exclude (22).
D4/D5 (G0, graph): uniform scalar-flux exclusion or degree loss for the explicit multimode source ideal with all moving-D, endpoint, singular, zero strata; exclude admissible multimode initial data uniformly using retained Euler forcing, zero center and the exact source-support ideal.
D6 (G0, PLAN): the producer is uniform emptiness or degree loss for this explicit multimode source ideal; new work must exploit retained multimode forcing and the full source ideal, not another finite sample.
D7: I_canonical + I_degree + I_mark^P + I_mark^Q => S_force=0 or genuine plane degree loss — no universal containment proved.
D8: nonnegative source-boundary/endpoint orders => v_{E_0}(D_P^K(V))>=0 — unsupported.
D9-D11 (GP): new strict invariant on the fixed original Keller map; the missing datum is ((Ehat_j)^2, a_B, Camacho-Sad index); first missing global implication is local cyclic torsion -> global torsion / a nonconstant unit on U.
D12 (audit): P0 = universal source-attached t-dependent multi-digit producer (G0); P1 = actual-pair fixed-field/globalization (G1), auxiliary-cover endpoint regularity forbidden as inference.
D13: producer routes are alternatives; recording consumers is not proving any producer.
D14: cuspidal parametrizations and the general g*Delta>2 producer remain open; even at g=2,Delta=2 the Type I nonzero pole, Type I cusps and Type II compulsory pole remain; finishing cubics alone would not finish JC2.
D15: attachment/globalization is the hard core; measure progress by whether G0/G1 get strictly stronger, not by the number of local strata closed.
