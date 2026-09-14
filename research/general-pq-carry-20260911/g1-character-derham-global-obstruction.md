# G1: global character localization and the boundary cost of pole removal

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/g1-derham.md`): CONDITIONAL-PASS at the stated Keller scopes: the affine nontrivial-character no-go is sound (Theorem 1 extends nontrivial-character cohomology classes only; Theorem 2 leaves the function coefficient and the E-boundary cost polar; the principal-parts map kills only global sections' vectors); the recorded first gap `complete boundary attachment/regularity at E => h in O_(S,F)` stands as the exact unsupported arrow; the aside on the localization principle without a Keller mate is unproved and unused. Integrated as an obstruction record (outcome C) on the G1 route, which is not reopened without a representative-sensitive mechanism (bounded pole lattices, weighted full moments, a representative regular at all other boundary primes).

14 September 2026. **AUTHOR PROOF; independent computational implementation PASS; independent mathematical review pending. Outcome C at the precise scope below. G1 and unrestricted JC2 remain OPEN.** No r-collapse, B16 equality-order endgame, GGV ODE, or other open corner-machine result is a premise.

Mathematical input freeze: `ac0f7aff7025aea8ba5c8394dcbc7f16724cccac`.
Integration base: main `932a9966b7e24069d5d1af7e4ead6834464b87af`. The comparison lists no changes to the G1 mathematical inputs. This is the explicitly user-requested independent backup, not reactivation of the parked main programme.

## 0. Working packet and mathematical delta

TERMINAL CLAIM: unrestricted JC2, with all four polynomial inverse identities.
ESTABLISHED: finite Magnus packet, smooth affine Kummer cover, bounded function-pole detector, and no ordinary local E-to-F specialization.
FIRST GAP: representative-level regularity of the prescribed detector at the affine Kummer divisor from complete original polynomial P,Q.
FALSIFIER: a nontrivial-character localization-quotient cohomology class; failure of polynomial closure for a genuine Keller pair; rejecting an automorphism; an omitted boundary pole.
FORBIDDEN: identify E with F; infer function regularity from differential regularity; claim all cover cohomology vanishes; delete other poles; extend the no-go to weighted moments which do not factor through this cohomology.
CHECK: explicit contraction and telescoping proofs, symbolic jets, an independently implemented Fraction oracle, original-coordinate/target-coordinate derivative comparison, all mandatory hostile-control types. Predictions accompany the checker.

The older global-comparison note already proves top-block trace-dual blindness and unweighted exactness. Neither is claimed as new. This note constructs the global all-source character comparison and an explicit finite pole-removal operator using the complete polynomial Keller pair. It computes the exact cost of that operator at an actual escaping valuation. The resulting C-type theorem concerns **ordinary nontrivial-character class-extension obstructions**, not all global geometry.

The abstract nonresonant localization principle is standard and also holds for smooth cyclic branch pairs without a Keller mate. It is not an exclusive Keller phenomenon. The complete nonzero-Jacobian polynomial pair supplies the global dual frame, the polynomial-source operator, and the boundary-cost formula used here. Historical novelty of logarithmic nonresonance is not claimed.

## 1. Exact old gap and the two valuations

Let A=C[x,y], L=C(x,y), J(P,Q)=kappa in C^times, p>=2, and

    B=A[Y]/(Y^p-P), S=Spec B, U=Spec(B[Y^-1]), L'=L(Y).

P=0 is smooth and reduced. Eisenstein at any component of P=0 proves [L':L]=p. B is a smooth domain, and mu_p acts by Y -> zeta Y. This is the Kummer group, not the source-chart deck group or the Keller-sheet group.

The escaping valuation E is outside Spec A and has nonconstant residues P=s, Q=q0(s). Thus v_E(P)=0. Each lift E' to L' is unramified generically and has Y a unit. The AFFINE divisor F is a generic component of Y=0 on S, with centre a component of P=0 on Spec A and normalized orders v_F(Y)=1, v_F(P)=p.

For the finite packet V=f(Y)=sum_(m=0)^(p+q) v_m Y^m and K=floor(q/p)+2, the reviewed detector is

    h=D_P^K V=sum_(p not dividing m) (m/p)_K v_m Y^(m-pK).       (1)

All surviving powers are distinct and negative. In the actual p not dividing q residual sector the top coefficient survives, so h is nonzero, v_F(h)<0, and v_E'(h)=0: its residue is a nonzero rational function of transcendental res(Y). The reviewed conditional suffix is regularity at one affine F => h=0 => V in C[P] => scalar contradiction. The regularity premise remains unproved.

The old first unsupported arrow is

    complete boundary attachment/regularity at E => h in O_(S,F).   (GAP)

Its ordinary-local-specialization version is FALSE-AS-STATED. At a generic translated crossing the completed ring is C[[Y_a,t]], E=(t), P-a=Y_a^p. The E-principal-parts module is t-torsion, while C[[Y_a,t]][Y_a^-1]/C[[Y_a,t]] is t-torsion-free. Every linear map over this completed ring from the first to the second is zero. Moreover the actual generic affine F is not this crossing. No such map is attempted below.

## 2. Complete global polynomial object, domains and functoriality

Use the actual derivations

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(P_x partial_y-P_y partial_x)/kappa.

They preserve A, commute, and are dual to dP,dQ. The complete original polynomial Q is essential for this polynomial-source closure; a polynomial part of rational Q or finite boundary jet is not substituted. On B the global basis is dY,dQ, since

    dx=(Q_y pY^(p-1)dY-P_y dQ)/kappa,
    dy=(-Q_x pY^(p-1)dY+P_x dQ)/kappa.

Thus S is etale over the (Y,Q)-plane. No finiteness, properness, inverse or target-field membership follows here.

The comparison is the actual inclusion of complexes of C-vector spaces

    j*: Omega_B^bullet --> Omega_(B[Y^-1])^bullet.                 (2)

It is mu_p-equivariant and uses the same original-source cover. For 1<=i<p and lambda=i/p, suppress the factor Y^i. The REGULAR character-i complex is

    C_i^0=A,
    C_i^1=A (dP/P) + A dQ,
    C_i^2=A (dP/P wedge dQ),
    d0(a)=((P D_P+lambda)a,D_Q a),
    d1(a,b)=(P D_P+lambda)b-D_Q a.                               (3)

There is no assertion that 1/P is regular: Y^i dP/P=pY^(i-1)dY is a regular FORM. The i=0 regular lattice is different and is not included in (3). The localized complex replaces A by A[P^-1].

For a C-algebra map between such pairs preserving P,Q and Y, the dual-frame identities imply commutation with D_P,D_Q. It induces compatible pullback chain maps preserving the filtration and the formulas below; compositions agree with composition of pullback. Original polynomial source coordinate changes are a special case. Translation P-a defines a NEW cover Y_a^p=P-a with the same D_P; no identification of the two covers is asserted. Differential-complex maps are C-linear, and the explicit operators below are C[Q]-linear, not A-linear. They are not the forbidden local module map.

## 3. Global character-localization theorem

**Theorem 1 (PROVED HERE, author proof).** For every complete polynomial Keller pair and 1<=i<p, (2) on character i is a quasi-isomorphism:

    H_dR^j(S/C)_i -> H_dR^j(U/C)_i is an isomorphism for every j.   (4)

Equivalently `(Omega_(B[Y^-1])^bullet/Omega_B^bullet)_i` is acyclic. This does NOT say H_dR^j(S)_i=0. A polar function h is not closed in degree zero and is not assigned a fictitious H^0 class.

Proof. Filter the localized coefficient modules by P^-N A, N>=0, with level zero the regular complex. Equation (3) preserves the filtration. For N>=1 the consecutive quotient, with R=A/(P), delta=D_Q mod P and c=lambda-N != 0, is

    R -> R^2 -> R,
    a -> (c a,delta a), (a,b) -> c b-delta a.

Its contraction is H1(a,b)=a/c, H2(v)=(0,v/c). Direct composition gives dH+Hd=1 in all three degrees. No tangential determinant, root difference or discriminant is inverted. Finite filtration induction proves all finite quotients acyclic; every localized element has finite pole order, so their union is acyclic. Affine de Rham cohomology is computed by the global complex [S1]. QED.

The proof covers all affine components of P=0, composite p, arbitrary polynomial source observables, and every zero/repeated coefficient stratum.

Logarithmically, the residue sequence for the smooth pair (S,F) has target the differentials on F shifted by one [S2]. The group acts trivially on F and on dY/Y. Hence the logarithmic residue target has only the invariant character. The explicit contraction removes higher poles in all other characters. The invariant dY/Y has residue 1 and is a necessary negative control.

## 4. Explicit finite global pole removal

**Theorem 2 (PROVED HERE, author proof).** For a in A, N>=1 and 1<=i<p set lambda=i/p and

    c_r=(-1)^r / product_(j=0)^(r-1)(lambda-N+j), c_0=1.

Define the actual C[Q]-linear maps

    H_(i,N): A -> Omega^1_(B[Y^-1]),
    H_(i,N)(a)=sum_(r=0)^(N-1)
       c_r/(lambda-N+r) Y^i P^(-N+r) D_P^r(a) dQ;

    R_(i,N): A -> Omega^2_B,
    R_(i,N)(a)=c_N Y^i D_P^N(a) (dP/P wedge dQ).

Then the following is an equality of GLOBAL rational differentials of L':

    omega=Y^i P^-N a (dP/P wedge dQ)=dH_(i,N)(a)+R_(i,N)(a).    (5)

Proof. Differentiate one summand:

    d[Y^i P^-N a dQ/(lambda-N)]
      =Y^i P^-N a(dP/P wedge dQ)
       +Y^i P^(-N+1)D_P(a)/(lambda-N)(dP/P wedge dQ).

Use c_(r+1)=-c_r/(lambda-N+r) to telescope. Every D_P^r(a) belongs to A because the pair is actually polynomial. The last form is regular since Y^i dP/P=pY^(i-1)dY. This is a uniform induction, not a finite-sample proof. QED.

All affine poles of omega and H are contained in F; R has none as a differential. Its function coefficient relative to dP wedge dQ may still have a Y^(i-p) pole. Nothing asserts boundary regularity of H or R. Every character component of a h dP wedge dQ with a in A has this form for N>=0; N=0 is already a regular form. Retaining arbitrary original-source weights therefore does not restore an ordinary class-extension obstruction.

## 5. Exact boundary cost of THIS operator

**Theorem 3 (PROVED HERE at the stated valuation hypotheses).** At an actual horizontal finite-target divisor E with nonconstant P,Q residues, after separable residue-field extension use s=P and a parameter t to write

    Q=q0(s)+c(s)t^rho+O(t^(rho+1)), q0' c != 0, rho>=1.         (6)

Here rho is actual target ramification, not source-cover or residue-cover degree. Indeed for a reduced equation g(P,Q) of the boundary image, g_Q(P,q0) is nonzero generically and v_E(g(P,Q))=rho. If v_E(a)=-d<0, then

    v_E(D_P^r a)=-d-r*rho for every r>=0.                       (7)

Proof. Holding complete Q fixed gives

    D_P=partial_s-(Q_s/Q_t)partial_t,
    Q_s/Q_t=(q0'/(rho c))t^(1-rho)+higher terms.

For a=a0(s)t^-d+..., the unique leading coefficient of D_P a is (d q0'/(rho c))a0. The r-th leading coefficient is

    a0 (q0'/(rho c))^r product_(j=0)^(r-1)(d+j*rho),

always nonzero. This proves (7), without dropping later jets. QED.

At any lift E', P,Y are units and the cover is unramified. The order of a form is the minimum order of its coefficients in ds,dt on a smooth local model. Then

    ord_E'(omega)=rho-1-d,
    ord_E'(R)=rho-1-d-N*rho,
    ord_E'(H)=-d-(N-1)*rho.                                  (8)

The volume dP/P wedge dQ has order rho-1; dQ has order zero. The final H summand is uniquely most polar. Thus this canonical regular representative acquires exactly N*rho EXTRA boundary pole order. **This is not a minimum over all representatives.** Avoiding the cost by a different admissible representative remains OPEN.

No surface compactification with an untracked blowup list is invoked. These are valuation-by-valuation statements valid at horizontal exceptional primes as well as displayed ends. Other finite-Q divisors, Q-polar places, and special-fibre vertical primes are not set to zero. The control uses the explicit birational substitution x=rw^3+w^2,y=1/w, with Jacobian -w. Formula (8) is general in rho and independent of every forbidden corner result.

## 6. A common global curve; every pole retained

Let k=C(Q). The function field L'/k has transcendence degree one. Its canonical normal projective curve C is smooth in characteristic zero, and Y gives a finite map pi:C -> P1_(Y,k) [S3]. Both E' and the affine F are points of this SAME curve: their valuations are trivial on C(Q). For F, D_Q descends to each smooth component of P=0 and D_Q(Q)=1, so the residue of Q is nonconstant. At E', Y is a finite nonzero unit; at F it is zero.

This construction is functorial for the appropriate function-field inclusions. Constants and residue-field traces are retained; no geometric-connectedness assumption is introduced. All other horizontal exceptional valuations are also points. Divisors where Q is constant do not survive the generic Q fibre; no assertion about those special fibres is made.

Let Z0=pi^-1(0), Zinf=pi^-1(infinity), retaining ALL points and ramification indices. In particular Z0 can contain missing boundary points, not just the affine F. The same global h has poles only in Z0 and vanishes at Zinf. For any effective D supported on Z0 dominating its pole divisor, the actual principal-parts maps

    H^0(C,O_C(D)) -> H^0(C,O_C(D)/O_C) -> H^1(C,O_C)

send h to its complete principal-parts vector and then zero. Its E' component is regular. Ordinary Riemann-Roch/Serre-dual compatibility is automatic, not vanishing of its individual affine principal part. Deleting a missing point of Z0 changes the vector and is unjustified.

The global differential h dP=d(D_P^(K-1)V) has poles only in Z0 or Zinf and zero residues at EVERY point, including ramified and exceptional infinity points. Every Laurent TARGET-weight nontrivial-character monomial likewise has a Laurent primitive in Y, since the logarithmic exponent cannot occur. This old unweighted fact is not claimed as new. Arbitrary SOURCE-weight forms need not be exact; Theorem 1 says their classes extend, not vanish.

## 7. Exact C-type conclusion and remaining datum

**Scoped no-go theorem (PROVED HERE).** A proposed affine obstruction factoring through cohomology of the nontrivial-character localization quotient, or through failure of extension in (4), is identically zero for every complete polynomial Keller pair. Including all original-source polynomial observables does not repair it. Ordinary affine logarithmic residue tests in these characters have the same limitation. This class of mechanisms cannot imply regularity of the prescribed FUNCTION h at F.

This is NOT a no-go for all global geometry, H_dR(S) itself, invariant-character dual weights, marked bounded-pole lattices, specified representatives, or weighted full moments.

A cohomological repair must supply a representative-sensitive admissibility condition: for example a specified global pole lattice controlling primitives and regular representatives at EVERY other boundary prime, together with a proof that the detector cannot be removed within that lattice. Original affine polynomiality alone is insufficient: (5) always stays in that polynomial-source module while (8) increases its boundary pole order. Proving that this cost is unavoidable for every representative would require a new theorem; it is not assumed.

Weighted moments do not factor through ordinary exactness. On P1_t,

    d(1/t)/(z-t)=-dt/[t^2(z-t)]

has residues -1/z^2 at t=0 and +1/z^2 at t=z, and zero at infinity. Both finite poles must be retained. Accordingly the existing covariance G_(D_Q b)=partial_z G_b remains valid; this note does NOT kill Theta or full moments.

The first G1 gap remains OPEN: derive from complete original Q and the actual source constraints a representative-level vanishing or strict weighted bound, including all moving boundary-value poles, other boundary components, and poles of meromorphic dual weights. The ordinary local transfer remains false. This is outcome C, not B or A.

## 8. Predictions, hostile checks, and evidence

Predictions P1-P7 were fixed before the first run; P8-P12 before their respective additional tests. The companion files record them. The finite checks supplement the uniform written proofs, not replace them.

- Genuine automorphisms P=x+y^n,Q=y+P^k pass J=1 and all four inverse identities. Their nonzero affine detectors survive: (n,k)=(3,2) gives 40/(81Y^8), (6,2) gives 385/(1296Y^17). They refute class extension => function regularity, not the full residual hypotheses.
- For R=xy^3-y, P=R^4+1,Q=R^6, both polynomial parts of U=Y^6-3Y^2/2+3Y^-2/8 equal Q; U-Q starts -1/(16R^6). J=0 and (P-1)^3-Q^2=0 forbid even a field derivation D_P(P)=1,D_P(Q)=0. No nonzero-Keller conclusion is applied.
- The exact completion F=r^p+alpha*w, G=(p+1)/p*(rF-integral r^p dr) has J_rw=-alpha^2*(p+1)/p*w, but original F=R^p+alpha/y is not polynomial. G descends. Descended W_N=w(1-(-rw)^N) repairs finite jets, but the full determinant has a checked nonzero remainder. Neither is relabelled a polynomial Keller pair.
- Rational escaping P=r^4+r, Q=r^6-w^2/[2(4r^3+1)], x=rw^3+w^2,y=1/w has J_xy=1. D_P(r)=1/(4r^3+1) violates polynomial-source closure. All finite denominators are retained. For a=y^2, rho=2, successive orders are -2,-4,-6,-8; the full forms satisfy (8).
- The exact older specialization calV(T)=T^10-3T^7/2+3T^4/4-5T/64+rho gives Kummer detector 15/(8Y^2)+63/(128Y^5)-105/(4096Y^11), while its third marked derivative for s=r^4+r is regular and zero at r=0, generically nonzero. The no-local-map obstruction survives.
- The inverse-different control p=4,h=15/(8Y^2) has regular integral-weight traces and regular h dP despite a function pole. The invariant dY/Y retains residue 1. The Abhyankar pair J=C and the pair (xy,x+y), J=y-x, fail the required global scalar Jacobian.
- The old whole-P-line comparison at z=2 has residue +63/64 at P=0, sum -63/64 over all six moving poles, and zero at infinity. A quotient-algebra trace computes the complete six-pole sum, not selected numerical roots. No two-ended or exceptional contribution is discarded.

Local execution: SymPy 1.14.0 checker, **384 assertions PASS**. Independently implemented stdlib Fraction/matrix oracle, **47,594 elementary assertions PASS**, 624 nonresonant parameter cases. It imports neither SymPy nor the author checker. This is independent computational METHOD, not an independent mathematical reviewer.

The first checker failure was an unfactored rational-denominator valuation-extractor bug: as_powers_dict did not extract the w factor. Independent numerator/denominator polynomial orders gave the predicted -4 and -6; the extractor was repaired. Constant rational denominators were also correctly allowed for polynomial coefficients. No theorem or prediction was weakened to suppress a counterexample.

## 9. Arrow ledger

| Arrow | Classification | Qualification |
|---|---|---|
| Actual normalized pair -> finite packet and smooth Kummer cover | QUOTED-CHECKED | Reviewed finite-Magnus scope, not a new front end. |
| Actual source attachment -> E with nonconstant P,Q residues | QUOTED-CHECKED | Existing attachment and two-ended records at their scopes. |
| E principal parts -> affine F principal parts by ordinary local specialization | FALSE-AS-STATED | Distinct centres and the torsion obstruction. |
| Complete polynomial Keller pair -> global dual frame and complexes | PROVED HERE | Full original P,Q, not local expansions. |
| Inclusion -> nontrivial-character cohomology isomorphism | PROVED HERE | Theorem 1, all degrees and source observables. |
| Higher affine form poles -> regular form modulo exact form | PROVED HERE | Theorem 2, all supports retained. |
| Canonical reduction -> extra N*rho boundary order | PROVED HERE | Theorem 3, genuine coefficient pole, no optimality. |
| Differential-class extension -> regularity of prescribed function h | FALSE-AS-STATED | Actual automorphisms and different lattice. |
| One affine F regularity -> composition/scalar contradiction | CONDITIONAL | Reviewed suffix; regularity is not produced. |
| Complete Q/source bounds -> admissible representative-sensitive lattice or weighted bound detecting h | OPEN | Exact first remaining G1 bridge. |
| Complete global principal-parts vector -> ordinary compatibility | PROVED HERE | Automatic, not a producer. |
| Canonical curve and affine de Rham interpretation | QUOTED-CHECKED | Standard references below, at stated scopes. |

## 10. Provenance and review boundary

Read inputs: AGENTS.md, PLAN.md, docs/proof-graph.yaml; finite-magnus-transverse-packet.md; escaping-divisor-kummer-specialization-obstruction.md; g1-global-comparisons-tested.md; effective-root-characters-and-forcing-multiplier.md; dc2-full-moment-boundary-transfer.md; two-ended-dictionary-and-global-budget.md; local-boundary-cusp-lemma.md and descent-versus-boundary-cusp.md for hostile controls. The full-moment input retains its recorded reviewed DC2 provenance; no new cross-repository theorem is imported.

Primary standard references checked 14 September 2026:

[S1] Stacks Project, Section 50.3, Lemma 50.3.1, affine de Rham complex: https://stacks.math.columbia.edu/tag/0FL6 .
[S2] Stacks Project, Section 50.15, Lemmas 50.15.2, 50.15.7 and pullback functoriality, smooth logarithmic residue: https://stacks.math.columbia.edu/tag/0FMU . The all-pole contraction is explicitly proved here, not attributed to the residue sequence alone.
[S3] Stacks Project, Section 53.2, Theorem 53.2.6 and Lemmas 53.2.4, 53.2.8, projective curves/function fields, finite maps and perfect-field smoothness: https://stacks.math.columbia.edu/tag/0BXX .

AUTHOR PROOF / self-audited; independent computational method only. No independent person/agent mathematical review or formal certification. No existing terminal node is promoted or retracted. Repository-gate and older-checker outcomes are separate evidence and must be read from actual execution logs, not inferred from the local counts above.
