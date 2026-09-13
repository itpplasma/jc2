# The fold correspondence of the cubic chart: block structure and the exact regularity gate

13 September 2026. **AUTHOR PROOF (Astra one-shot, lane L-B; 292 exact
SymPy checks); independent audit pending.** Outcome: the fixed-field
reduction through the fold transposition fails at a precise algebraic step
at a cusp; the block structure of the fold correspondence and the exact
remaining global gate are recorded. Durable content:

1. **The Gamma meridian is a pure transposition.** No opposite boundary
   divisor maps onto Gamma=Phi(E): such a divisor would consume at least p
   zeros of y on the generic P-fibre while a Q-polar point supplies another
   zero, and the total available degree is p (source budget). At a generic
   point of Gamma the only removed prime is E, with ramification index two
   and residue degree one, and original affine points are etale.
2. **Block structure.** Let M be the Galois closure of L=C(x,y) over
   K=C(P,Q), G its group, H the stabilizer of the original sheet, tau the
   fold transposition. The G-conjugates of tau generate T=S_(B_1) x ... x
   S_(B_a) on equally sized blocks of size b with mu=ab; the fold
   correspondence (closure of the graph of the local fold involution) has
   k=b-1 partners over the source and target degree mu(b-1); it is a
   rational involution only when b=2 (the immersed case). At a cusp of
   order h the local group is S_(h+2) on the h+2 local sheets, so b>=h+2
   and k>=h+1; a cusp forces a block at least that large but not a proper
   block. The block field is K_block=M^(HT) with [L:K_block]=b,
   [K_block:K]=a; it equals K when G is primitive (then T=G=S_mu, allowed
   by Theorem HS). At a cusp tau does not normalize H, so M^(tau) is not a
   subfield of L; intersecting with L only recovers K_block.
3. **The regularity gate.** The elementary symmetric functions of the
   fold partners of an element of A are regular near generic fold points;
   extending regularity over the whole two-chart source requires that no
   fold block mixes retained source sheets with sheets escaping to an
   opposite missing divisor over an attained target value (a monic/DVR
   argument shows one escaping partner forces a pole in some symmetric
   coefficient). Even with regularity, a reduction still needs a
   polynomial-plane quotient, constant Jacobian, strict ordinary degree
   loss and inherited noninvertibility.
4. **Exact controls.** z=w+r^2, U=z^2+r, V=-z^5/5+(2U/3)z^3+z^2/2-U^2 z has
   J(U,V)=w, primitive boundary degrees (4,10), three ordinary cusps and
   S_5 monodromy satisfying HS; its partner sums -5U/3-r and 55U^2/9-w
   recover the whole source field, so regular partner functions need not
   give a smaller field; deleting w=1 gives an explicit pole in the product
   of partner values of 1/(w-1) while preserving S_5 and the cusps. The
   finite ordinary-cusp map F=r^2+w, G=r^3+(3/2)rw has residual equation
   t^2+rt-2r^2-3w for the second r-coordinate. The controller slice
   criterion and the coordinate Jacobians were verified, together with the
   completion and finite-row controls and the (32,48) control's first
   determinant failure at w^2.

Exact remaining gap: prove from the complete Keller equations and the full
descent ideal that no fold block mixes retained source sheets with sheets
escaping to an opposite divisor. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `aeb468deacc67755367cd3622815cdd7efd5974201a7953f8e2397f897d2cdc9`, checker SHA256 `897b7b1329910d6cab8e5d9e01f0a4b66c181f071f2516c3b3f0c4f5bc8f7fb8` (copied
verbatim as `check_fold_correspondence_block_structure.py`).

The lane text follows unchanged.

---

# Fold correspondence and monodromy: bounded lane LB

Started 2026-09-13 19:34 UTC. All work is read-only with respect to the repository. No delegation, network use, or state-changing git commands are authorized. Deadline: 20:28 UTC.

## Working packet (initial; frozen before calculations)

TERMINAL CLAIM: Original unrestricted JC2 over C, with all four polynomial inverse identities, or an exact genuine plane Keller counterexample. OPEN. The bounded lane seeks immersion of the boundary parametrization in the stated triple-root chart, or a fully polynomial strict-degree Keller reduction from a cusp.

ESTABLISHED: The user-specified chart and audited repository statements are inputs, pending scope verification. In particular J_rw(F,G)=-kappa*w, exact descent to A, rectangle bounds, the local cusp identities, and the immersed cyclic reduction. Finite-row approximants and the near-Keller pair are hostile controls, never actual counterexamples.

FIRST GAP: Does the generic fold transposition yield an intermediate polynomial Keller quotient when its continuation around a cusp becomes a multivalued correspondence? Determine its actual correspondence degree and the integrality/pole obstruction before claiming a reduction.

FALSIFIER: A finite polynomial cusp map satisfying all hypotheses used in a proposed group-theoretic or regularity implication but violating its conclusion; or an exact pole in symmetric functions of fold partners. A control missing global descent does not falsify a theorem using full descent and must be labelled accordingly.

FORBIDDEN INFERENCES: local/finite-row cusp exclusion; coefficient-field or Galois-closure fixed-field descent promoted to plane polynomial descent; normal closure confused with the original sheet field; a multivalued correspondence treated as a birational involution; the two boundary ends treated as interchangeable; zero strata discarded; finite computation promoted to proof; near-Keller controls treated as Keller.

CHECK: Read the designated local and global notes. Prove the group-action statements with exact field inclusions; verify the controller slice criterion and Jacobian transformations; test stated predictions using exact SymPy identities on the supplied hostile controls and explicit finite cusp maps. Stop at the first unproved bridge.

## Predictions recorded before computation

P1 (field/group audit): For a degree-N connected cover with sheet stabilizer H and a selected fold partner j, the generic degree of its irreducible correspondence over the source is the H-suborbit size [H:H intersect gHg^{-1}], where g sends the selected sheet to j. A cusp forces an S_(h+2) local sheet action, but does not alone force imprimitivity or a smaller intermediate field inside the sheet field.

P2 (finite cusp control): The standard polynomial cusp map (u,v) -> (u,v^3+u*v), expressed in coordinates whose critical curve is w=0, should have determinant a nonzero multiple of w, an ordinary cusp boundary, full S_3 monodromy, and a degree-two fold-partner correspondence. Symmetric partner coordinates should be polynomial, while the source sheet field has no proper intermediate field. This would refute regular symmetric functions => smaller Keller quotient under those hypotheses alone.

P3 (descent audit): The controller slice criterion is an exact divisibility test, with no saturation or deletion of zero slices. Its displayed Jacobian identities should hold by the chain rule. The total-degree bound on the positive part must be derived from both x-degree and the y rectangle, not assumed from descent alone.

P4 (scope control): The supplied exact arbitrary-cusp chart pair should pass the full chart determinant but fail global descent; its descending finite approximants should pass only a prescribed finite determinant depth. The (32,48) pair should satisfy its recorded descent and boundary congruence but fail the exact determinant in row w^2. Neither supplies a genuine plane Keller counterexample.

## Source audit and refined predictions (before the lane checker)

Repository HEAD first observed: `0d8332cf80518223059c15e86b6bb1981ba982cf` (read-only query). The designated local cusp, immersion, descent, two-ended, HS, obstruction and near-Keller notes have been read. HS and the entire-boundary budget remain AUTHOR PROOF inputs with independent review pending; the bounded two-ended audit is conditional on them. No external theorem has been fetched or independently verified here.

Notation repair: use `delta(r)=gcd(f',g')`, `D=deg delta`, `d_num=gcd(p,q)`, `mu=[L:K]`, and `M` for the Galois closure. The user and several source notes reuse d and X; below `N=Spec A` is the two-chart surface, `Xbar` is the finite normalization, and `X0=xy^2` is the slice variable.

P5 (global meridian, refined after reading the full source budget): A priori the meridian around Gamma is the product of the cycles from EVERY boundary divisor over Gamma, not merely the visible 2-cycle. However the actual pure-edge model should exclude every opposite divisor over Gamma: Gamma has P-degree p, whereas the complete opposite y-zero budget is strictly less than p. Equivalently, the primitive-y equation has numerator degree in Q at most p-1 and would acquire a Gamma factor of Q-degree p if an opposite divisor mapped there. Thus the actual Gamma meridian should be a PURE transposition. The suggestion that the other end also maps onto Gamma is not a proved premise; it is predicted to be incompatible with the established budget.

P6 (group repair): Once the Gamma meridian is a pure transposition tau, the graph of all G-conjugates of tau has equally sized connected components of size b. Its edge-generated subgroup is a product of S_b factors. The fold correspondence should have k=b-1 partners over the SOURCE, with b dividing mu; at a cusp b>=h+2. This produces a block field inside L, but it can equal K when G is primitive. A cusp does not force more than one block.

P7 (regularity gate): At generic E the full fold-partner symmetric functions of elements of A should be regular because the only missing finite-normalization divisors are opposite and none maps to Gamma. Extending this statement over the entire two-chart source requires proving that no partner can reach an opposite missing divisor over an attained target value. A monic-polynomial/DVR argument should show that one such escaping partner forces a pole in at least one elementary symmetric coefficient; cancellations in a single trace cannot repair all coefficients.

P8 (controller completeness): For the literal chart, negative source slices S_(-k)(X0) must also satisfy X0^ceil(k/2) | S_(-k), and k<=2p for a component of x-degree p. The positive part has total degree p by x-degree and exact slice divisibility; rectangle and pure-edge hypotheses are retained separately. Neither the positive part nor the boundary f(r) replaces the complete negative-slice data.

P9 (explicit coefficient control): In the exact cusp family F=r^2+w, G=r^3+(3/2)rw, the residual equation for a second r-coordinate t should be t^2+rt-2r^2-3w. Its two partners have sum -r and product -2r^2-3w. These are regular on the whole chart but do not generate a smaller intermediate field: the sum already recovers r, and the product then recovers w. This is a full-hypothesis control for the implication from regular partner functions to a smaller field, not an actual descending Keller pair.

P10 (stronger S5 control, before execution): Use the repository's complete noncoprime chart control

    z=w+r^2, U=z^2+r,
    V=-z^5/5+(2U/3)z^3+z^2/2-U^2*z.

The map (r,w)->(U,z) is a polynomial automorphism, J(U,V)=w, and the target extension is finite of degree five. Its boundary degrees are (4,10), primitive and nondividing; delta is proportional to 4r^3+1 and has three simple cusps. Its only branch curve has pure-transposition inertia, hence its connected degree-five monodromy is S5 and satisfies HS's support inequality 2<=floor(5/2). Its four fold partners have polynomial symmetric coordinates. Their sums should recover the entire source field, since the all-sheet traces are Tr(z)=0, Tr(r)=-5U/3 and Tr(w)=55U^2/9. This controls every hypothesis of a GROUP/FIELD claim using these properties, but fails the original ring A exactly by the displayed y^(-2) pole. It is NOT a control satisfying the full original Keller setting.

P11 (regularity control, before execution): Restrict the finite ordinary-cusp map F=r^2+w, G=r^3+(3/2)rw to the smooth affine source W={w!=1}. The function a=1/(w-1) is regular on W. The elementary symmetric functions of a on the two other sheets should have a pole on the retained source over the target (1,0), where one partner reaches (r,w)=(0,1). The retained points (r,w)=(+/-sqrt(3),-2) are noncritical. This is an all-hypothesis control for generic-fold regularity => all-source regularity on a normal affine source; W is explicitly not the two-chart surface N, and it does not satisfy the original-plane descent hypothesis.

## 1. The controller slice tool is valid, with the full negative part retained

**PROVED HERE (elementary algebra, literal chart).** Write an original polynomial H as

    H=sum_h y^h S_h(X0),   X0=xy^2,
    S_h(X0)=sum_a [x^a y^(2a+h)]H * X0^a.

Substitution of X0=c+rw and y=1/w gives

    H=sum_h w^(-h) S_h(c+rw).

Assign weights wt(r)=1 and wt(w)=-1. Different h have different weights, so their Laurent terms cannot cancel each other. For h>0, Taylor expansion gives terms S_h^(j)(c) r^j w^(j-h)/j!. Absence of negative w exponents is equivalent to S_h^(j)(c)=0 for every 0<=j<h, namely (X0-c)^h divides S_h. For h<=0 no negative w exponent occurs. This proves both directions of the proposed test, with zero slices included.

If deg_x H=p, then deg S_h<=p. Thus a nonzero positive slice has h<=p and T_h=S_h/(X0-c)^h has degree at most p-h. The positive part

    frak_f(r,X0)=S_0(X0)+sum_(h=1)^p r^h T_h(X0)

has total degree at most p. The pure edge [x^p]H=y^(3p) makes S_p=(X0-c)^p and hence the part has total degree exactly p and r^p coefficient one. In fact that pure edge gives the stronger strict x-degree bound on all other slices; it is unnecessary to delete any of them. The y rectangle remains a separate hypothesis, rather than a substitute for descent. The total-degree estimate itself follows already from x-degree and slice divisibility.

For h=-k<0, original polynomiality b=2a-k>=0 implies

    X0^ceil(k/2) divides S_(-k),   1<=k<=2p.

In (s,X0), s=1/r, the complete expression is

    H=frak_f(1/s,X0)+sum_(k=1)^(2p) [s(X0-c)]^k S_(-k)(X0).

All negative slices are retained, including zero slices. The boundary is f(r)=frak_f(r,c). The tool does not make frak_f alone into the complete source pair. A subsequent w-dependent depression must be transported back to this literal chart before applying these conditions.

Direct Jacobian calculation gives

    J_xy(r,X0)=-(X0-c)y^2=-r^2/(X0-c),
    J_(r,X0)(x,y)=-(X0-c)/r^2,
    J_(s,X0)(x,y)=X0-c,
    J_rw(x,y)=-w.

Therefore the two displayed controller determinant identities and the chart identity follow exactly by the chain rule. No identity is evaluated across a rational-coordinate pole without transport to the relevant chart.

## 2. No opposite boundary divisor maps onto Gamma

**PROVED HERE, from the audited actual-source pole/trace input.** Theorem used: `cubic-actual-field-trace-polynomial.md` sections 2, 4 and 5. It supplies all of the following at the actual triple-root scope: y is primitive over K; the finite normalization Xbar contains N openly; E is the only pole divisor of y in Xbar; every B in Xbar minus N has v_B(y)>0 and v_B(x)<0; and

    Gamma(P,Q) Y^mu+A_2(P,Q)Y^(mu-2)+...+A_mu(P,Q)=0,
    deg_Q A_mu<=p-1,
    A_mu=C*Gamma_0*product_B Gamma_B^(b_B f_B),

where b_B=v_B(y)>0, f_B>0, and every missing prime is retained. Here deg_Q Gamma=p. If any Gamma_B equals Gamma, its nonzero factor alone would make deg_Q A_mu>=p. Polynomial products cannot cancel degree. This is impossible. The same degree argument separates the original axis image Gamma_0 from Gamma. No multiplicity is saturated away.

A direct geometric version checks the dictionary independently. On the projective generic P=s fibre, y has degree p, and E supplies all p simple poles. Every finite-target opposite divisor over Gamma would give at least p zeros, since Gamma has degree p over the P-line. But Q is a nonconstant function on this projective fibre, so it has a pole, and every Q-polar point is another zero of y. The zero divisor would have degree greater than p. This argument uses the actual generic fibre and the proved complete y-pole budget, not merely a sampled valuation.

Thus the phrase "the other end also maps onto Gamma" cannot be used in this setting. The opposite end is needed in other residue calculations, but its finite-target images are different curves. A residue cancellation is not an identification of target components.

At a generic point of Gamma, the only removed prime is E, of ramification index two and residue degree one. Original affine points are etale. Consequently the global generic meridian sigma_Gamma is a **pure transposition** tau, fixing every other sheet. This is stronger than an a priori statement about the visible local fold.

## 3. Exact degree and block structure of the fold correspondence

**PROVED HERE (finite group and field theory, conditional on the actual cover).** Put K=C(P,Q), L=C(x,y), let M/K be the finite Galois closure, G=Gal(M/K), and H=Gal(M/L), the stabilizer of sheet 1. Label the local fold partner by sheet 2, with tau=(1 2) as established above.

In general an irreducible component of the off-diagonal fibre product corresponds to an H-double coset HgH. Its degree over the FIRST SOURCE is

    k=[H:H intersect gHg^(-1)]=#(H orbit of g(1)).

Its function field is M^(H intersect gHg^(-1)). This is a source-relative degree; the degree over the target is mu*k. For the fold component take g=tau. Its closure is symmetric under interchange of the source factors, since tau=tau^(-1); this does not make it the graph of a rational map.

To determine k more precisely, form the graph on all mu sheets whose edges are the supports of all G-conjugates of tau. Let its connected components be B_1,...,B_a, each of size b. Transitivity of G makes the sizes equal and permutes the components transitively; hence mu=a*b. Edge transpositions of a connected graph generate the full symmetric group (a path produces the transposition between its endpoints by conjugation). Therefore

    T=normal closure_G(tau)=S_(B_1) x ... x S_(B_a).

These components are G-blocks. The stabilizer H of 1 contains every permutation of B_1 minus {1}, as well as the symmetric groups on the other blocks. Therefore its orbit on sheet 2 is exactly B_1 minus {1}, and

    k=b-1,   b divides mu.

The fold correspondence has degree b-1 over each source projection, degree mu*(b-1) over the target, and its unordered version has target degree mu*(b-1)/2. It is a rational involution only when b=2.

At a cusp of order h, the finite germ has degree m=h+2. Its connected local covering is generated by simple-fold meridians, each a transposition, so its local group on those m sheets is S_m. One can take the meridians on the local branch contributed by this cusp; by section 2 they fix all sheets outside that germ. All m sheets therefore lie in one graph component. Hence

    b>=h+2,   k>=h+1.

This is a lower bound, not k=h+1. A cusp forces a block at least that large; it does not force a proper block. If G is primitive, the graph is connected, T=G=S_mu, and k=mu-1. Symmetric groups are allowed by HS. In the actual cuspidal setting the entire-boundary budget gives mu>=3+deg(delta)>=4, so the pure transposition already has support 2<=floor(mu/2). HS adds no cusp contradiction.

The correct intermediate field is

    K_block=M^(H T),
    [L:K_block]=b,   [K_block:K]=a.

It may equal K, namely when a=1. Calling its existence a strict intermediate-field reduction would discard this essential stratum.

### The first false fixed-field inference

At a cusp b>=3. Choose a third sheet in B_1. Then (2 3) lies in H, but tau(2 3)tau=(1 3) does not. Thus tau does not normalize H, so tau does not act on L. The expression L^(tau) as an involution-fixed subfield is undefined. Using M instead repairs the notation but not the claimed inclusion:

    M^(<tau>) need not be a subfield of L,
    L intersect M^(<tau>)=M^(<H,tau>)=K_block.

The final equality holds because H already contains all the other-block symmetric groups and S_(B_1 minus {1}); adjoining tau supplies S_(B_1). This is the first algebraic obstruction to the suggested fold-transposition quotient. It occurs before polynomiality or degree estimates.

### Local transposition versus a global deck involution

A central pure transposition in a transitive action would have G-invariant two-point support, forcing mu=2. Thus for mu>2 the pure Gamma transposition is not central. In the immersed cyclic reduction the global deck involution commutes with monodromy and acts without fixed sheets on the generic fibre: it is a product of mu/2 transpositions. The local transposition and this global deck permutation must not be identified. This does not dispute the proved cyclic reduction; its explicit polynomial construction supplies what a group-only argument does not.

## 4. Partner regularity: the precise global gate

For a in A, let a_2,...,a_b be its values on the b-1 fold partners of sheet 1. The elementary symmetric functions of these partners are H-invariant rational functions in L. Symmetric functions of the FULL block, including a_1, are in K_block. These are different constructions.

At the generic point of E, all partners lie at finite points of N: section 2 excludes opposite missing points over Gamma. Thus the partner coefficients of a are regular there. A local analytic fold involution gives the same fact for its one local branch, but says nothing about all continuations at other divisors.

Here is an exact necessary-and-sufficient valuation test. For a source prime D, fix an extension of its DVR valuation to a field containing all partners. Then

    all elementary partner coefficients are regular at D
      iff every a_i has nonnegative valuation.

The reverse implication is direct. For the forward implication, each a_i is a root of the monic polynomial with those elementary coefficients; a negative valuation would make its leading monomial the unique term of smallest valuation, impossible. This proves that cancellation in one trace cannot repair every symmetric coefficient.

In particular, every missing opposite prime B has a pole of x, and x belongs to A. If continuation puts a sheet approaching B in the same fold block as a retained source sheet over its target curve, at least one elementary symmetric function of the partner x-values has a pole on N. To conclude global A-membership one must prove the following **block separation statement** from the complete source equations:

    Over every opposite target curve, no fold block contains both
    a retained sheet of N and a sheet tending to Xbar minus N.

This is the exact first unproved GLOBAL regularity implication. Full determinant, finite support and the slice ideal have not been shown to imply it. It is not a condition on the local cusp alone. In particular regularity near E is not a proof of this assertion.

If G is primitive and N is nonfinite, that assertion actually fails. There is a missing divisor, and the whole mu-sheet set is one block. Over a generic point of its image, at least one original source sheet remains: the entire-boundary budget gives every removed weight m_D<=M<=mu-1. The missing x-pole is therefore a partner of a retained sheet. Some partner coefficient is nonregular. This conditional statement uses the AUTHOR PROOF entire-boundary budget at its stated scope; it does not assert that N is always nonfinite.

Even if all partner coefficients were regular, they need not give a smaller field, a polynomial plane, a constant-Jacobian quotient pair, or ordinary degree loss. If G=S_mu, the full-block coefficients are in K and the partner coefficients can recover L itself. If a>1, the block field is a proper intermediate field, but a smooth affine surface with that function field has not been proved to be A^2. The four reduction obligations remain distinct: polynomial plane coordinates, a nonzero constant determinant, strict ordinary degree loss, and inherited noninvertibility.

The surviving conditional suffix is therefore only this: prove block separation/integrality and construct an actual polynomial plane representing K_block (or a different explicit pair); then verify all four reduction obligations directly. None is supplied by M^(<tau>) alone.

P12 (bounded group and budget checks, before execution): In S5 the partner orbit has size four and <H,tau>=S5. In S3 wr C2 on six sheets the partner orbit has size two and the generated block field has degree two over K; both groups admit a local S3. Thus neither h nor the existence of a cusp determines k. In C2 wr S3, the product of the three disjoint swaps should be central and the individual fold swap should not. A scalar two-ended witness (p,q,d_num,mu,D)=(8,12,4,6,1), one opposite divisor (rho,f,delta,b_y)=(2,1,2,1), zero opposite point correction, axis degree two, four simple y-zero polar points with Q pole orders (3,1,1,1), and generic P genus one should satisfy all displayed scalar degree/Hurwitz budgets. This is only arithmetic feasibility; no cover or Keller map realizing the witness is asserted.

P13 (near-Keller replay, before execution): The explicit (32,48) pair in gcd16-corner-normalization-and-controls.md should pass both face equations, both descent tests and the row-one congruence after r=u+3w/4. Its complete determinant should have coefficient 108 at w, and w^2 coefficient -1683/8 at r=0. Direct original differentiation at (0,0) and (1,0) should give -257445/16 and -1715265/128. These full checks must fail the Keller condition rather than accidentally accepting the truncated congruence as sufficient.

## 5. Exact controls and their precise scopes

### 5.1 Finite noncoprime cusp map with S5 monodromy

**PROVED HERE as a control, with its polynomial formulas quoted from `rational-cubic-right-factor-reduction.md` section 4.** Put

    z=w+r^2, U=z^2+r,
    V=-z^5/5+(2U/3)z^3+z^2/2-U^2*z.

The inverse coordinates are r=U-z^2 and w=z-(U-z^2)^2, so (U,z) is a polynomial coordinate pair of determinant one. At fixed U, partial_z V=w. Hence J_rw(U,V)=w exactly, and the map is finite of degree five because z satisfies the monic equation

    z^5-(10/3)U z^3-(5/2)z^2+5U^2 z+5V=0.

On E its primitive polynomial parametrization is

    f=r^4+r,
    g=-(8/15)r^10-(4/3)r^7-r^4/2.

The degrees are (4,10), with gcd two and 4 not dividing 10. A constant scaling makes g monic if desired. All positive w rows satisfy the stated depressed bounds. The derivative gcd is proportional to 4r^3+1, which has three simple roots, so there are three ordinary cusp germs. Every zero stratum is retained.

Primitivity has an elementary certificate. A common polynomial right factor would have degree dividing gcd(4,10)=2. A monic quadratic right factor of r^4+r would have zero linear term by comparison of the cubic coefficient, and could then produce no linear term in f. Thus no proper factor exists. The corresponding rational-function statement follows from the unique pole at infinity, as in the repository's one-variable factor argument. The normalized boundary is A^1 and has one place at infinity.

There is only one branch curve: the map is finite and its critical divisor is the irreducible line E. Its generic inertia is one transposition. Connectedness and normal generation of complement monodromy by its branch meridians imply that G is generated by transpositions and is transitive. The transposition graph is connected, so G=S5. Its minimal support is two, and it satisfies exactly HS's numerical inequality 2<=floor(5/2). This is a geometric, characteristic-zero S5 control, not just a permutation list. It also gives k=4 although every cusp has h=1.

The complete symmetric functions of the four other r- and w-coordinates are polynomial on C^2_(r,w): all coordinates are integral over C[U,V], and their symmetric coefficients lie in the normal source ring. Exact traces, checked independently by multiplication matrices in the degree-five quotient algebra, are

    Tr(z)=0,   Tr(r)=-(5/3)U,   Tr(w)=(55/9)U^2.

Therefore

    sum_(partners) r_i=-(5/3)U-r,
    sum_(partners) w_i=(55/9)U^2-w.

Together with K these coefficients recover r and w and hence the entire L. Thus **globally polynomial partner symmetric functions do not imply a smaller field**. In the same control H=S4, <H,tau>=S5, and [M^(<tau>):K]=60 while [L:K]=5. The proposed fixed field is outside L; its intersection with L is exactly K. Every group/field hypothesis of these rejected implications holds in this control.

The precise missing original-source hypothesis is visible without approximation:

    U(-c*y,1/y)=c^4*y^4+(2c^2-c)y+y^(-2).

It is not in A. This control does NOT satisfy the full original polynomial Keller setting, the full two-chart boundary budget, or a prescribed d_num=4. It refutes the group/field implication at its exact stated hypotheses, not a theorem using the complete original descent ideal. Any claim that it is an all-hypothesis JC2 counterexample would be false.

### 5.2 A pole control for continuation of partner coefficients

For the finite ordinary-cusp map

    F=r^2+w, G=r^3+(3/2)rw,

eliminating a second sheet gives

    G(t,F-t^2)-G(r,w)=-(t-r)(t^2+rt-2r^2-3w)/2.

The discriminant 9r^2+12w is not a rational square. Thus the two other sheets form an irreducible correspondence. Their r-sum is -r and r-product is -2r^2-3w: even this smallest example already recovers the entire source field from its polynomial partner coefficients. Its S3 group fails HS, so this smaller example is never used as a control for an HS-based assertion; the preceding S5 example supplies that scope.

Now restrict this same map to the smooth normal affine source W={w!=1}. Let a=1/(w-1), regular on all of W. The omitted line w=1 is disjoint from E. Write t_1,t_2 for the two partner r-values, w_i=F-t_i^2, and set

    D0=3r^2(w+1)+(2w+1)^2.

Exact symmetric calculation gives

    (w_1-1)(w_2-1)=D0,
    sum_i 1/(w_i-1)=(-3r^2-4w-2)/D0,
    product_i 1/(w_i-1)=1/D0.

These coefficients are regular at a generic fold point, since D0(r,0)=3r^2+1 is not identically zero. At the retained noncritical point (sqrt(3),-2), the target is (1,0), one partner is the omitted (0,1), D0=0, partial_w D0=-3, and the trace numerator is -3. There is a genuine divisorial pole on the retained source. It cannot be removed by cancellation. This verifies every hypothesis of the rejected implication **normal affine source + a globally regular function + generic-fold regularity => all-source partner regularity**.

W is not the actual N; it has the nonconstant unit w-1 and does not contain the required original A^2 chart. This is a hostile control for the regularity bridge with only the named weaker hypotheses. The actual block-separation question remains unproved, rather than falsely refuted using a missing hypothesis.

### 5.3 The supplied completion and finite-row controls

For arbitrary centered monic delta of degree D>=1, put p=D+1, q=D+2, f'=p*delta, g'=q*r*delta. For alpha!=0,

    F_inf=f+alpha*w,
    G_inf=g+alpha*(q/p)*r*w,
    kappa=alpha^2*q/p.

Direct differentiation proves J=-kappa*w, with no restriction on repeated or squarefree roots. The first-row multiplier is alpha/p and the cusp congruence is an identity. But w=1/y is not in A.

For N>=0 define a_N=(-1)^N/c^(N+1) and

    S_N=w(c+rw)/c * sum_(j=0)^N (-rw/c)^j
       =w+a_N*r^(N+1)*w^(N+2).

Its expression in the generators rw and w(c+rw) proves S_N in A. Replacing w by S_N in both components gives

    J(F_N,G_N)=-kappa*S_N*partial_w S_N
      =-kappa*[w+(N+3)a_N r^(N+1)w^(N+2)
                   +(N+2)a_N^2 r^(2N+2)w^(2N+3)].

The chain-rule proof is exact for arbitrary delta. If D>=N+2, the full rectangle and positive-row bounds survive. Every row through w^(N+1) agrees, but the displayed first later defect is nonzero. The finite check uses N=0,1,2,3 and symbolic c,alpha; the general identities above are the proof. Symbolic free coefficients and explicit repeated-root examples retain the zero strata. Neither completion nor agreement to every prescribed finite depth supplies finite-support descent of the exact chart pair.

### 5.4 Near-Keller (32,48) control

The checker reconstructs the explicit H,T1,T2 formulas in `gcd16-corner-normalization-and-controls.md` section "Explicit complete non-Keller instance". It independently differentiates the original P,Q, selects both faces from their expanded support, verifies the controller's source slices and the chart's diagonal descent conditions, and checks the full boundary/field certificates. The depressed first-row multiplier is L=1 and the complete row-one congruence holds with kappa=-108.

It first fails the full determinant at w^2, with coefficient -1683/8 at r=0. Independent original-coordinate values are

    J_xy(P,Q)(0,0)=-257445/16,
    J_xy(P,Q)(1,0)=-1715265/128.

These unequal values certify non-Keller behavior. The factor-field replay uses the exact gcd of F(1,t)-F(1,w) and G(1,t)-G(1,w), with both leading degrees preserved, and the exact boundary divided-difference gcd. These are behavioral algebraic certificates rather than assertions that a source file matches the patch.

No claim in this lane excludes this control using only its valid faces, descent, field identities or row-one data. The new pure-transposition conclusion uses the full actual Keller trace/pole theorem, which this control does not satisfy.

P14 (strengthening the regularity control, before computation): Delete w=1 from the SAME finite noncoprime S5 map of section 5.1, preserving its complete critical line E and its cusps. At the target (U,V)=(1,-1/30), the degree-five equation multiplied by six should factor as

    (z-1)*(6z^4+6z^3-14z^2-29z+1).

The root z=1 is the deleted point (r,w)=(0,1). The quartic should be coprime to both w(z)=z-(1-z^2)^2 and w(z)-1, and squarefree. Thus all four remaining points are retained and etale. For a=1/(w-1), the product of its four fold-partner values should be

    (w-1)/Norm_(L/K)(w-1),

which has a pole at each retained point above that target. This would supply the regularity falsifier with S5, HS, noncoprime primitive boundary degrees and no opposite image equal to Gamma, rather than relying only on S3. The affine source is still explicitly W={w!=1}, not the required original two-chart N.

### 5.5 Confirmed S5 regularity falsifier

Prediction P14 is confirmed. In the finite S5 example, deleting w=1 leaves a smooth affine W containing the entire critical line and all three cusps. Restricting further over the complement of the image of the deleted line does not change its S5 monodromy: loops can be perturbed off this additional complex curve. The pure fold inertia and the HS support inequality survive.

The displayed quartic is squarefree and coprime to both w(z) and w(z)-1. Pick any of its roots xi and set

    r=1-xi^2,   w=xi-(1-xi^2)^2.

This is an exact algebraic retained etale point over (1,-1/30). The only deleted point in that fibre is (0,1). The denominator Norm(w-1) vanishes at that target; the numerator w-1 is a unit at every retained point. Therefore

    product_(four fold partners) a_i=(w-1)/Norm(w-1)

is not regular there. The norm itself was independently checked as both a resultant and the determinant of multiplication by w-1 in the degree-five algebra. Since the target point has no critical preimage, the image of the deleted line differs from Gamma. This falsifier includes S5, the HS inequality, finite support, full chart determinant, primitive noncoprime cusp degrees, and generic-E regularity. It fails exactly the original-plane/two-chart source condition, which is not among the hypotheses of the rejected general regularity implication. It cannot refute a theorem that really uses A and the original Keller map.

## 6. Self-audit and the final first gap

MODE: REVIEW after the algebraic and group-theoretic repair. No independent reviewer, other agent, or other model was used. The `proof-audit` checklist was used only for this self-audit. The first frozen proof packet, before the additional S5 pole control, had SHA256 `24c28bdc738cad9b6795d26202a5da1e4f1d88b1e94f67334a09c9bd8ed6372c`; its checker at that stage had SHA256 `255b0a79f97c497dce41bd919e18a03a61d07d4c3d3ba130bff954285f126696`. Later additions are recorded as P14 and section 5.5, not represented as part of that earlier frozen packet.

VERDICT: **FAIL WITH SCOPE for the proposed terminal reduction; algebraic REPAIR of its group/field description.**

REVIEWED SCOPE: literal slice descent and its negative part; separation of E from all opposite primes over Gamma; the actual pure meridian; source-versus-target correspondence degree; all block sizes, including the primitive case a=1; local S_(h+2) and zero strata; Galois closure versus original field; global partner regularity versus local analytic involution; exact controls and their missing hypotheses.

FIRST BAD BRIDGE: “the fold transposition acts on L, so its fixed field is a smaller original-source field.” At a cusp this is false: tau does not normalize H. Replacing L by M leaves a field outside L. Intersecting back with L gives K_block, which can equal K. Thus the suggested fixed-field operation is not a degree-reduction construction.

FIRST UNPROVED BRIDGE AFTER REPAIR: “the complete original Keller equations and the full slice descent ideal force the fold blocks to separate retained N sheets from opposite missing sheets.” No proof of this assertion is present. The exact DVR criterion identifies the missing input; it is not promoted to a solved producer. Even if supplied, an actual polynomial-plane quotient, its constant determinant, strict ordinary degree loss and noninvertibility still require proof.

EVIDENCE: written arguments in sections 1–4; exact S5/S3 cusp correspondences and the S5 pole falsifier; the original-polynomial finite-row repairs with their nonzero defects; the full (32,48) near-Keller replay. Prediction P3's suggestion that the rectangle was necessary for the positive-part total-degree estimate was stronger than needed: x-degree and exact slice divisibility suffice. This correction was recorded in P8 and proved in section 1; the rectangle is retained in the actual source hypotheses and in the controls.

UNNECESSARY DEPENDENCIES: no GGV normalization statement, local classification of every cusp germ, contractible-curve classification, or finiteness N=X is used for the pure-transposition/block theorem. The one-place-at-infinity property supplies no extra block constraint. The conditional primitive/nonfinite pole corollary explicitly retains the entire-boundary budget's AUTHOR PROOF status. No claim of historical novelty is made.

CONDITIONAL SUFFIX: the block field is an honest subfield of L; full-block coefficients belong to it. Any future explicit polynomial-plane realization must independently establish all four reduction obligations. An immersed cyclic quotient remains a valid banked theorem and is not invalidated by the distinction between its global deck involution and a local transposition.

NON-CLAIMS: no immersion theorem, no exclusion of arbitrary cusps or of the d_num=4 stratum, no strictly smaller polynomial Keller pair, no all-hypothesis original Keller counterexample, no proof of unrestricted JC2 or authoritative repository promotion. A control satisfying the FULL original cuspidal Keller hypotheses would itself settle the presently open existence issue; no weaker control is mislabelled that way here.

REOPENING CONDITION: a new proof using the complete global A-descent and finite degree support that excludes mixed fold blocks at every opposite divisor, together with a plane quotient construction; or a genuinely different mechanism bypassing this field/regularity route. Another finite cusp jet, an S_m subgroup alone, or M^(<tau>) does not supply it.

## 7. Verification and read-only provenance

Final mathematical checker execution: **PASS: 292 exact checks; 0 failures; SymPy 1.14.0.** It verifies identities and explicit controls, not a universal theorem by sampling. The written proofs carry the scoped algebraic/group conclusions. No test broadening beyond the new S5 pole concern was performed after the earlier checks passed.

The repository was never modified by this lane, and no state-changing git command was run. All artifacts are under the user-specified gpt-LB directory. Against the initial base `0d8332cf80518223059c15e86b6bb1981ba982cf`, all checked mathematical inputs were unchanged except concurrent append-only ports of the already supplied max finite-row and Laurent controls in the local-cusp and rational-cubic notes. Their read-only diff was inspected; the original proofs and the noncoprime control used here were unchanged. The exact appended controls were already in the supplied max-cusp-additions.md and were respected from the initial packet.

Frozen read-only input difference: base `0d8332cf80518223059c15e86b6bb1981ba982cf`; SHA256 of `git diff --binary BASE -- research/general-pq-carry-20260911/local-boundary-cusp-lemma.md research/general-pq-carry-20260911/rational-cubic-right-factor-reduction.md` is `206a27e02fa415b02425f451d48414def1b10015253f6aa71bf8c8a93222729c`. It consists only of the concurrent append-only control ports described above.
