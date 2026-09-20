# E-GENERIC 07: projective branch motion and the three-branch-value exclusion

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED; classical Wronski/branched-cover ingredients.**
Pre-write main, refreshed twice: `ca84cd0aa0225c1e4ce393f0b46733ab253516e3`.
The intervening scoped Luna review of note 05, `06-luna-review-polarization.md`, blob `d7a50f8f19a99f89fda52e78aa37d8cdfe762c98`, was read. It passes the polarized ramification consumer at scope, not its universal source producer. The changed PLAN and E-SPECIAL/09 geometric POINTED-symmetry scope were also read. No shared file is changed here.

No CAS, gate, independent review or Lean run is asserted. This note constructs the missing lift on a specified geometric sector rather than presuming that it exists on all sources.

## 1. Exact conclusions

Let k=C(t), delta=d/dt, C/k a smooth projective geometrically integral curve with g>=2, and q in k(C) nonconstant. Let R_q be the COMPLETE ramification divisor of q:C->P1. Let B_q be its reduced image in P1_k, including infinity precisely when some q-pole has order at least two. All points below are retained with every conjugate after finite separable splitting and with the uniquely extended delta.

**Theorem PM (projective motion).** The following are equivalent:

(A) A semilinear delta-lift V is regular on the entire C and tangent at every point of Supp(R_q).

(B) There are a2,a1,a0 in k such that for every finite branch value alpha,

    delta(alpha)=a2 alpha^2+a1 alpha+a0,                  (PM)

and additionally a2=0 if infinity belongs to B_q.

(C) After labeling all the geometric branch values over a finite splitting field, every cross-ratio of four distinct values is constant for the extended delta. Equivalently the branch configuration is constant up to a parameter-dependent projective transformation. For three branch values this condition is automatic.

In (B) the lift is CONSTRUCTED by

    h=a2 q^2+a1 q+a0,       V=D0+h Dq,                   (1.1)

where D0(t)=1,D0(q)=0 and Dq(t)=0,Dq(q)=1. It is not guessed from a Riemann--Roch basis. These field derivations exist because k(C)/k(q) is finite separable. On an actual normalized Keller source they are the original polynomial Keller fields.

**Theorem SC (source exclusion).** On an actual polynomial Keller plane after the legal irreducible-fiber target reduction, its hypothetical g>=2 branch cannot satisfy (A), (B), or (C). This uses the now scoped-reviewed ramification-only consumer of note 05.

**Corollary BV3 (an actual lift producer and excluded sector).** Such a hypothetical source has at least FOUR distinct GEOMETRIC branch values of q:C->P1, and some cross-ratio of four branch values is nonconstant. In particular the at-most-three-branch-value sector is excluded: the proof constructs its lift explicitly and then obtains the source contradiction.

This counts branch VALUES on P1, not missing points, boundary components, or the field degree. Unramified omitted points may add any number of further nonproper values. No theorem here assumes those extra points are preserved.

## 2. The constructive direction, including all poles and all unramified omissions

Assume (B) and take h,V from (1.1). At a finite ramification point b write

    q=alpha+u z^e,    e>=2, u a unit.

With the coefficientwise delta_z fixing z,

    V(z)=(h-delta_z q)/q_z.

Because a polynomial in q has constant e-jet at b,

    h=delta(alpha) mod z^e,
    delta_z q=delta(alpha) mod z^e,

so V(z) is divisible by z. Thus the lift is regular and tangent at EVERY ramification point, also when distinct points share the same branch value. Multiplicities e have not been replaced by simple value conditions without proof: the composition q-alpha=O(z^e) supplies the entire required jet.

At every other finite point q_z is a unit and h is regular, so V is regular. This includes every omitted unramified point. It need not preserve such a point; that is an intentional weakening of the original full logarithmic target, not a deletion from the source record.

At a q-pole of order m, ord(q_z)=-m-1 and ord(delta_z q)>=-m. If m>=2, infinity is a branch value, so a2=0 and ord(h)>=-m. Hence V(z) is divisible by z. If m=1, ord(h)>=-2, giving regularity; V(z) may have nonzero constant term, and no tangency is demanded at this unramified pole.

These checks cover the entire proper curve, including all its poles. Thus (B) implies (A) with an actual displayed h. No completeness assertion about the vector space L(E) is needed in this direction.

## 3. Why at most three branch values ALWAYS supplies that h

A genus-at-least-one finite cover of P1 cannot have fewer than three branch values in characteristic zero. If mu=deg(q), each branch fiber contributes at most mu-1 to total ramification. Two or fewer values would give

    2g-2=-2mu+deg(R_q)<=-2,

contradicting g>=1. Therefore in the present g>=2 case "at most three" means exactly three.

If infinity is a branch value, the other two values alpha1,alpha2 are distinct. Put

    a2=0,
    a1=(delta(alpha1)-delta(alpha2))/(alpha1-alpha2),
    a0=delta(alpha1)-a1 alpha1.                          (3.1)

If infinity is not a branch value, all three values are finite and distinct. Lagrange interpolation gives

    h(T)=sum_(i=1)^3 delta(alpha_i)
           product_(j!=i) (T-alpha_j)/(alpha_i-alpha_j). (3.2)

This is a polynomial of degree at most two. Formula (3.2) is a construction of h for this sector, not a dimension-based vanishing argument.

Both formulas initially lie in a finite splitting field. The system prescribing a vector field on P1 at three distinct points has a unique solution. The extended delta commutes with every k-Galois automorphism, and Galois permutations preserve the full branch-value system. Thus its coefficients descend to k. All conjugate RAMIFICATION POINTS on C remain in the local checks of Section 2, whether or not their values coincide.

The constructions retain their denominators. Zeros of alpha_i-alpha_j, discriminant factors, splitting ramification and coefficient denominators are exceptional-value records, not removable factors by fiat. The argument is over the generic field and makes no assertion of a regular special-value lift.

Sections 2 and 3, followed by note 05's source contradiction, already prove BV3. The converse and Wronski argument below prove completeness of the broader projective-motion formulation; they are not necessary to construct the three-value lift.

## 4. A finite Wronski map for a fixed complete curve and line bundle

We give the complete fact needed for the converse rather than infer it from an arbitrary interpolation subspace.

Let C0 be a smooth projective complex curve and L0 a line bundle with h0(L0)>=2. There is a linear map

    w: wedge^2 H0(L0) -> H0(L0^2 tensor omega_C0),
    s0 wedge s1 |-> s0 ds1-s1 ds0.                     (4.1)

The expression is intrinsic: after changing a local generator of L0, the derivative-of-transition terms cancel. For independent s0,s1 it is nonzero. On an open set where s0 is nonzero it equals s0^2 d(s1/s0), and in characteristic zero a nonconstant rational function has nonzero differential.

Consequently the center of this linear projective map is disjoint from the Plucker embedded Grassmannian G(2,H0(L0)). It induces a morphism

    Wr:G(2,H0(L0))->P H0(L0^2 tensor omega_C0).          (4.2)

Its pullback of O(1) is the Plucker line bundle, which is ample. If a fiber had positive dimension, it would contain a complete integral curve. The pullback of O(1) from its image point would have degree zero there, whereas an ample line bundle has positive degree on a complete integral curve. This is impossible. The proper morphism Wr is therefore quasi-finite, hence finite.

This proves finiteness ONTO ITS IMAGE for an arbitrary smooth C0 and L0. It does not claim surjectivity onto the ambient projective space or injectivity. It also does not claim that Wr is unramified. Ramified Wronski points can have nontrivial infinitesimal tangent kernels; the argument below uses an actual algebraic function-field family in a fixed finite fiber, not such an infinitesimal claim.

For a basepoint-free pencil defining q, the zero divisor of its Wronskian is exactly R_q. At finite points it has order e-1. At a pole of order m, in a local generator z^(-m) of O(E_q), the two sections 1,q have local expressions z^m and a unit; their Wronskian has order m-1. These computations include both simple and multiple poles.

## 5. Completeness of the Riccati form for an ACTUAL ramification-preserving lift

Assume (A). The compact-flow, Isom-constructibility and finite-algebraization argument in note 04 makes C constant after a finite extension. Because V is tangent to the complete ramification support, the same construction makes the marked ramification divisor constant. Its multiplicities are fixed integers. In the resulting presentation C=C0 over a function field K, V is coefficientwise delta, since the difference is a global vertical vector field and H0(C0,T_C0)=0.

Note 05's Section 6 constructs a regular V-connection on L=O(E_q), using

    L^2 = O(R_q) tensor omega_C^(-1),
    nabla(1)=-(1/2)Dq(V(q)).                            (5.1)

Note 05's Section 4 then makes this line-bundle class constant on the SAME constant curve after a finite extension: integrate the horizontal line-bundle connection and use proper flat cohomology for its degree-zero comparison bundle. This implication needs no rational-source or unit-group hypothesis. Those hypotheses enter only the later contradiction.

We therefore have one finite extension K/k and one constant presentation with C0, L0 and R0 all defined over C. The original sections 1,q of O(E_q) define a K-point of the COMPLETE Grassmannian G(2,H0(L0)). No basis of H0(L0) is being truncated. Its Wronskian has the fixed divisor R0, so its projective Wronskian is constant. Indeed H0(L0^2 tensor omega_C0(-R0)) is one-dimensional, and base change shows it already has a nonzero section over C.

By Section 4 the pencil lies in a finite scheme over C. A point of such a scheme over the field K factors through a residue field finite over the algebraically closed field C; nilpotents map to zero, so the point is constant. The pencil is consequently spanned by two fixed complex sections. Relative to their ratio r in C(C0),

    q=(a(t)r+b(t))/(c(t)r+d(t)),   ad-bc!=0,             (5.2)

with coefficients in K and delta(r)=0. Differentiation gives V(q) a quadratic polynomial in q: if M is the matrix in (5.2) and A=delta(M)M^(-1), then

    V(q)=A_12+(A_11-A_22)q-A_21 q^2.                  (5.3)

At each finite ramification point, tangency identifies V(q)'s constant e-jet with delta(alpha); at a ramified q-pole a quadratic coefficient would give V(z) a pole of order m-1, so that coefficient must be zero. Thus (PM) and the infinity condition hold over K.

Enlarge K to finite Galois over k. The original V(q) belongs to k(C), and the powers 1,q,q^2 are linearly independent over K. Their coefficients in (5.3) are therefore fixed by Galois and descend to k. This proves (A) implies (B).

This is a completeness theorem for the ACTUAL distinguished semilinear lifting problem over C(t). It does NOT assert that every arbitrary constant-jet vector on a fixed curve is controlled by quadratics. It does NOT turn a stationary specialization at one ramified Wronski point into a statement about the whole parameter family. Those stronger claims are neither needed nor proved.

## 6. Projective cross-ratios and a finite polynomial certificate

A quadratic vector field h(T)d/dT on P1 gives zero derivative to every cross-ratio when each marked point moves with velocity h(alpha). For finite values this follows directly from

    (h(alpha)-h(beta))/(alpha-beta)=a2(alpha+beta)+a1,

whose contributions cancel in the logarithmic derivative of a cross-ratio. Values at infinity are handled in the coordinate 1/T. This proves (B) implies (C).

Conversely choose three distinct branch values and a parameter-dependent Mobius transformation sending them to 0,1,infinity. Every additional transformed branch value is a cross-ratio. If all these have delta zero, they belong to C, since the constants of any finite algebraic extension of C(t) with the extended delta are C. Pulling the zero motion back gives a quadratic velocity on P1 and (PM). A branch point already equal to the fixed original infinity has zero velocity in 1/T, which imposes a2=0. Descent is the same unique-three-point argument as in Section 3.

This Mobius transformation is only an auxiliary CURVE construction. It is not applied as a rational target transformation of the original polynomial plane, and it does not replace the original q or its source record.

For a certificate without algebraic root enumeration, let

    Delta_br(t,T)=T^d+c1(t)T^(d-1)+... in k[T]

be the monic squarefree polynomial of the DISTINCT finite branch values, with ALL conjugates. The exact coefficient identity equivalent to (PM) is

    (Delta_br)_t+(a2 T^2+a1 T+a0)(Delta_br)_T
        =(d a2 T+d a1-a2 c1) Delta_br.                  (6.1)

Proof: at a simple root, differentiation of Delta_br(t,alpha)=0 makes rootwise vanishing equivalent to divisibility. The left side has degree at most d+1; comparison of its two highest coefficients gives precisely the quotient displayed in (6.1). The converse is evaluation at every root. Impose a2=0 separately if any original q-pole has m>=2.

Thus (6.1), the infinity flag and complete source branching data decide this ramification-only generic problem. A failure is an obstruction to the full lifting problem in (A), not merely failure of an arbitrary quadratic guess, because Section 5 proves completeness for this distinguished class. It remains distinct from the original full-S logarithmic problem.

Before splitting use residue-degree weighted divisors. Repeated ramification points with a common value are separate points throughout Sections 2, 4 and 5. Deduplicating their VALUES in Delta_br is valid here only because (PM) is pulled back as an e-jet at each point separately.

## 7. Original-source adapter and the proved special case

Fix the actual polynomial Keller pair after the legal target automorphism and its inverse, before forming C or B_q. The original source is still C[x,y]; the generic units and coframe are those of reviewed packets 186--187. In particular all finite ramification points of q lie among the missing generic-fiber points, but not all missing points are ramified.

Use the actual finite normalization of C[P,Q] in C(x,y), not a nonmaximal order. A finite branch value of q is the value of a height-one missing prime having generic ramification index e>=2. Unramified retained sheets above the same value do not remove it from B_q. Conversely an entirely unramified missing value is not included in Delta_br. Its omission from this BRANCH polynomial is legitimate because its actual point was checked for regularity in Section 2; it must not be erased from the original full boundary S.

In the existing source normalization-line record, write p_j(w)=P|E_j and q_j(w)=Q|E_j. For each RAMIFIED missing component p_j is nonconstant and each conjugate w_b satisfies p_j(w_b)=t. Thus

    delta(alpha_b)=q_j'(w_b)/p_j'(w_b).

Condition (PM) is exactly the following common source equation for all these components:

    q_j'(w)=p_j'(w)[a2(p_j(w))q_j(w)^2
                    +a1(p_j(w))q_j(w)+a0(p_j(w))].     (7.1)

Each point contributes its full residue field of degree deg(p_j). Every zero of p_j', every coefficient denominator and every splitting/discriminant degeneracy stays in the exceptional-value list. Infinity branching is obtained from the COMPLETE pole divisor of original q, not from this finite list alone.

The now scoped-reviewed source consumer of note 05 applies to the constructed V. For reference its SAME-SOURCE contradiction is:

    D=(2g-2)E_q-deg(q)div(dq)

is a nonzero degree-zero boundary divisor whose class has infinite order because original generic units are k*. A regular ramification-preserving lift supplies a constant polarized presentation; rationality of the actual total field makes its constant descent quotient P1, and the invariant-class/norm argument makes a positive multiple of D principal. This contradicts the original-unit calculation. No arbitrary affine source, geometric unit group, special-fiber extension, or anonymous quotient has been substituted.

Therefore (PM), (6.1) and constant branch cross-ratios are impossible for a hypothetical high-genus reduced Keller source. For THREE branch values, (3.1) or (3.2) supplies the producer explicitly, proving the exclusion rather than assuming the missing implication.

With the reviewed genus-zero/one filter, a reduced Keller pair in this specified at-most-three-branch-value sector must fall in the degree-one branch; the reviewed four-inverse-identities consumer then applies and is transported through the recorded target automorphism. This is a scoped mathematical conclusion, not unrestricted JC2.

The surviving high-genus branch now has at least three finite branch values when infinity is ramified, or at least four finite branch values when infinity is unramified, and it has nonconstant projective branch moduli. It may still have additional unramified missing points of any residue degree.

## 8. Controls against the NEW producer, not only the old full-S test

### 8.1 Mandatory odd-degree hyperelliptic families

For y^2=q^n+q+t, odd n>=5, infinity is ramified. Thus a2=0 and (6.1) reduces to the affine equation already proved impossible in E1/E-GENERIC/01. This directly rejects the ramification-only producer; it is not just failure of extra unramified boundary conditions.

For y^2=q^n+t, infinity is again ramified and h=q/(nt) works. Its branch configuration is constant after scaling. The source is localized and has the unit y, so the source contradiction of Section 7 does not apply. Its genuine special pole t=0 is retained.

### 8.2 Literal Jacobian-one localized cusp control

Use the actual family in E-SPECIAL/05, not a claimed plane counterexample. For k>=3 it has source Spec C[x,x^(-1),y], literal J(P,Q)=1, all P-fibers smooth and irreducible, both retained and missing sheets, and finite branch polynomial

    Delta_br=(T^k-t)^3+(9/4)T^2,
    d=3k, c1=0.

Every finite ramified point is missing with e=2. If k is odd, infinity is branched and already forces a2=0. Even without using that flag, the coefficient of T^(3k-1) in (6.1) forces a0=0, since k>=3 leaves the required top gap. The coefficient of T^(2k+1) then gives

    -6k t a2=-9k t a2,

so a2=0 over C(t). The coefficient of T^(2k) gives a1=1/(kt), while the nonzero constant coefficient 9/4 of T^2 requires 2a1=3k a1, a contradiction. Thus the NEW projective/Riccati criterion fails for every k>=3, including the even-k all-simple-pole cases.

This explicitly kills the proposed automatic implication from literal J=1, irreducible smooth fibers, rational nonproper curves and retained sheets to (7.1) on a localized source. Its x unit and its Laurent rather than plane-polynomial coordinates remain essential distinctions. No claim that such a configuration exists on the original plane is made.

### 8.3 Moving simple poles are genuinely allowed

On the constant genus-two curve y^2=x^5-1 take q=1/(x-t). The regular coefficientwise lift has h=q^2 and preserves all ramification points. The q-poles x=t are simple and move, so a2=1 is permitted. Its branch cross-ratios are constant because this is a Mobius change of the fixed x map. The full original-boundary logarithmic condition fails, as already recorded in note 05. The total field is not the rational C(x,y) source of Section 7, so there is no contradiction.

### 8.4 Original-plane polarization control

Note 06's original-plane all-odd-degree family has a regular unpointed compact lift but nonzero tau_E. Hence that lift cannot preserve R_q. It has exactly 2n-2 units of q-ramification on its retained generic source, so it fails the Keller coframe assumption. It must not be turned into a source example by silently deleting those points.

## 9. First remaining gap and finite review obligations

No universal producer of (7.1) is proved. The remaining high-genus class has genuinely varying projective branch configuration. It is not excluded by a count of branch values, by generic ranks, by exactness of source two-forms alone, or by the reviewed existence of a consumer.

A sufficient next source theorem would force projective branch-motion compatibility (7.1), or directly exclude its complementary nonconstant-cross-ratio case. This is strictly different from having to preserve every omitted unramified point in the old full-S formulation. The at-most-three-branch-value case is now handled by an explicit construction; arbitrary branch count and nonconstant moduli remain open.

Luna obligations are finite: independently verify the pole-order checks in Section 2; interpolation and field descent in Section 3; the no-base-point linear Wronski map and ample-line-bundle finiteness in Section 4; simultaneous constancy of C,L,R and the use of a FIELD-valued point rather than a tangent vector in Section 5; signs and top coefficients in (6.1); the precise branch versus missing source adapter in Section 7; and the all-k quadratic failure in Section 8.2. Check every source assumption of note 05 rather than treating its review as proof of the new producer. No review acceptance or computation is asserted here.

## 10. Literature and execution provenance

L. Gatto and I. Scherbak, *On Generalized Wronskians*, primary author PDF at https://www.impan.pl/~pragacz/gatto2.pdf. Read the title page and Sections 3.8--3.10, especially formula (20) on printed p.14 and the ramification/degree formula (21) on p.15. These pages were also visually inspected with PDF screenshots. The paper states the Wronski construction for complete smooth curves and gives the finite-surjective P1 example. The arbitrary-curve finite-ONTO-IMAGE lemma needed here is proved explicitly in Section 4; no claim that the paper states a stronger theorem at a different scope is made. The primary document calls itself a survey; no external proof prose is copied.

The compact-flow/algebraization and connection arguments are those written in notes 04--05, with their Stacks Isom, proper flat cohomology and curve-duality sources. The reviewed polarization consumer is used only at its actual rational-total-field, constant-unit, affine-coframe and high-genus hypotheses. The projective-motion and three-value formulations may overlap classical Hurwitz/Belyi arguments; historical novelty is unresolved. Broad web searches did not establish a priority theorem or a universal source result and are not proof inputs.

Actual execution in this note: live GitHub synchronization and dependency/review reads; primary Wronski text and screenshots; symbolic mathematical derivations written above. Not performed: CAS, repository gate, Lean, fresh independent review, local-model consultation or background work. Every exceptional-value issue remains explicitly generic; this note supplies no regular extension of the constructed field over its parameter denominators.
