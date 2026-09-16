# R12-16: reviewed Fable terminal theorems and repairs

Date: 2026-09-16. Reviewer lane: `worker/r12-16-review-fable-terminal-20260916`.
Source snapshot: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

These are replacement statements, not blanket endorsements of their source files. PASS means the stated implication survives independent reconstruction. REPAIRED means use the statement and proof below instead of the original inference. Project freeze/integration gates are separate and remain pending. None of H9, H10, B16, LINE existence, or unrestricted JC2 is proved here.

## 0. Definitions and quoted foundations

Write A=C[x,y], K=C(x,y), Phi=(P,Q), J(P,Q)=kappa in C*, and mu=[K:C(P,Q)]. The Jacobian condition makes P,Q algebraically independent: differentiating a relation and using the invertible differential frame contradicts a relation of minimal positive degree. Phi is dominant and etale, hence quasi-finite and open. These facts do not assert properness or surjectivity.

For Euler statements choose positive integers m,n. Their coprimality is needed only for the weighted pencil R=Q^m/P^n. For statements requiring a zero, explicitly assume Phi^{-1}(0,0) is nonempty. This can be arranged by choosing a target centre in the dense finite-etale locus and redefining both P,Q AND V. An eigenrelation for the old V does not thereby become an eigenrelation for the new V. Nor does target translation automatically preserve a complete marked H9/H10 coefficient fibre.

For boundary statements use a common smooth projective model Y, obtained by blowups of the source projective plane, on which P:Y->P1, Q:Y->P1 and R:Y->P1 are morphisms. A resolution of R alone is insufficient. Write v_E for the NORMALIZED valuation of a prime divisor in K, and k_E=v_E(dx wedge dy). Distinguish a divisor at infinity of the source from the exceptional divisors over affine base points of the pencil. An escape divisor is a source boundary divisor where P,Q have no generic pole. When using ramification or sheet loss, additionally require its image to be a curve Gamma, not a point.

Quoted foundations, with hypotheses used here:

- **F1:** etale Jacobian criterion, formal inverse function theorem, injectivity into the completion of a regular local domain; basic normality and UFD facts for polynomial rings.
- **F2:** finiteness of normalization of a finitely generated complex domain in a finite field extension; Zariski's Main Theorem for quasi-finite separated maps, and its birational normal-target open-immersion consequence. Stacks Project, Lemma 37.43.3, https://stacks.math.columbia.edu/tag/05K0 .
- **F3:** complement of a dense affine open in a separated locally Noetherian scheme has pure codimension one. Stacks Project, Lemma 31.17.5, https://stacks.math.columbia.edu/tag/0BCQ .
- **F4:** resolution of rational maps of smooth complex surfaces by point blowups; smooth projective completion of curves; Riemann-Hurwitz in characteristic zero, where the different exponent is e-1. Stacks Project, Section 53.12, https://stacks.math.columbia.edu/tag/0C1B .
- **F5:** a regular characteristic-zero function-field extension gives a geometrically integral generic fibre, and geometric integrality spreads after shrinking the base. This is used only after relative algebraic closedness has been proved in T7, not assumed from smoothness.
- **F6 (AMS, quoted-checked):** every closed complex plane curve isomorphic to A1 is a coordinate line. K. Palka, A new proof of the theorems of Lin-Zaidenberg and Abhyankar-Moh-Suzuki, arXiv:1405.5391v2, Theorem B, page 1; Journal of Algebra and Its Applications 14 (2015), 1540012. https://arxiv.org/abs/1405.5391 . The PDF theorem statement was inspected, including a screenshot. AMS is not proved by this review.
- **F7:** constructible Euler-characteristic additivity/pushforward for complex algebraic varieties; finite etale covers multiply Euler characteristic. Used only in T10.

No quoted higher-dimensional Jacobian claim, complete-vector-field classification, or conjectural H9/H10 bridge is a dependency.

## T1. Euler frame, zeros, and local spectrum — PASS

Define

    partial_P = (Q_y partial_x - Q_x partial_y)/kappa,
    partial_Q = (-P_y partial_x + P_x partial_y)/kappa,
    V = m P partial_P + n Q partial_Q.

The two derivations are a free commuting frame dual to dP,dQ. Their commutator kills P,Q, hence is zero because the Jacobian matrix is invertible. Directly,

    V(P)=mP, V(Q)=nQ,
    [V,partial_P]=-m partial_P, [V,partial_Q]=-n partial_Q,
    div(V)=m+n.

The zero SCHEME of V is exactly the fibre ideal (P,Q): the change between its coordinate coefficients and (mP,nQ) is invertible. The fibre is finite and reduced, possibly empty unless nonemptiness was imposed. At any zero zeta, completion gives C[[P,Q]], and V is EXACTLY mP partial_P+nQ partial_Q there. Its tangent matrix is conjugate to diag(m,n); its determinant is mn, so the zero is nondegenerate. If the target centre belongs to the finite-etale locus, there are mu such zeros.

Usable scope: local/formal diagonalization and the tangent spectrum. This is not an assertion that V acts algebraically semisimply on ALL of A. That stronger assertion requires the local-finiteness conclusion of T2. No generic irreducibility assumption is needed.

Dependencies: F1, positive nonzero weights; nonempty fibre only for statements at a zero.

## T2. Constant-cofactor polynomial rigidity and local finiteness — PASS / REPAIRED

Assume a zero exists. If f in A is nonzero and V(f)=lambda f for a CONSTANT lambda in C, then

    lambda belongs to S(m,n)={im+jn : i,j>=0},
    f = sum_{im+jn=lambda} c_ij P^i Q^j.

Proof: expand f at a zero in C[[P,Q]]. Coefficient comparison gives (im+jn-lambda)c_ij=0. Positive weights leave only finitely many possible pairs (i,j). The expansion is therefore a polynomial in P,Q, and equality in the completion implies equality in A. Conversely each displayed polynomial is an eigenfunction. In particular the lambda=0 eigenspace is C and no nonzero polynomial has negative eigenvalue.

The same comparison applied to (V-lambda)^r f=0 shows there are no nontrivial generalized eigenvectors in A. Consequently the locally finite subring

    {f in A : span_C{V^j f : j>=0} is finite dimensional}

is exactly C[P,Q]. Indeed a finite invariant span decomposes into generalized eigenspaces, which the comparison has shown to be ordinary eigenspaces. Conversely every polynomial in P,Q has finite weight support.

The following statements are equivalent:

    V is locally finite on A;
    A=C[P,Q];
    V is the infinitesimal generator of an algebraic Gm-action
        with this normalization of the generator;
    all four polynomial inverse identities hold.

For Gm -> local finiteness, use the finite character support of EACH element under the coaction A->A[t,t^-1]. Do not claim all weight spaces are finite dimensional for an arbitrary Gm-action: the action of weights (1,-1) has zero-weight space C[xy]. The reverse implication follows from A=C[P,Q] and the action (P,Q)->(t^m P,t^n Q). Integrality of weights matters for this normalized Gm statement.

For the inverse identities, A=C[P,Q] gives g1(P,Q)=x and g2(P,Q)=y. Substituting these into P and Q gives (P(g1,g2)-r)(P,Q)=0 and (Q(g1,g2)-s)(P,Q)=0. Injectivity of C[r,s]->A proves P(g1,g2)=r and Q(g1,g2)=s separately.

Scope repairs: this is POLYNOMIAL constant-cofactor rigidity, not rational eigenfunction rigidity and not a theorem about variable Darboux cofactors. For P=x,Q=y, 1/x is a rational eigenfunction of eigenvalue -m. For (V+c)f=0, the forbidden-weight condition is -c not in S(m,n); using c instead has the wrong sign. A fixed negative-weight formal correction cannot terminate to a nonzero polynomial under these hypotheses. We do not assert that translating the target transfers an old terminating solution to the new V, and do not reopen the fixed-correction route. Finiteness of one coordinate's expansion alone is not the local-finiteness theorem just proved.

Dependencies: T1, F1, one zero, positive integer weights. This theorem over C supplies no nonreduced marked-source base-change theorem.

## T3. Standalone extremal angular theorem — PASS; marked bridge CONDITIONAL

Let 1<m<n be coprime, E>=1, h,k in C[z] coprime, deg(h)=mE, deg(k)=nE. Put

    W = n h' k - m h k', N=mnE, K0=mn-m-n,
    c=(lc(k))^m/(lc(h))^n, C=k^m-c h^n.

Then C and W are nonzero, deg(C)<N, and

    -k^(m-1) W = C' h - n C h',
    deg(C) = E K0 + 1 + deg(W).

Proof: the identity follows by differentiation. C=0 would contradict coprimality and positive degrees; W=0 would make k^m/h^n constant, giving the same contradiction. The leading coefficient on the right is lc(C)lc(h)(deg(C)-N), which is nonzero. Comparing degrees proves the formula.

Thus W in C* is equivalent to deg(C)=E K0+1, and to deg(C)<=E K0+1. In this case h,k,C are squarefree: a repeated root of h or k makes W vanish; a repeated root of C contradicts the displayed identity since C is coprime to h,k. The map phi=k^m/h^n has degree mnE, derivative -W k^(m-1)/h^(n+1), and passport

    over 0: m^(nE); over infinity: n^(mE);
    over c: ((m+n)E-1), 1^(E K0+1).

The index at z=infinity follows from deg(C)-N=-((m+n)E-1); the other indices follow from squarefreeness. There are no additional branch values. The associated Mason-Stothers equality follows, not the other way around without further hypotheses.

Witness: m=2,n=3,E=1, h=z^2+1, k=z^3+3z/2, W=-3. Angular exclusion remains dead.

For the SAME h,k, the H10-looking expression m h k'-n h'k is -W. That is a useful literal polynomial identity. It does not identify the complete H9 and H10 incidence schemes, both endpoints, source rows, deck characters, or nilpotent structure. Applying an R9 equality-order formula additionally requires its degree/normalization hypotheses. A universal H9/H10 bridge is CONDITIONAL on the missing complete marked constructor, not proved here.

A warning about the consolidated sheet: Mason equality by itself is weaker. h=z^2, k=z^3+1 have C=2z^3+1 and deg(rad(h k C))-1=6, but W=6z is not constant.

Dependencies: elementary polynomial algebra; the full marked bridge is NOT an accepted dependency of another theorem here.

## T4. Boundary orders, exact source rows, and cover normalization — REPAIRED

For Laurent expansions P=sum p_i(z)u^i and Q=sum q_j(z)u^j, define

    W_nu = sum_{i+j=nu} (j p_i' q_j - i p_i q_j').

Then J_{z,u}(P,Q)=sum W_nu u^(nu-1). In the specified radial substitution x=A(1/u)+z u^(-R), y=u^H, the determinant J_{z,u}(x,y)=H u^(H-R-1). The substitution is injective on C[x,y]. Therefore the COMPLETE identities

    W_nu = kappa H delta_{nu,H-R} for every nu

are exactly equivalent to the Keller identity for polynomials descending through this substitution. The source INDEX is essential. A single nonzero constant row at another index is not enough.

This substitution need not be a primitive birational chart. If v_u|K=r v_E, with residue extension degree s, then characteristic-zero differential pullback gives

    ord_u(dx wedge dy)=r k_E+(r-1),
    H-R=r(k_E+1), H=r v_E(y).

If R is nonconstant on the divisor, its degree on the chart's residue curve is s times its degree on E. The integers r, s, deg(E->Gamma), deg(R|E), and deg(P|E) must not be interchanged. The differential formula follows by writing a normalized uniformizer as a unit times u^r and differentiating; the residue extension is separable. Thus the unscaled escape window H-R<=mu-1 requires r=1. A chart of the displayed positive-H form is itself a hypothesis, not a construction of every escape divisor.

For a NORMALIZED R-horizontal divisor with poles v_E(P)=-mD, v_E(Q)=-nD, D>0, write P=u^(-mD)(h+...), Q=u^(-nD)(k+...) at its generic point. Here h,k are rational functions on E. Since k^m/h^n is nonconstant, n h'k-m h k' is nonzero. The first determinant term gives

    k_E=-(m+n)D-1.

This automatic ORDER theorem needs no global adjunction argument. It does not make the rational leading coefficients a polynomial DZ pair. Constant-Wronskian angular data require the special constant-source chart AND the polynomial degree hypotheses of T3.

Actual Keller controls, all for the identity map:

1. x=1/u, y=z u^2 is birational, with u=1/x and z=x^2 y. Its determinant in (z,u) is 1, hence k_E=0, while x has a pole. Thus an automorphism need NOT have k_E<0 at every boundary divisor. Escape => k_E>=0 is valid where defined; the converse is false.
2. x=z/u^2, y=z/u^3 is birational, with u=x/y and z=x^3/y^2. For (m,n)=(2,3), h=k=z, W=z, R|E=1/z and k_E=-6. The order is automatic but the leading pair is not a coprime DZ pair. This is not a counterexample to the SPECIAL marked H9 chart theorem.
3. Replacing the first chart's u by u^2 gives x=u^(-2), y=z u^4 and differential order 1, although normalized k_E=0. Raw differential order is not normalized discrepancy.

Non-Keller diagnostic control: P=x,Q=y^2/2, J=y, in x=z/u,y=u^2 gives determinant 2u^2 and a single constant row W_3=2. The required Keller row would be W_1=2.

Dependencies: chain rule, characteristic-zero DVR calculus, normalized valuations; T3 only when its additional hypotheses are present.

## T5. Finite completion, purity, and surviving sheets — REPAIRED

Let Z be the normalization of the target A2 in K. It is finite over the target. Its integral functions pull back into A: they are integral over C[P,Q], hence integral over A, and A is normal. Zariski's Main Theorem identifies X=A2 with a dense open j(X) in Z. One can obtain this also by applying the birational normal-target consequence to X->Z.

Let B=Z\j(X). Since j(X) is affine, F3 shows B is empty or pure codimension one. For the finite map h:Z->A2, the nonproperness set is exactly

    S_Phi=h(B).

Indeed over its complement the finite map h equals Phi. Conversely a point of B is approached analytically by points of j(X); their preimages escape every compact subset of X, while their target images converge. Thus S is empty or a pure curve, not an arbitrary union of curves and isolated points. If Phi is nonproper, resolving the graph on a blowup of source P2 gives at least one boundary divisor dominating each component Gamma. Such a divisor is rational, and its nonconstant image Gamma is rational. This does NOT establish a polynomial parametrization, one place at infinity, or an avoiding line.

No irreducible target curve can be entirely omitted. If F_Gamma is its nonconstant reduced equation and the curve misses the image, F_Gamma(P,Q) is nowhere zero on A2, hence a nonzero constant. This contradicts algebraic independence. Since Phi is etale and OPEN, its image therefore contains a nonempty open subset of each Gamma. In particular at least one affine sheet survives over a general point of every Gamma. Dominance alone is not a substitute for this openness step.

Degree one implies the FOUR inverse identities: if mu=1 then Z is the normal target itself. A nonempty B would contain a curve by F3, contradicting the preceding no-omitted-curve fact. Hence j is an isomorphism and T2's injectivity argument gives the four identities. Separately, if S is empty, Phi is finite etale; its analytification is a connected finite covering of simply connected C2, hence degree one. Thus properness is equivalent to being an automorphism here.

Choose a target centre a outside S. No component Gamma of S can be a weighted orbit closure or coordinate axis through a, since these contain a. Therefore (Q-a2)^m/(P-a1)^n is nonconstant on every Gamma. For a divisor dominating Gamma, v_E(P-a1)=v_E(Q-a2)=0. This supplies R-dicritical escape divisors under a proved global hypothesis, not a local escape exclusion.

Dependencies: F1-F4, normality of A and Z, affine-open purity, openness of Phi; elementary covering theory only for S empty => degree one.

## T6. Sheet loss and normalized ramification bounds — REPAIRED, strengthened

For an irreducible component Gamma of S, let E range over missing divisorial primes of Z above its generic point (equivalently their strict transforms on a common resolution). Set e_E=v_E(F_Gamma(P,Q)) and f_E=[C(E):C(Gamma)]. The normalized valuations have e_E,f_E>=1. On the target DVR, the integral closure is a finite torsion-free module of rank mu. Reducing a uniformizer gives

    mu = sum_{affine primes} f_i + sum_{missing E->Gamma} e_E f_E.

The affine multiplicities are one by etaleness. After deleting finitely many bad points of Gamma, separability gives f_i distinct affine points per affine residue extension. Thus for GENERAL gamma in Gamma,

    lambda_Gamma := mu-#Phi^{-1}(gamma)
                 = sum_{missing E->Gamma} e_E f_E,
    1 <= lambda_Gamma <= mu-1.

The upper bound is unconditional for a Keller map, by T5's surviving-sheet argument; it needs no extra optional assumption.

At a generic smooth point of E choose tangent/transverse target coordinates rho,sigma with Gamma={sigma=0}. Write Phi^*sigma=u^e a(z,u), a(z,0)!=0. The residue rho_E is nonconstant, so rho_E'!=0 in characteristic zero. The leading determinant is e rho_E' a(z,0) u^(e-1). Comparing with dP wedge dQ=kappa dx wedge dy proves

    k_E=e_E-1,
    e_E f_E<=mu-1, k_E<=mu-2, f_E<=mu-1.

These formulas concern curve-dominating escape divisors. They do not apply unchanged to divisors contracted to points. In a covered radial chart the correct formula is H-R=r e_E, and k_raw=r e_E-1; raw W_1=0 alone need not mean normalized e_E>=2.

Dependencies: T5, finite normalization over a DVR, separability, F4. This is accounting, not a scalar-budget contradiction.

## T7. Generic-fibre separation and existence of a deep escape divisor — REPAIRED

First supply the generic irreducibility hypothesis omitted by a bare appeal to smoothness. Let L be the relative algebraic closure of C(P) in K. It is finite over C(P). The normalization B1 of A1 in L is a smooth affine curve finite over A1. Its functions embed into A by the same normality/integrality argument as in T5, giving A2->B1.

Restrict this morphism to an affine line on which P is nonconstant. It is a nonconstant map A1->B1. It extends to a finite map P1->the smooth projective completion of B1. Riemann-Hurwitz forces that completion to have genus zero. Every point missing from B1 has preimage only at infinity of the source P1, so there is at most one missing point; affineness forces at least one. Hence B1=A1. Consequently P=F(H) for a polynomial H in A. If deg(F)>1, a root c of F' and a zero of H-c would give dP=0. This contradicts the Keller condition. Thus deg(F)=1 and L=C(P). By F5 the generic P-fibre is geometrically integral and general complex fibres are smooth irreducible curves.

Let C_p={P=p} be such a general fibre, with smooth projective completion of genus g. Q has degree mu on that completion and is unramified on the affine curve, since partial_Q(P)=0 and partial_Q(Q)=1. Let r_infinity>=1 be its number of poles. Riemann-Hurwitz gives exactly

    B_fin = 2g-2+mu+r_infinity >= mu-1.

Here B_fin is finite-value ramification on the completed curve, not the number of lost sheets. At infinity the sum of ramification contributions is mu-r_infinity; subtracting it from the full Riemann-Hurwitz formula proves the identity.

On the simultaneous resolution, a divisor with a pole of P maps ENTIRELY to infinity under P:Y->P1 and is disjoint from C_p. A finite-value boundary puncture of a general C_p lies instead on a divisor E where P_E is nonconstant and Q_E is generically finite. Such E maps onto a curve Gamma. Avoid finitely many intersection, singular and critical values of the boundary restrictions. The fibre then meets E transversely in a_E=deg(P|E) points, each with ramification e_E. Therefore

    B_fin = sum_{P_E nonconstant, Q_E finite} a_E(e_E-1).

This is the usable place-separation/different formula. Pole contacts do not directly contribute. An unramified escape with e_E=1 loses sheets but contributes ZERO to this different; P-constant boundary images do not meet the generic P-fibre. Thus 'the different is supported exactly on every escape divisor' is not the local support theorem. Nevertheless global B_fin=0 implies mu=1 and hence no escape by T5, so the global vanishing criterion can be recovered by this separate argument.

If Phi is a nonautomorphism, T5 gives mu>1, and the displayed lower bound makes B_fin>0. Some E in the sum then has

    e_E>=2, k_E>=1.

T6 yields e_E f_E<=mu-1 and hence the unconditional consequence

    every Keller nonautomorphism has mu>=3.

In addition f_E<=floor((mu-1)/2) for the chosen deep divisor. This is a necessary condition, not an upper degree bound or an exclusion of the remaining degrees. It says SOME divisor is deep, not all escape divisors.

Repair to note 15's coefficient argument: on P(z(u),u)=p one has exactly

    d/du Q(z(u),u) = (P_z Q_u-P_u Q_z)/P_z evaluated at (z(u),u).

If the determinant first appears at order e-1 and P_z is a unit, the first coefficient of Q-Q0 is W_e(z0)/(e p0'(z0)). Higher coefficients also involve z(u) and 1/P_z. The formula W_nu(z0)/(nu p0'(z0)) for EVERY coefficient is false. For example P=z(1+u)^3 and Q=u^2/[2(1+u)^2] have determinant exactly u, but on P=p the coefficient of u^3 in Q is -1, not W_3/3=0. This local exact-source control is not an alleged global Keller counterexample.

Dependencies: T5, T6, F1-F5; explicit relative algebraic closedness argument above. No independence or connectedness of a generic weighted-pencil fibre is assumed.

## T8. Formal first-normal-jet straightening — REPAIRED

At a generic point of a curve-dominating escape E, assume expansions with nonnegative indices and determinant order e-1. If intermediate coefficients p_j,q_j have been killed for j<i<e, the homogeneous row is i(p0' q_i-p_i q0')=0. Where p0' is a unit, write (p_i,q_i)=nu_i(p0',q0') and substitute z=w-u^i nu_i(w). This kills both coefficients. If p0 is constant use q0 instead. Induction gives

    P=p0+u^e p_e+O(u^(e+1)), Q=q0+u^e q_e+O(u^(e+1)),
    p0' q_e-p_e q0'=leading_source/e.

This is a FORMAL change at the generic point, with rational coefficients. It need not be an algebraic automorphism of a full neighbourhood or be regular at every point of E. The Jacobian multiplier is 1+O(u), so the determinant order and leading coefficient survive, but higher source rows change. The first bracket is not equivalent to the entire Keller equation: P=z,Q=u^2/2+u^3 satisfy the leading bracket but have determinant u+3u^2.

A single place at infinity of the image Gamma does not make all four rational jet coefficients polynomial: one must separately control the residue cover and every finite pole introduced by straightening. The deep theorem chooses one e>=2 divisor; it does not exclude all e=1 divisors.

Dependencies: T4, generic separability/unit derivative. No rational globalization or full marked-source separator follows.

## T9. One avoiding affine line implies degree one — PASS; existence CONDITIONAL

Assume an affine line L misses S_Phi completely. The restriction Phi^{-1}(L)->L is finite etale of degree mu, by T5 and the definition of S. It has mu connected components, each isomorphic to A1. For completeness, a connected finite etale cover of A1 of degree d has smooth projective completion with no finite ramification and with r>=1 points over infinity. Riemann-Hurwitz gives 2g-2=-d-r, forcing d=r=1 and g=0. This proves the component claim without assuming the whole preimage is connected.

Each component is closed in the source plane. Apply AMS (F6) to the first component to make it the coordinate line X=0. On another disjoint A1 component the function X is an invertible regular function, hence a nonzero constant a_i. The component is therefore the whole line X=a_i. The a_i are distinct.

Let ell be ANY affine linear equation of L, including a vertical line, and f=ell(P,Q). Every nonzero linear combination of dP,dQ is nowhere zero, so f is a submersion. Its polynomial equation is reduced; otherwise its differential would vanish along a multiple component. By the UFD property and the description of its zero set,

    f=c product_{i=1}^mu (X-a_i), c!=0.

If mu>=2, this univariate polynomial has a derivative of positive degree, hence a complex critical point; f would have a critical point on the corresponding line. Contradiction. Thus mu=1, and T5 yields all four inverse identities.

No special target point beyond the finite-etale locus on L is required. This proves the conditional implication, NOT existence of L for a hypothetical nonautomorphism. That constructor remains OPEN.

The projective characterization in note 21 is false: Gamma={xy=1} has two places at infinity, yet x=0 avoids Gamma and has total intersection multiplicity two at [0:1:0] on XY=Z^2. The correct criterion for a FIXED affine line is that the full projective intersection divisor on the normalization be supported over the single point Lbar intersect L_infinity, with the full Bezout multiplicity for each component. Other places at infinity of Gamma may exist elsewhere; mere tangency is insufficient. The parabola y=x^2+1 meets every affine line, so rationality alone supplies no constructor.

A separate elementary usable lemma is one-variable sufficiency. If u=Q-cP is a polynomial coordinate with partner v, the chain rule gives J_{u,v}(P,Q)=-P_v in C*. Hence P=a v+phi(u), a!=0, so (P,Q) is a triangular map followed by a linear map. The case P a coordinate is identical. With AMS, an ENTIRE fibre {Q-cP=t} isomorphic to A1 suffices at any t, not only t=0. Do not silently replace a whole fibre by a single component outside the avoiding-line argument above.

Dependencies: T5, F4, F6, UFD and units of C[t], submersion condition. No contact or H9/H10 theorem is used.

## T10. Safe Euler accounting — REPAIRED; no sign theorem

Set delta(b)=mu-#Phi^{-1}(b). Finite constructible-fibre counting and Euler pushforward give

    mu-1 = integral_{S_Phi} delta dchi.

Choose a finite set T containing all component intersections, singularities, and exceptional fibre-cardinality points. With disjoint Gamma^circ=Gamma\T, the exact expanded identity is

    mu-1 = sum_Gamma lambda_Gamma chi(Gamma^circ) + sum_{b in T} delta(b).

Equivalently the correction to sum lambda_Gamma chi(Gamma) is sum_{b in T}(delta(b)-sum_{Gamma containing b}lambda_Gamma). Its sign must not be discarded. Note 18's componentwise formula omits this inclusion-exclusion. A numerical stratification with two crossing lines, mu=3, generic fibre cardinality 2 and intersection cardinality 1 gives the correct value 2 and the advertised uncorrected value 4. This disproves the purported general accounting step, not by constructing a Keller counterexample.

After a centre outside S is chosen, let w_Gamma be the (m,n)-weighted degree of its equation. A generic weighted orbit O_c={(p,q)=(tau^m,g tau^n):tau!=0}, with g^m=c, meets Gamma in w_Gamma distinct general points. Indeed substitution in its equation has that degree and nonzero constant term; the highest-weight coefficient is a nonzero polynomial in g, and generic intersections avoid critical values. Since gcd(m,n)=1, the orbit parameterization is one-to-one. Its Euler characteristic is zero. Counting affine sheets over O_c therefore proves

    chi(Phi^{-1}(O_c)) = -sum_Gamma w_Gamma lambda_Gamma.

This concerns the ENTIRE generic weighted-pencil fibre, possibly disconnected, not a single chosen leaf. The right side vanishes exactly when S is empty. It is a criterion, not a favourable-sign inequality for atypical corrections. No positive-deficit component is thereby forced to have one place at infinity.

A direct control against a general submersion shortcut is f=x+x^2 y^2. Its gradient never vanishes: f_y=2x^2 y, and at x=0 or y=0, f_x=1. For c!=0 its fibre is parametrized by a=xy, x=c-a^2, y=a/(c-a^2); it is A1 minus two points and has Euler characteristic -1. There is no asserted Keller companion. Thus 'submersion implies nonnegative generic Euler characteristic' is false as an input to the pencil route.

Dependencies: T5-T6, F7, elementary weighted intersection counting. Neither the sign nor the decisive magnitude of the atypical correction is established.

## 11. Additional quarantined inferences

**Newton step, note 09.** The proposed coefficient selection ignores lower terms from rows whose initial weight is larger than the chosen row. Put K0=xy^2-y-1 and f=x K0^2+x^3 y^2 K0^4. In x=t^4+t^2+z t, y=t^-2, one has K0=z t^-3, v(f)=2>=0 and f(x,0)=x. The actual coefficient of t^4 is zero. But among the leading x-degrees d_j of the y-rows satisfying 4d_j-2j=4, only j=0 remains, with leading coefficient 1; the advertised formula predicts 1. The chart/valuation argument is false. This control does not purport to make the chart an escape divisor of an actual global Keller pair. A possible additional Keller restriction would have to be proved, not inserted into the failed coefficient identity. A correct initial-form argument must use the GLOBAL maximal weight, or explicitly assume no row has larger weight. No descent is recovered.

**Monomial exclusion, note 05.** The valid notion is v(f)=min_{c_ij!=0}(i alpha+j beta) for EVERY polynomial, not merely v(x^i y^j)=i alpha+j beta, which any valuation satisfies. With alpha<0 and v(P),v(Q)>=0 under the genuine min-support rule, the y-free parts of P,Q are constant. Hence J(P,Q)(x,0)=0, contradiction. The same holds in translated polynomial coordinates or with x,y exchanged. This proof does not propagate through a key-polynomial tower.

**Budgets, notes 11/16.** Divisor sums and H-bounds must use normalized R-horizontal divisors and the stated generic centre; x and y budgets each require their own excluded centre locus. They do not assert bounds for every boundary divisor. Chart H is multiplied by r. The bidegree bound mu<=2mnUV under full rectangle bounds is also a P1xP1 Bezout bound for generically finite NON-Keller maps; the claim that such a bound must fail without Keller is false. A single total-degree leading monomial is not by itself a rectangle-support hypothesis.

**B16, note 10.** The elementary definitions of ell,v and the lift identities can be retained relative to the quoted R10 source. Do not treat derived variables as independent. Raw equation counts are not independent-codimension statements: after u(0)=1,u'(0)=-3, the constant and linear residual coefficients already vanish identically, in addition to the automatic top relation. No B16 source fibre, Res_j obligation, or uniform emptiness theorem is promoted by this review.

**Evidence.** The new checker verifies 75 exact regression groups and intentional counterexamples; it does not prove the geometric theorems. Original numerical loops, tautological divisions, printed PASS labels, or nonexistent advertised checker files are not substituted for the proofs above. See the ledger and verification record for the separate gate status.
