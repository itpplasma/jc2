# Grand strategy: source mechanisms and terminal gates, 26 September 2026

MODE: DISCOVER/FALSIFY. Author mathematics, not controller promotion.
This is the one-off Astra Ultra strategy assignment, not a persistent model
policy or an eighth execution lead. No shared state, queue, Git index or
history is changed. A fresh independent Luna review is required before using
new deductions as accepted mathematics. The evolving memo records exact first
gaps and useful falsifiers; counts of hypotheses are not counts of routes.

## 1. Immediate uniform Poisson falsifier: the decoded source line

**Author theorem (ready for independent review).** Let

    B2 = C[q,w,r]/(q^2 r-w(w-1)),
    {q,w}=q^2, {q,r}=2w-1, {w,r}=2qr.

Let F,G in B2 obey {F,G}=c in C*. Write
f(r)=F(0,1,r), g(r)=G(0,1,r). Then the polynomial map
r -> (f(r),g(r)) CANNOT be injective. In particular, neither f nor g
can be affine linear with nonzero slope. More generally, no polynomial
H(U,V) can make H(f(r),g(r)) affine linear with nonzero slope.

Proof. Put D=1+x^2 y and use the whole-plane polynomial decoder

    Phi(x,y)=(xD,D^2,2y+x^2y^2).

Direct polynomial differentiation gives

    q^2 r=w(w-1),
    J(q,w)=2q^2, J(q,r)=2(2w-1), J(w,r)=4qr.

Therefore P=F o Phi and Q=G o Phi are polynomials with J(P,Q)=2c.
This verification uses the positive sign in {w,r}; the negative sign in
an early bank preamble is erroneous. On the ACTUAL affine source line
x=0, Phi(0,y)=(0,1,2y). Hence injectivity of (f,g) makes (P,Q)
injective on x=0. Gwozdziewicz, Injectivity on one line,
alg-geom/9305008v1, Theorem 1.1, printed page 1 (proof page 2), applies:
a polynomial map of the affine plane over an algebraically closed field of
characteristic zero, with nonzero constant Jacobian and injective restriction
to one affine line, is a polynomial automorphism. These are exactly the
hypotheses here, with field C and line x=0. In particular (P,Q) is injective.
But

    Phi(1,0)=(1,1,0)=Phi(-1,-2),

so (P,Q) has two explicitly distinct points in one fibre. Contradiction.
An affine-linear H(f,g) separates every pair of parameters, proving the
last assertion. No native-to-plane mate descent is assumed: both outputs
are native by hypothesis and their decoded images are explicitly polynomial.

Primary source was absent from the local literature tree despite an older
packet's path, so the exact v1 PDF was restored from
https://arxiv.org/pdf/alg-geom/9305008v1 and read through both proof pages.
This is the same theorem already used in the independently reviewed W16
one-bottom-zero consumer, but this B2 decoder adapter is a new author claim.

**Applications to both prepared families.** In proposal 4A,

    F=lambda r w^2 + [q(w-v)+(aw+b)]^2+C(w),
    f(r)=lambda r+(a+b)^2+C(1).

In proposal 4B,

    F=lambda r w^2+q^3 A^3+q^2 A^2 B+q A C+E(w),
    f(r)=lambda r+E(1).

Both have lambda!=0, so neither can belong to ANY native constant-bracket
pair, independently of all top resonance, critical-locus, fractional-root,
coefficient-support and termination questions. The same argument excludes
EVERY F whose L1 restriction is nonconstant affine linear, including arbitrary
additional native terms that vanish on L1={q=0,w=1}. It is not a theorem
excluding all B2 pairs or all plane mates of a fixed decoded F.

**Minimal hostile control and honest restart.** A nonlinear immersed nodal
line is not excluded. In native coordinates consider

    F0=r^2-q, G0=r^3-r-(3/2)qr.

Their restriction to L1 is (r^2,r^3-r), an immersion with a collision at
r=1,-1. The restriction field is C(r), since r=g/(f-1), so this is not a
multiple normalization cover. Direct computation gives

    {F0,G0}=(2w-1)(1+(3/2)q),

which equals 1 along L1 but is NOT globally constant. Thus source-line
immersion, birationality on normalization, and the entire first bracket row
are compatible with the necessary noninjectivity. A new native search must
change the boundary restrictions themselves, retain this type of collision,
and then enforce the full bracket identity. More top layers above a fixed
linear f(r) cannot repair the retired mechanism.

**Review obligations.** Independently reconstruct all three decoder brackets,
check the source points and source line, read Theorem 1.1 at its exact scope,
and verify both family restrictions. Deliberate mutations: lambda=0 removes
the affine-slope proof; the nodal control passes the line condition but fails
the full bracket; (x^2,y) has an injective line but fails the global constant
Jacobian hypothesis. No computation cutoff is involved.

## Frozen inputs for this memo

Base commit: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.

| Input | SHA256 |
|---|---|
| `docs/target.md` | `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab` |
| `docs/proof-graph.yaml` | `1311e5044897dfe98be882fa1c44fb323524473a804e874d9a856d52b065fb45` |
| `docs/agent/rules.md` | `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee` |
| `docs/agent/mathematical-contract.md` | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `research/coord-20260925/strategy-round/synthesis.md` | `847dc6c2bb3e4c04abaa0472614b5da13c84105ae276f4367b2f9b75b848065a` |
| `research/coord-20260926/replenishment/poisson-proposal.md` | `d209784b7d5745dd93eeb301cbf77397416de316ace4f27ed58a77b820cf9eab` |
| `research/coord-20260926/replenishment/normalized-curves-proposal.md` | `4b039cc4ae0f7f52e331ba9b447234ddb59ffa3fc3f20861ce8382ded0c6ed89` |
| `research/coord-20260926/replenishment/freeze.json` | `ec5a049d583b814e777fa132dba7ff622c6d83656d9f110316ec9538b49df748` |
| `research/jobs/POISSON/native-bracket-structure/normal-form-bracket/low-first-20260926/bracket-one-no-go.md` | `1845a4d95459ac97a5131bc8d9c4a0bbfde48976119c31ea492a29f512dd21a0` |
| `research/jobs/W16/injective-line-one-bottom-zero-20260925/result.md` | `e61cc4acc768ae8e2b57edb368d80bd035d2b303e121b2145b75a95ae87d307c` |
| `research/jobs/W16/injective-line-one-bottom-zero-20260925/review-independent-luna-low/review.md` | `d20bb165f57cad411fd74afd52ddc71410e52fcf51abf8a0540a386b900053d2` |
| `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf` | `4cce6a7334640ea47036b1fb8c676e28da7946dbd15d0a48868b30d94c68585a` |

## 2. Stronger boundary gate and uniform formal-jet no-go

**Symmetric boundary conclusion.** The ring automorphism
rho(q,w,r)=(q,1-w,r) reverses the Poisson bracket. Thus rho o Phi is a
whole-plane decoder with Jacobian factor -2, the same explicit collision,
and source line x=0 mapping isomorphically to L0={q=0,w=0}. The theorem
in section 1 therefore applies to BOTH native boundary lines. Any native
constant-bracket pair must restrict to a noninjective polynomial immersion
on each line. Immersion follows from the nondegenerate bracket and
invertibility of the differential of the pair; it does not imply injectivity.

The same gate applies to B_n=C[q,w,r]/(q^n r-w(w-1)), n>=2, with bracket
{q,w}=q^n, {q,r}=2w-1, {w,r}=n q^(n-1)r. Its decoder is

    D=1+x^n y, q=xD, w=D^n, r=(D^n-1)/x^n.

The displayed quotient is a polynomial by the binomial formula. Its source
Jacobians are n times the three native brackets. On x=0 it gives r=ny,
w=1; reflection gives w=0. For any nontrivial nth root zeta,
(1,0) and (zeta^(-1),zeta-1) are distinct source points mapping to (1,1,0).
Consequently changing n alone does not repair a linear-boundary family.
This extension uses n>=2; the collision argument makes no claim for n=1.

**Author formal-lifting lemma.** Let f,g in C[r] satisfy gcd(f',g')=1.
Then there are F,G in the completion of B2 along L1, with F|L1=f,
G|L1=g and {F,G}=1 to ALL orders. The completion is C[r][[q]], where

    w=(1+sqrt(1+4q^2 r))/2,
    {F,G}=sqrt(1+4q^2 r)(F_q G_r-F_r G_q).

Write F=sum a_i(r)q^i and G=sum b_i(r)q^i, a_0=f,b_0=g.
At coefficient q^(n-1), the new coefficients enter the bracket determinant
as n(a_n g'-f' b_n); all other terms use indices below n. The corresponding
coefficient of (1+4q^2r)^(-1/2) is a polynomial in r. Bezout for f',g'
therefore solves the required polynomial equation at every n>=1. Induction
constructs the formal pair. This proves existence only in the completion;
it supplies neither finite q support nor a global native pair.

For the nodal example f=r^2,g=r^3-r, the first choices can be

    F=r^2-q+(3/4)q^2+...,
    G=r^3-r-(3/2)rq+(9/8)rq^2+....

A direct exact check gives F_qG_r-F_rG_q=1-(27/8)q^2+(27/16)q^3
for these truncations. This cancels the first new row; it is not the full
bracket identity. Arbitrary further rows can be solved by the lemma.
The q-adic completion of the full surface splits into the two formal
neighbourhoods of L0,L1, since their ideals are comaximal. Hence independent
formal data on both lines do not by themselves couple the endpoints.
The next source input must control global polynomial support or the overlap
away from q=0; another finite boundary prefix cannot be an obstruction.

Exact sanity computation used SymPy with rational arithmetic to check the
three decoder brackets and relation for n=2,3,4, plus the nodal Bezout and
first corrected determinant. These are implementation checks of the formulas;
the symbolic n proof and the Bezout induction carry the universal claims.

## 3. Terminal implication map and restatement audit

Every arrow below keeps the same original P,Q and its literal R subset S.
No intermediate theorem is marked proved here unless already reviewed in
the authoritative graph. These are the strongest FIVE route structures,
not five independent probabilities of resolving the target.

1. **W16, prospective positive universal route.** A hypothetical noninverse
source -> actual omitted prime -> reviewed chart partition with arbitrary
q,e,beta and source/cover fields -> [OPEN: source-side all-order producer of
literal u-integrality, or exclusion of EVERY admitted residual chart] ->
reviewed contradiction from u^q=1/x and the retained divisor x=0 -> no
noninverse source -> polynomial inverse with all four target identities.
The current coefficient eliminations cover selected strata; universal chart
coverage remains a second AND gate. Merely assuming u integral restates a
contradiction, not a softer producer. The all-chart intersection is the
normalization A, not S; polynomial source extension is the missing content.
Specific coefficient identities with explicit residual profiles are narrower
than JC2 and can earn progress. Universal all-order impossibility across all
admitted charts is the terminal theorem expressed in charts.

2. **B0/RNS, prospective positive universal route.** Actual Keller source ->
[OPEN: complete RNS reduction with every exceptional case] -> exact complete
joint-factor source carrier -> [OPEN: global cross-factor sign/invariant
beyond Delta=e/gcd(e,I)-1] -> [OPEN: scoped terminal descent and composition]
-> polynomial inverse. Both B0_GLOBAL_SIGN and RNS_SCOPE_ASSEMBLY are needed.
Neither one-factor sign identities nor existence of compatible formal lifts
supply the new invariant. Asking that a candidate boundary complement admit
two functions making it A2 is a source-realization restatement; the actual
source already has those functions. The useful question is a concrete
restriction they force on the proposed carrier, with a calculable falsifier.

3. **Complete covering, prospective positive universal route.** One actual
finite normalization and complete omitted/retained record -> [OPEN:
exhaustive source predicate cover, including finite singular strata] AND
[OPEN: all R4/R6/R7 residual exclusions plus applicability of known prefix]
-> no noninverse source -> inverse. R4/R6/R7 overlap, so they are not separate
success events. Current distinct-image m=7/m=9 Row8c does NOT equal the
historical central-fibre gate; transfer or direct bypass is an extra arrow.
A presentation with realizable cycle labels is weaker than a source, while
asking the whole reconstructed open to be A2 reproduces admission debt.
A named local divisibility consequence e_j|k_j on one admitted central fibre
is a legitimate narrower target; a numerical Euler rewrite is not.

4. **Poisson, exact NEGATIVE route only.** Native F,G in B2 with bracket c!=0
-> explicit polynomial decoder -> J(P,Q)=2c -> explicit decoder collision
-> exact counterexample to the immutable target. This suffix is concrete and
short; no unknown generic-degree descent is needed. The missing producer is
an actual native bracket pair. Excluding any native family proves no positive
JC2 result. Sections 1-2 retire both proposed families and identify the
necessary nonlinear noninjective boundary profiles. A general assertion that
all B2 pairs are impossible is a major ring-specific theorem, but it is not
known equivalent to unrestricted JC2. Constructing a bracket pair is already
sufficient for a counterexample; formal Darboux coordinates are not.

5. **Normalized-curve dynamics, currently an exploratory route.** Actual
Keller source and actual A1-normalized curve -> [author A: normalization map
is an isomorphism] -> [author B: affine conductor increment equals contacts
of newly merged normalization classes] -> [OPEN: actual collision producer
or other rigid orbit condition] AND [OPEN: independent upper bound/consumer]
-> possible contradiction. No terminal implication is currently established.
For source lines, existence of ONE injective restriction is JC2-equivalent
by the injective-line theorem; demanding no collisions on all lines hides
that terminal wall. Conductor monotonicity alone is not a bound, periodicity
is not forced, and compactification degree growth can absorb unbounded genus
defect at infinity. The exact algebraic increment is still real information.

UFC is not listed as a sixth strong route: UFC_SIGN and UFC_CONSUMPTION are
both open, and the reviewed formal mu=2 ledger shows the sign alone does not
force mu=1. G14 and Row8c geometry are scoped consumers inside covering, not
unrestricted alternatives. KALIMAN_NODROP remains an explicitly parked terminal
reformulation until genuinely new source input survives the existing controls.

## 4. A second exact admission filter: branch projection

This is independent of the injective-line theorem. For F in the subring
C[q,r] of B2, consider pi:(q,w,r)->(q,r). Its branch curve on the base is
1+4q^2r=0. On the source ramification curve w=1/2, q is nonzero and
r=-1/(4q^2). Put

    phi(q)=F(q,-1/(4q^2)) in C[q,q^-1].

At such a point, the tangent image of d pi is the tangent line of the branch
curve, and its kernel is the w direction. Since F comes from the base,
dF vanishes on the kernel. Hence phi'(q)=0 is EXACTLY the condition for
a native critical point of F on this ramification curve. If phi is constant,
every such point is critical. If phi has two or more nonconstant Laurent
monomials, phi' has at least two terms, and after removing its smallest
power of q the remaining polynomial has nonzero constant term and positive
degree. It has a nonzero complex root. Therefore critical-freeness requires

    phi(q)=c+a q^m, a!=0, m in Z minus {0}.

This necessary condition is not sufficient: off-branch critical points
still have to be excluded. The first nodal seed F=r^2-q fails immediately,
since phi=1/(16q^4)-q. Terms involving w can change the normal derivative
and are not covered by this subring theorem. This is a precise repair door,
not permission to enlarge a support box indiscriminately.

## 5. Semantic screening of the fourteen banks

Snapshot: 2020 records, not 2020 mechanisms. I read every lane preamble,
the first/middle/last records in all fourteen lanes, every family-opening
record in B0, KALIMAN, VALUATIVE_DYNAMICS, COVERING_GLOBAL, POISSON, W16 and
W16_REFILL, and selected stronger records at the gates below. This is a
semantic SCREEN, not an independent audit of every record. Original IDs
remain useful; no record is promoted or edited here.

| Lane / sampled IDs | Actual mechanism and disposition |
|---|---|
| W16 I001/I101/I200 | Logarithmic residues, exact periods and a proposed abc bound are different claims; I101 is killed exactly below. Only a proved full-array support or inequality bound supplies new input. |
| W16_REFILL I001/I051/I100 | Same-source Bq algebra and endpoint coupling; symplectic exactness already kills ordinary periods. Uniform finite-support obstruction remains open. |
| B0 I001/I003/I041/I101/I151/I200 | Finite inter-factor conductor gluing is vacuous on the actual unibranch cusp pullback; ambient lift equations or infinity gluing may survive. A2 reconstruction and inverse composition are interfaces, not new invariants. |
| UFC I001/I041/I080 | Joint source sections, labelled boundary transport and generalized-Jacobian tests; all need new nonscalar source input. A sign theorem still needs a separate terminal consumer. |
| G14 I001/I051/I100 | Full two-coordinate correspondence or normal-section extension could differ from trace ledgers, but actual-source admission is missing. A quartic-moduli identity alone is component algebra. |
| ROW8C_GEOMETRY I001/I101/I200 | Factor/cofactor Hamiltonian identities and complete normal lifts share the ambient-lifting mechanism with B0. The retained-prime source adapter and m=7 residual prevent automatic transfer. |
| ROW8C_TOPOLOGY I001/I031/I060 | Geometrically based tube/groupoid production is genuinely different from numerical support budgets. Endpoint labels leave kernel winding; an LP certificate consumes admissible events, it does not construct them. |
| SOURCE_AUTOMORPHISM I001/I101/I200 | Lawful presentation changes and inverse transport; I101 is routine inverse-word verification. A normal form only matters if one-sided descent or a named consumer improves. |
| COVERING_GLOBAL I001/I075/I101/I200 | Based two-cells, complete carrier modules and codimension-two admission are distinct from scalar Euler. I075 has an automatic vanishing, not a central-fibre obstruction. |
| NEWTON_LINK I001/I101/I200 | Complete same-resolution source marks are prerequisites to topological consumers. The common-pencil construction can provide data; its existence alone is not an obstruction. |
| OPEN_SURFACE I001/I051/I100 | Actual rings, contractions and sections may detect affine pole defects; conductor gluing overlaps the B0/covering interface, with different carriers. Properness or A2 demanded as input is admission restatement. |
| VALUATIVE_DYNAMICS I001/I041/I080 | Iteration/graph correspondences are bookkeeping until a new joint source restriction appears. The normalized-curve cocycle is a concrete sharpening but lacks collision forcing and a bound. |
| KALIMAN I001/I002/I003/I051/I100 | Koszul/de Rham identities and denominator-module diagnostics are real algebra but not a new finite-lattice producer. The bank itself records a bijective-connection control. Keep parked. |
| POISSON I111/I113/I114/I115 | The bank correctly suggested the source-line test. Sections 1-2 EXECUTE it, retiring prepared families. I115's r^2 change is a real boundary change, but the nodal seed already meets section 4's critical-point falsifier. |

**Exact W16 period rejection.** W16.md fixes S=C[s,t] with the SAME
source Jacobian J_(s,t)(P,Q)=kappa, not a weighted chart Jacobian. Therefore
alpha=P dQ-kappa s dt is a closed polynomial one-form on A2. Integrate its
ds coefficient in s and adjust the remaining t-only coefficient; this
constructs H in C[s,t] with alpha=dH. Every closed-cycle period is zero,
and pulling alpha to any curve/cover where the source map is defined remains
exact. W16-I101's nonzero-period claim is false in its stated source scope.
A relative endpoint value H(b)-H(a) is different data and needs marked
endpoints; it does not resurrect a closed-period obstruction. I102 may only
continue by proving a source-valid pole bound not supplied by exactness.

**Exact one-parameter Tor rejection.** For any nonconstant central parameter
t in a domain A, multiplication by t-c is injective. The two-term resolution
of C[t]/(t-c) therefore gives Tor_1^{C[t]}(A,C[t]/(t-c))=0. In fact A is
torsion-free, hence flat, over the PID C[t]. COVERING_GLOBAL-I075 cannot
extract the historical divisibility gate from this Tor. A specified quotient
or conductor module can have a defect, but that is a new object requiring
its exact geometric adapter and a new proof.

**B0 finite-gluing stop.** The current B0 leads report (and locate in the
archive) that the reduced cusp pullback has disjoint distinct affine factors,
because the target cusp is geometrically unibranch and the source map is
etale. Thus (T_i)+(T_j)=S for i!=j, and CRT gives
S/(product T_i)=product S/(T_i), likewise for any fixed powers. Arbitrary
finite cross-factor residue data glue with no degree bound. Within-factor
cusp conductor information remains; it is not a cross-factor coupling.
An ambient Jacobian lift with one FINITE polynomial support, or gluing at
actual infinity points, is a different unresolved problem. Do not use the
finite CRT result to claim either exists or is obstructed.

The broad families collapse to a few shared PRODUCERS: (a) finite polynomial
termination and ambient lifting, (b) complete normalization/conductor plus
infinity section gluing, (c) based source topology with all labels, (d) actual
algebraic surface/source reconstruction, and (e) new orbit-specific global
constraints. These are NOT five proofs or interchangeable carriers. Scalar
norms, exact periods, first jets, ordinary Euler balances and routine inverse
certificates should not be counted again as independent discovery mechanisms.

## 6. Concrete next pivots, with stopping conditions

These are source-information tests, not promises that their conclusions hold.
Several share a consumer; they should not be expanded into seven cosmetically
different jobs. Current active leads retain their assigned consumers.

**P1. Complete the boundary gate before any Poisson replenishment.**
Minimum source input: the literal restrictions of each output to BOTH native
lines, the whole-plane decoder, and the frozen injective-line consumer.
Decisive observable: an injective restriction, witnessed for example by a
nonconstant affine-linear polynomial in the two restrictions. This has now
been supplied for both prepared families. Hostile control: the nodal
(r^2,r^3-r) immersion has no linear recovery and does have a collision.
Stop: after independent review, retire the two families at all supports and
parameters; retain their correct conditional identities as reusable algebra.
Replenish only with an explicit different boundary profile, not another zero
row or top resonance. This is a bank-seed execution, not a novelty claim.

**P2. Find a genuinely admissible critical-free first output.**
Minimum missing input: one exact F in B2 with nonlinear restrictions on both
lines, passing EVERY recorded excluded family, and a whole-surface critical
scheme certificate. No prospective mate is needed for this weaker test.
At a boundary write F=f(r)+q a(r)+O(q^2) in its formal chart; critical-freeness
requires gcd(f',a)=1. The independent projection filter in section 4 applies
when F lies in C[q,r]. Decisive observable: the ideal generated by the native
relation and {F,q},{F,w},{F,r} is the unit ideal, with exact certificate;
all q=0 components and coefficient exceptional strata must be included.
Hostile controls: F=r is critical-free but fails the line gate; F=r^2-q
passes the boundary differential condition but has a branch-projection
critical point. Stop at an exact critical point or uniform parameter no-go.
Only a survivor justifies expensive mate-cohomology/support work.

A recovered prior result further narrows P2: the independently reviewed
`research/coord-20260924/queue/poisson/affine-positive-profile.md` excludes
ALL F=r^2+r+q(alpha*w+beta), (alpha,beta)!=(0,0), by actual critical points
that lift through Phi. Merely adding the next negative r^2 layer is therefore
not new admission. Its suggested family r^2+r+q^2 K(w) also has an immediate
boundary critical point (q,w,r)=(0,1,-1/2), lifting to (x,y)=(0,-1/4):
in local coordinates (q,r), both first derivatives vanish. This last
observation is an author extension, not part of the older reviewed result.

**P3. Use the original-plane global ramification defect in curve dynamics.**
Minimum missing input: an actual-source relation connecting the CLOSED
off-diagonal collision correspondence to the marked curve orbit; degree,
nonproperness and etaleness restricted to the orbit are insufficient.
Lead 6's exact source-point test is particularly sharp. For common primitive
parametrizations gamma_n=(a_n,b_n), put

    D_n=(a_n(s)-a_n(t),b_n(s)-b_n(t)),
    K_n=D_(n+1):D_n^infinity.

A proper K_n detects a NEW identification. Saturating only by s-t counts
pre-existing singularities and is wrong. Decisive observable: a proved proper
K_n for a stated n/class, followed by an independent contradiction consumer.
Hostile control: G=(x,xy^2+y) has mu=2, actual nonproper line x=0, fixes that
line pointwise, is etale along every iterate of the orbit, and has no new
identifications. Its off-diagonal closure meets the diagonal exactly at
1+2xy=0, away from the entire orbit. For a Keller map the off-diagonal is
closed and disjoint from the diagonal. Stop any argument that uses only
orbit etaleness, scalar growth, or dimensions; it cannot distinguish G.
Replenish only after deriving a consequence of the global disjointness that
survives the complete source and is not just a renamed collision assertion.

A concrete additional observable, derived here, is available but NOT queued:
on a collision pair z=(x,y), z'=(u,v) with u!=x, write
M=DF(z')^(-1)DF(z)=[[a,b],[c,d]], det M=1. For joining-line coordinates
m=(v-y)/(u-x), beta=y-mx, implicit differentiation gives

    dm wedge d beta = [c+(d-a)m-b*m^2]/(u-x) dx wedge dy.

Thus branching of the line-join map is exactly tangency of the two image
branches on that source line. This connects contact/conductor information to
both source Jacobians, rather than a scalar degree. But proving that some
line has no collisions is JC2-equivalent by the injective-line theorem;
the displayed identity alone is not a softer terminal route.

**P4. B0 infinity/ambient coupling, after finite CRT retirement.**
Minimum missing source input: one actual compactified factor union, its
complete infinity identifications, and source-derived pole divisors for x,y.
The test is the image of the joint restriction/principal-part map for those
specified divisors, with the original ambient polynomial lifts and full J.
Decisive observable: a demanded joint section is outside that image, or a
nonlinear compatibility equation is violated by the full same-pair data.
The map itself existing supplies no contradiction; x,y already are sections.
Hostile controls: arbitrary finite jets pass CRT; the rational H6/H7 controls
must fail at an explicit affine-pole or section-extension step, not by label.
Stop if the result reduces to independent factor orders, an unbounded-degree
interpolation, or the already compatible norm/divisor ledger. Replenish only
with a justified pole/support bound or an actual nonlinear infinity constraint.
No such new bound is established in this memo, so no seven-worker package is
admitted on the phrase 'global conductor gluing' alone.

**P5. Historical central action, using all actual retained markings.**
Minimum missing source input for already globally central R7 cases: prove
z(R_i)=R_i for EVERY actual retained subset R_i in the same connector frame.
For R6 there is the earlier independent gap of extending the piece action
to the full monodromy centralizer. Lead 7's new author consumer proves that
the subgroup of the full centralizer preserving every R_i is trivial.
Decisive observable: a source construction of this invariance, or the exact
retained/missing cycle exchanged by the proposed construction.
Hostile control from that packet: on

    X0=A2 minus ({y=0} union {y=x(x-1)}),  F0=(x,y^2),

one has an affine etale degree-two source with chi(X0)=1, global central
involution and fixed inactive meridians, but y -> -y exchanges an actual
missing component with a retained one. Hence chi=1 and centrality are not
the producer. Stop any repair that only repeats these hypotheses or fixed
sheet labels. Replenish with a theorem using the original polynomial-plane
open and complete marking, not a stronger consumer stated conditionally.
The target-marked normal thickening eta=u^k w^e is a useful sharper local
object (its first nontrivial thickening sees k modulo e, according to another
lead-7 author result), but target marking alone does not preserve retainedness.

## 7. Allocation decision

Do not launch a fresh 7-worker package merely to keep capacity filled. The
prepared Poisson packages should first return their uniform no-go evidence,
then pass fresh review. The normalized-curve package has found an exact
source discriminator and a sharp countercontrol, but no collision producer.
The central-gate package has a stronger conditional consumer; its two precise
source inputs remain missing. B0 finite-factor gluing is already exhausted.

The next coherent POISSON package is justified only when P2 supplies a
concrete critical-free nonlinear-boundary F or a genuinely new uniform
submersion obstruction. At that point its seven jobs can address distinct
load-bearing objects: (1) independent admission/hostile mutation, (2) generic
fiber normalization and complete time differential, (3) rational exactness
and residues, (4) native polynomial descent at every boundary prime,
(5) all-order support/termination, (6) lawful orbit reduction against known
exclusions, (7) independent synthesis audit. Items 2-5 must retain the SAME
F; they are not seven unrelated support searches. This is a conditional
package template, not an admitted package or a new queue entry today.

For positive routes, prioritize actual all-order source constraints or the
marked source producer from P4/P5 when one is concretely supplied. The W16
specialist owns its profile choices; this memo does not duplicate those jobs.
An exact no-go, repaired entrance, or new source equation is more useful than
another collection of equivalent consumers. No unrestricted proof or exact
counterexample has been obtained here.

## 8. Final controller handoff: live queue, review gates, and completed scope

This appendix fixes the operational recommendation at conclusion. It does not
edit queue states or priors. Consume the current wave first, including the
new independently reviewed Poisson bottom/boundary gates and recovered
reviewed affine-positive profile, at their exact scopes. Author results in
this memo and the current lead packets remain AUTHOR until their own reviews
pass; a reviewed input does not automatically review a new adapter.

**Recommended state changes.** Close `completed-square-defect` and
`cubic-residue-defects` as scoped no-go packages using the frozen reviewed
exclusions; retain any independently valid residual lemmas as evidence.
Retire/subsume finite B0 inter-factor CRT/conductor proposals, ordinary exact
periods, one-parameter Tor of A, scalar ledger rewrites and already completed
source-line tests. Keep genuine B0 infinity/ambient lift gaps narrowed or
blocked on their explicit missing input. Record normalized-curve identities
separately from its still-blocked collision-and-bound producer. Narrow the
central-gate work to global extension plus complete retained-mark invariance;
new conditional consumers are not completed source producers.

**Leverage priors.** No new score, rank, lane ordering or quota is proposed.
Retain W16_INTEGRALITY=5, W16_SCOPE_ASSEMBLY=4, COVERING_R4_RESIDUAL=4,
ROW8C_GEOM_CONSUMPTION=2, COVERING_CASE_ASSEMBLY=2,
COVERING_ROW8C_GATE=1, B0_NEW_GLOBAL_INPUT=1, VALUATIVE_DYNAMICS=1,
POISSON_CANDIDATE_ADMISSION=0, POISSON_DECODE_VERIFY=0 and KALIMAN_NODROP=0.
No theorem producer has appeared that justifies increasing the last five.
Retain all other current priors. Root may reassess after the incoming W16
specialist and fresh source-adapter reviews; this is not a persistent model
policy change, and the user requested Astra Ultra for one wave only.

**Next existing 7x7 dispatch.** A read-only `proof_context.py dispatch` at
conclusion still gives the following seven anchors, each with seven jobs and
same-consumer fillers selected automatically. This is the dispatcher's
current output, not a new manual allocation or a claim that every old job
survives incoming-result integration:

| Anchor package | Consumer | Immediate tactic |
|---|---|---|
| W16/delta-one-survivor-lifts | W16_INTEGRALITY | Full same-pair finite support; remove newly consumed profiles before dispatch. |
| COVERING_GLOBAL/r4-residue | COVERING_R4_RESIDUAL | Complete same-carrier data and exact consumer transfer; fillers include surviving carrier-inertia work. |
| W16_REFILL/interior-cancellation-obstruction | W16_SCOPE_ASSEMBLY | Source-valid joint all-prime obstruction; preserve q>1 fields and endpoints. |
| W16_REFILL/delayed-cohomology-return | W16_INTEGRALITY | Uniform delayed exactness/termination beyond completed first layers. |
| W16_REFILL/boundary-prime-count | W16_SCOPE_ASSEMBLY | Establish or falsify the actual missing-prime count premise. |
| ROW8C_GEOMETRY/m9-all-source-obstruction | ROW8C_GEOM_CONSUMPTION | Retained-prime factor/cofactor data; audit against this wave's B0 and geometry results. |
| W16_REFILL/d1-obstruction-operator | W16_INTEGRALITY | Compress the whole forced system; no finite-prefix promotion. |

Before launch, root must mark the wave results and recovered completions in
the authoritative queue, apply the W16 specialist's stale-job corrections,
and run the EXISTING dispatcher again with the actual runtime snapshot if
available. The resulting 49 proposals are the actionable next wave. Do not
hand-pin stale jobs merely to preserve this printed table. The current
read-only snapshot had no runtime observation and launched zero agents.

**Review needs and work completed.** Section 1 is a complete review-ready
proof of the boundary adapter, frozen early for fresh Luna. The both-boundary
and general-Bn extensions, formal-lifting lemma, branch-projection filter,
q^2-positive-profile boundary critical point and line-join differential are
AUTHOR deductions needing independent review before promotion. Five terminal
routes and their missing AND gates have been mapped; all fourteen banks were
sampled as described, not exhaustively validated. This is a completed bounded
strategy/screening assignment. It is not a proof of JC2, a complete semantic
audit of 2020 records, or an admission of a new native candidate.

## Supplemental exact input hashes

These hashes freeze the bank snapshot and incoming packets used after the
initial input table. The immutable historical route ledger was read through
`git show c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:docs/route-ledger.md`.

| Input | SHA256 |
|---|---|
| `research/coord-20260926/idea-bank/B0.jsonl` | `3bde45ac642edc223101c73b44d8cf35d787c51835a6eee170cd62a72be059c9` |
| `research/coord-20260926/idea-bank/B0.md` | `5e4fc77589ae11f44ec61d1d6544584da11b4e5e7251d9128b5930c13402d3c1` |
| `research/coord-20260926/idea-bank/COVERING_GLOBAL.jsonl` | `3b5073824fab952dbaa2b7d436c4c494e4ce4891a9306892390f52a9150d1bd4` |
| `research/coord-20260926/idea-bank/COVERING_GLOBAL.md` | `98f8fd802b07fa0afd3a396c1e79cb1909f62bc42ce225f0f7902d1d009fc1aa` |
| `research/coord-20260926/idea-bank/G14.jsonl` | `30febacc813f6c57cfd751a79503a3a2234dada97f1d58f58105efa6da083cbe` |
| `research/coord-20260926/idea-bank/G14.md` | `6ff303e41477cb7d18ff58dc5ab06cd73f3969207371a0e3078741d666925053` |
| `research/coord-20260926/idea-bank/KALIMAN.jsonl` | `1adf0052a0da314ee0ef6d2a0d441d90dfaea655eb39a419ec6d7cee55b915d8` |
| `research/coord-20260926/idea-bank/KALIMAN.md` | `9fb08f2e0163a84a54eefb970da25c90386dc51e1c8adcc773a2a49c4cc152d7` |
| `research/coord-20260926/idea-bank/NEWTON_LINK.jsonl` | `bca688527565d4e71f094b6472dbb16c5c77ea113f0b526d1f07d2e3e5cb5ba2` |
| `research/coord-20260926/idea-bank/NEWTON_LINK.md` | `66117612f55eb0fab3ace0cceac96fe53411f1e9454b632d83e5327621a2a7c4` |
| `research/coord-20260926/idea-bank/OPEN_SURFACE.jsonl` | `0e8cb9e13df8a5de14672cd97b3bcc10589c840a5dfc74f3b225f79595357925` |
| `research/coord-20260926/idea-bank/OPEN_SURFACE.md` | `c55e9b1588faaed3f33b0aaa59b82549d7417df1a9371ba2928205d62727ce7f` |
| `research/coord-20260926/idea-bank/POISSON.jsonl` | `222d7fafb0fe4cc1ffd04688d01975a1d3a9d2b074cbe0b30c56f9e006a0c11d` |
| `research/coord-20260926/idea-bank/POISSON.md` | `356c7129ecfef792c3e37ac2181233dbc7f116d91e8adfd6ff2c1705c7e3296f` |
| `research/coord-20260926/idea-bank/ROW8C_GEOMETRY.jsonl` | `5096ffde02806f98bf500df907fec758e7712d38bc4aaddf1df8b8b79cbc6919` |
| `research/coord-20260926/idea-bank/ROW8C_GEOMETRY.md` | `e155237daa1f44b5cad5bf5ca41870ebedca6ff0db30ca82a7f9e769d94750d6` |
| `research/coord-20260926/idea-bank/ROW8C_TOPOLOGY.jsonl` | `da176a415bf9d9bcb2984d229519f0f02429744eac121ae7d6d5c18fad32a9ca` |
| `research/coord-20260926/idea-bank/ROW8C_TOPOLOGY.md` | `836a796e9b7acb804ac2fca62e7066b9c28dc9ca62f17d1a7bfa7dfc7743921c` |
| `research/coord-20260926/idea-bank/SOURCE_AUTOMORPHISM.jsonl` | `1969608dd7039691a8c9d7472c4a578f79cbefc731686d73566d7a74f8d49029` |
| `research/coord-20260926/idea-bank/SOURCE_AUTOMORPHISM.md` | `4fbd7cd552cbad5e0957c55723ac58e0729d152e5630f24f622c2d8efa9380f8` |
| `research/coord-20260926/idea-bank/UFC.jsonl` | `ca09db0842402f6593f048f1bdccb45236c3ad4fbf511560a1329ee5368e13a6` |
| `research/coord-20260926/idea-bank/UFC.md` | `ce2b084185898db3ee2ea9e3252196e21aedd8e01203e72f1500970c2225996a` |
| `research/coord-20260926/idea-bank/VALUATIVE_DYNAMICS.jsonl` | `5bd59ada0497dcd484222e599e1625c7f7161e1511be2fb77dac3160aeb79590` |
| `research/coord-20260926/idea-bank/VALUATIVE_DYNAMICS.md` | `a0ad7bda12047dab122fdc38918b6dc5ba2654ac685cc6d321c2c1aa6a5e23d4` |
| `research/coord-20260926/idea-bank/W16.jsonl` | `9aa2b524846f9d6aeb9a6e0ed739bdfe4b9a1229ee7916967446b368c5c22ec1` |
| `research/coord-20260926/idea-bank/W16.md` | `7ecf1c4604e16e155a8b05c584a3b20df648e0f1286b53d43ba053073af98802` |
| `research/coord-20260926/idea-bank/W16_REFILL.jsonl` | `40688d285e5dca9692ddeeb137abff68062b91becb530e8968a9981e6e564880` |
| `research/coord-20260926/idea-bank/W16_REFILL.md` | `6186d0c4f27f5c3408e431833f9b727fcb3a3b3268a36fa27f1811f06a9bed1b` |
| `research/coord-20260924/queue/poisson/affine-positive-profile.md` | `f0ecd696dd57e563f9dd6623969a6fac9945f2490e966898bce6bff5ba7b77f4` |
| `research/coord-20260924/queue/poisson/review-luna-max/review.md` | `21e0351887c01f7a85d9821d1b53055e994b7bfc201c3d7f23f713ac538a31ac` |
| `research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/escaping-orbit-collision-producer/astra-ultra-wave-20260926/result.md` | `965f18b254122c38d24d97a38f491b2e35c7ef10c635b07230b28bc522720127` |
| `research/jobs/COVERING_GLOBAL/central-gate/one-orbit/astra-ultra-wave-20260926/result.md` | `09be1b68db9e6c850823d6801ece5c28155671ae14ce542c31aa2ecdab9e33fc` |
