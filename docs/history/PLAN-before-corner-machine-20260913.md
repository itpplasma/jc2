# JC2 — sole live dashboard

## Target and evidence

The target is original unrestricted plane JC2 over C: for every polynomial
Keller pair, prove all four polynomial inverse identities in `docs/target.md`,
or verify a genuine polynomial counterexample. **The terminal target is OPEN.**
Evidence classes remain scoped to each claim. The new root-trace and
source-residue, full-coefficient, finite-source, universal contact, active-gcd,
source-root, full-window left-face, all-polar effective-root, common-corner,
cubic right-factor, horizontal cubic, immersed-source and active-gcd-two
Keller reductions, squarefree leading-data, complete cusp-field, source-period,
actual-trace, opposite-cluster and unrestricted front-end theorems below have
independent correctness audits. The live finite-packet, cover, detector and
universal block proofs are now independently reviewed too. Other earlier
AUTHOR PROOF entries retain their pending-review status. Symbolic replay is
not independent review, Lean certification, or a proof of unrestricted JC2.

The pre-finite-Magnus dashboard and graph remain preserved byte-for-byte in
`docs/history/PLAN-before-finite-magnus-20260912.md` and
`docs/history/proof-graph-before-finite-magnus-20260912.yaml`, from main
`d9af020cb90e5d57dadf3fc64753ee639c550f0d`. Historical evidence scopes and
retractions remain unchanged. The execution audits required by `AGENTS.md`
remain applicable; this dashboard and `docs/proof-graph.yaml` select the live
frontier rather than creating another status system.

## Conclusion of the 13 September night wave (chris, merged to main)

State after the wave, by evidence class. PROVED HERE at scope (audited):
the literal-chart corner theorem (at d=4, GGV's universal Theorem 7.11
with Proposition 6.1(9) forces [x^p]P=y^(3p), so only the triple-root
stratum survives and the thirteen squarefree strata are excluded; GGV is
quoted-checked input); the (2,3), (2,5) and (2,7) chart-system certificates (no Keller pair
with the d=4 literal-chart hypotheses at degrees (32,48), (32,80) and
(32,112), proved without the cusp; the last is beyond the published
degree bounds); the Type I pole exclusion, the two-ended dictionary, the
gcd-16 corner record and the G1 specialization obstruction. AUTHOR PROOF,
audit pending or in progress: the uniform chart reduction
with the n=5 witness, the Delta=3 face classification, the G0
forcing-multiplier and explicit-ideal records, the three tested G1 global
comparisons, the fold-correspondence block structure, the boundary-curve
genus budget and the Laurent row system. Controller notes: the d=4
polygon makes the chart determinant a finite system of 3m+3n rows with
leading forms H^m, H^n, and the same system covers the g=2 Type I chart.

What this changes. The cusp problem at d=4 is displaced, not solved: the
finite system is inconsistent in every computed case without any cusp
argument, so gcd(deg P,deg Q)!=16 for a degree-sum-minimal counterexample
now rests on one statement, emptiness of the d=4 chart system for all
coprime (m,n). The chains differ with n (row 0 enters at n=7) and the
uniform (2,n) proof is the first open task; general m is the second.

Plan. Phase 1: uniform (2,n), then general m. The bridge is settled at the
author-proof level (`bridge-lemma-b-greater-than-20.md`): emptiness of the
exact d=4 chart systems for all coprime (m,n) gives B>20 directly, because
the front end's minimality uses are avoidable and GGV's own normalization
of a gcd-minimal B=16 pair supplies every chart input, with descent from
the minimality-free integrality theorem and the Type I pole exclusion. Phase 2:
the corner machine for every chart with alpha=1 (GGV starting-corner data
for general standard pairs, the adapted birational chart with polynomial
descent, the uniform residual theorem in terms of corner data). Phase 3:
the wall, charts with alpha>1: the root-coordinate chart is not
birational there, but two replacements are on the table, the degree-alpha
cyclic cover (y=t^3 turns the (3,5) chart into a (1,5) chart with
J=-3kappa w; lane running) and the unimodular toric chart of
`external-uniform-finite-tail-and-toric-chart-reduction.md` (birational in
every primitive direction, with a weighted pole-cleared system and Euler
corrections); the open question for both is whether the high-row normal
form and the residual contradiction transfer. The precise uniform target
at m=2 is that note's tail values tau_1=tau_2=0, tau_3=ell/r,
tau_4=3ell+(a ell-kappa/2)/r-ell/r^2, which the self-tail of an
admissible F must fail to realize. G0 and G1 remain the fallback
universal producers only if Phase 3 fails; tonight's retries produced
sharper obstruction records and no producer. JC2 remains OPEN.

## Work plan by owner, and the formalization trigger (13 September 2026, night)

Policy from this point: frontier-model research lanes (gpt-6-astra) are
not used for the hard blockers; those are worked by the controller and
Chris directly in this repository. Workers (Maximilian's lane, bounded
Sol/Luna runs) take the technical list below, which is mechanical,
verifiable and does not require new mathematics. Every item names its
exit criterion; nothing is promoted without an exact checker and, for
proofs, an independent replay.

### A. Technical work (workers)

T1. Independent replays of the three chart certificates: rerun
    `solve_chart_system_two_three.py --all` and
    `solve_chart_system_two_five_seven.py --all` on a clean machine, record
    digests and elapsed times in `chris-wave-independent-reviews-20260913.md`;
    rewrite the (2,5) chain in the square-root normal form of
    `chart-polygon-consequences.md` section 8 and check it symbolically.
    Exit: replay logs committed, the (2,5) endgame expressed as "W constant,
    E_1=0" with the final identity displayed.
T2. GGV corner tables beyond Table 2: from the general propositions
    (6.1, 6.4, 6.5, 6.7, 7.8, Theorem 7.6) tabulate, for the charts (1,4),
    (1,5) and (3,5) at every admissible d up to coordinate sum 40, the
    surviving starting corners, directions (rho,sigma), face polynomials R
    and root multiplicities, with a SymPy certificate per row (the L-J lane
    output is the seed; both surviving branches at the quintic chart must
    be kept). Exit: a table note with one checker, every row PROVED HERE
    from quoted GGV statements.
T3. Descent per chart: for every (1,beta) chart with alpha=1 and Delta=3
    (all thirteen types of `delta-three-maximal-face-classification.md`)
    prove that the literal transforms of P,Q in the chart (D,1/y) are
    polynomial, following `g2-delta2-higher-root-reduction.md` section 5
    (integrality over C[x,R] plus regularity along the escaping divisor).
    Exit: one note per beta with the exact hypotheses, checker on a
    control.
T4. Finite systems for the next charts: write the analogue of
    `chart-polygon-consequences.md` for (1,4) and (1,5) (chart total degree
    equals the corner weight, leading forms from T2, w-degrees, row bounds,
    forced slices) and set up the smallest (m,n) system explicitly. Exit:
    note plus checker; no exclusion claimed.
T5. Formal-ready extraction of the certificates: each certificate is a
    finite set of polynomial identities over Q with named cofactors
    (Nullstellensatz form). Restate the (2,3) chain as explicit identities
    `1 = sum c_i * e_i` and the row identities `J(F,G) = ...` with all
    polynomials written out in a machine-readable file (JSON or Lean
    syntax), so that they can be kernel-checked by `ring` or
    `linear_combination` in jc2-formal without re-deriving anything.
    Exit: files committed under `research/general-pq-carry-20260911/formal/`
    and replayed by a checker that verifies each identity by expansion.
T6. Literature calibration additions: polynomial pairs with monomial
    Jacobian J(F,G)=r^a w^b, polynomial parts of fractional powers
    (Magnus, Lee-Li IV, GGV 1406.0886), with exact statements and what they
    do and do not contain about the residual obstruction. Exit: items
    appended to `literature-calibration-20260913.md` with quotations.
T7. Port and cross-check Maximilian's cusp records (x=0 boundary gcd
    identity and the blacklisted transfer) into the chris notes as
    controls; keep the evidence classes; do not modify `max`. Exit: one
    commit on chris.

### B. Hard blockers (controller and Chris)

H1. Uniform (2,n) at d=4: prove the five-row residual system empty for
    every odd n. Target statement in `chart-polygon-consequences.md`
    section 8 (rows force W constant and E_1=0; then an ODE-type constraint
    on a coefficient function with no polynomial solution). Test every
    candidate argument on n=3,5,7 (certified) and n=9 (computed).
H2. General m at d=4: the same with the m-th root (57 coefficients at
    m=3, resonant rows at tail indices 3,6,..,3m-3). With H1 and the
    bridge lemma this is B>20.
H3. The residual theorem in corner terms: state and prove the emptiness
    in terms of the corner data (multiplicity pattern of the face,
    descent) rather than the specific form r(r-w)^3, so that every alpha=1
    chart is covered at once. Needs T2 and T4 as inputs.
H4. Descent in every adapted chart (T3 is the mechanical part; the general
    statement for arbitrary corners is a blocker).
H5. alpha>1: obtain a finite system with the elimination structure on the
    cyclic cover (y=t^alpha) or in the toric chart with Euler corrections;
    the Type II (3,5) chart is the test case (one face at d=6,
    R=x^3(xy^2-lambda)^15, polynomial on the cubic cover).
H6. Coverage per chart family (the bridge lemma redone for each family).
H7. Fallback only if H3 or H5 fail: the universal producers G0/G1.

### C. Formalization track (jc2-formal, Palomar)

State of `itpplasma/jc2-formal` at 57cdecb (13 September): the direct
route is complete up to the single producer `jc2_of_mu_one_producer`
(every Keller map has generic degree one); the doubled route is complete
up to `HC4Formal.DoubledKellerStatement`; `Challenge.lean` freezes
unrestricted JC2 with all four inverse identities; `Solution.lean` is
absent by design while the endpoint is open. Lean v4.33.0, Mathlib
db584cd6, algebraic-analysis 8c1c96e0, Lake manifest committed;
`bash scripts/verify.sh` is the gate. The corner-machine route does not
change the producer slot: a finished paper proof supplies `hProducer` and
nothing else.

Trigger for direct work in jc2-formal: the moment H3 and H5 are proved at
the author-proof level with every external input named (GGV corner
theorems, Abhyankar-Moh front end), so that the whole producer is a
finite list of theorems with known statements. Until then only bounded,
already-proved pieces are formalized, on a branch, never on the
formal repository's main without the verify gate.

Staged formal work packages (names are planned, not compiled):
  F-A `JC2Formal/Corner/ChartSystem.lean`: the cubic chart r=xy^3-cy,
      w=1/y as a substitution on `MvPolynomial (Fin 2) C`, the Jacobian
      identity J_(r,w)=-kappa*w, the descent ring as a subalgebra, the
      total-degree and w-degree bounds (from T4/T5 data). Phase I.
  F-B `JC2Formal/Corner/Certificates.lean`: the (2,3), (2,5), (2,7)
      emptiness certificates as kernel-checked polynomial identities
      (`ring`, `linear_combination`) over the explicit coefficient
      parametrization; input from T5. Can start now.
  F-C `JC2Formal/Corner/GGVCorner.lean`: the literal-chart corner theorem
      with GGV Theorem 7.11 and Propositions 5.20, 6.1(9) as EXACT
      interface hypotheses (Phase I literature boundary), conclusion
      [x^p]P=y^(3p). Phase II would formalize GGV's corner theory itself.
  F-D `JC2Formal/Corner/UniformResidual.lean`: H1/H2/H3 once proved.
  F-E front end (degree-sum-minimal chart, Abhyankar-Moh inputs as
      interfaces) and the bridge lemma; then the producer.
  F-F Palomar package per `dc2/docs/formalization-plan.md` section 6:
      freeze commit and pins, Challenge/Solution split, comparator,
      NanoDa replay in a credential-free clone, provenance metadata,
      human-chosen license; only after the unrestricted statement is
      proved and separately authorized.

Operational instruction for the formal repository: work on a branch named
`corner-machine`, keep `Challenge.lean` untouched, add modules under
`JC2Formal/Corner/`, run `lake exe cache get` and `bash scripts/verify.sh`
before every push, record axioms of every new theorem in
`docs/verification.json`, and update `PLAN.md` there (it owns formal
status; this file owns mathematics).

## Unrestricted minimal-counterexample chart coverage

Read `research/general-pq-carry-20260911/unrestricted-minimal-source-front-end.md`.
**PROVED HERE; independently audited, including arbitrary gcd(p,q).**

If any polynomial Keller counterexample exists, one minimizing the full
ordinary degree sum enters the literal source chart with

    0<alpha<beta, gcd(alpha,beta)=1,
    q>p>=2, p not dividing q, gcd(p,q) unrestricted,
    top(P)=(x^alpha*y^beta)^p, top(Q)=(x^alpha*y^beta)^q,

both full rectangles, aligned leading y coefficients, and the signed-strip
support bounds. Every normalization is an explicitly invertible polynomial
source or target map. The positive-weight argument supplies the missing Q
degree bound; its reciprocal-slope source shear strictly lowers BOTH complete
component degrees and is excluded by global minimality. The remaining
transformations preserve both degrees. No degree adapter, fixed tuple or
generic coefficient assumption is used.

The resulting A=P and B=Q are literal pullbacks, with A monic depressed.
Both marked source ideals are proved in both directions. Only afterward
the actual-source residue theorem gives kappa0=0 and the monomial endpoints.
Thus unrestricted front-end coverage is closed. The universal restrictions
below now apply to a hypothetical globally minimal counterexample. The
remaining noncoprime cases still require a residual contradiction or a
genuine Keller degree reduction.

## Primitive system excluded; actual source center fixed

Read `research/general-pq-carry-20260911/logarithmic-root-trace-primitive-elimination.md`
(13 September). **PROVED HERE at its stated scopes; independently audited.**

The entire primitive saturated 2:3 system (S),(J),(L),(D) is impossible.
This includes every scalar timing, repeated factor and earlier moving
H,N,Q,R coefficient. The proof reconstructs the complete Laurent polynomial
pair

    A=x^(-2delta)*(H^2+x^rho N),
    B=x^(-3delta)*(H^3+(3/2)x^rho HN+(3/8)x^(2rho)Q),
    J_xw(A,B)=3*kappa/(8x).

For any polynomial pair over C((x)) with Jacobian c/x, a monic integral
normalization of A has only one specialization root. Polynomial
antiderivation and Hensel-cluster traces give

    (U_i-U_j)'=-(c/x)*(M_i-M_j).

A Laurent derivative has zero residue, forcing the cluster centers to
coincide. Here the reduction is G^2, whereas primitive saturated G has
degree at least three and cannot have a single root. The former timing,
factor, squarefree-D, high-normal-degree and half-step queues are all closed
for this full primitive system. Their proofs remain valid but are unused.

A separate theorem uses the literal polynomial Keller pair. There is a
polynomial Psi satisfying

    d(Psi-sQ)=kappa*y dx on P=s.

It forces the leading coefficient ratio [y^(n-1)]P/[y^n]P to have zero
finite residues. Thus the actual signed-strip centering constant kappa0
vanishes. The same source identity forces, uniformly in p:q and their gcd,

    Ahat(0,w)=w^(beta*p),  Bhat(0,w)=w^(beta*q).

These are produced source restrictions. They do not imply that the complete
P,Q are powers or that the finite packet is in the plane field.

**Next producer work:** use the actual characteristic/contact and finite
source reconstruction below to constrain multimode source deformations,
or prove residual-specific transverse regularity. Do not reopen the
excluded full primitive system.
Its uniform w-degree bounds and full square/bracket equations are essential;
an arbitrary rational companion or truncated jet system is outside its scope.

Replay: `check_logarithmic_root_trace.py` verifies the full weighted identity,
moving-root periods, exact source primitives and polynomial/rational,
simple/higher-pole controls. The written proofs and independent audits carry
the universal statements.

## Polynomial source key and unrestricted active-gcd restrictions

Read `research/general-pq-carry-20260911/zero-endpoint-source-consequences.md`
and `integral-characteristic-magnus-contact.md` for actual source attachment.
The new proofs are `source-key-polynomial-characteristic-consumer.md` and
`universal-finite-contact-active-gcd.md` in the same directory.
**PROVED HERE at their stated scopes; independently audited. The final
two-characteristic-pair exclusion is QUOTED/CHECKED prior art.**

For coprime actual powers p,q, descending numerical-semigroup cancellation
constructs a genuine polynomial H(P,Q), with no negative target powers,
whose first forced degree is beta*(p*q-p-q)+1. Every negative Magnus mode
and later scalar term is retained. This identifies the actual first key,
not just a formal gcd list, and verifies the hypotheses of Makar-Limanov's
published two-characteristic-pair contradiction. It excludes coprime p,q
for EVERY Delta, superseding the older coprime Delta=1 family theorem.
The same consumer excludes all-active-indices-in-d*Z for d=gcd(p,q),
because that smaller expansion is then proved, not inferred from p:q.

For general Delta, every generic P=s branch at x=0 satisfies

    ord_x y>-1,       d_x Q=-kappa*partial_s y,
    ord_x Q>=0.

Escaping branches exist and attach to prime divisors in the actual finite
normalization of C[P,Q] in C(x,y), with finite nonconstant target images.
Taking all conjugates proves the monic characteristic polynomial

    C(x,s,T)=product_(P(x,y_i)=s)(T-Q(x,y_i)) in C[x,s,T].

Thus the actual Q is integral over C[x,P], uniformly in p:q, and P(0,y)
is nonconstant. This statement is about the original source, not its
auxiliary packet cover.

For arbitrary gcd(p,q), define the ACTUAL active gcd

    d=gcd(p,q),
    g=gcd(p, every r with a_r!=0 in 1-p<=r<=q).

Constant-prefix monic Hensel refinement separates every active packet
over C[x][[s^(-1/p)]], without x inversion or discarding merging zero
strata. The full scalar orbit has one deficient elementary coefficient,
proportional to x^(g*Delta); it vanishes at x=0. Thus every actual q0(s)
agrees with its finite packet through exponent -1. Exact antiderivation
removes the -1 coefficient. An optional a_(-p)/s representative remains
free; the resulting difference retains -a_(-p)/s explicitly.

All active finite-jet terms, INCLUDING negative indices, force every
actual inertia degree above s=infinity to be divisible by p/g. The
complete original-source divisor budget is therefore

    deg P(0,y)=(p/g)*ell0,  [F_E:C(s)]=(p/g)*ell_E,
    sum_E e_E*ell_E=beta*g-ell0,
    sum_E h_E*ell_E=alpha*g,
    g*Delta-ell0=sum_E(e_E-h_E)*ell_E>=1.

Combining with the polynomial-key consumer gives the universal restrictions

    1<=g<d,  g*Delta>=2.

This excludes all d=1; the left-face argument below now excludes ALL Delta=1.
This is not a fixed-degree computation or an assumption that negative
modes vanish. Contact alone still does not identify q0 with the finite
packet: the retained nodal control has a nonzero later remainder.

## Universal left-face inequality and consecutive-slope exclusion

Read `research/general-pq-carry-20260911/universal-left-face-slope-obstruction.md`.
**PROVED HERE; independently audited, with arbitrary repeated factors.**

For an actual nonmonomial left face F=P_w with w=(-e,h), 0<h<e,
gcd(h,e)=1 and positive weight omega, the original Keller algebra supplies
a rational homogeneous tau with J(F,tau)=F. Writing

    F=x^l*y^r*product_i(x^h*y^e-c_i)^S_i,

the exact rational differential equation forces at least one of
(r-l)/omega and (e-h)*S_i/omega to be a positive integer. All nonzero
roots and their multiplicities are retained. For its upper-right corner
(m,n), this gives 0<omega<=n-m-1.

The actual monomial endpoint and nonconstant P(0,y) produce such a face
directly from the source support, with

    1<=beta*h-alpha*e<=Delta-1.

Thus EVERY Delta=1 source pair is excluded, for arbitrary p,q,d,g.
A globally minimal counterexample must have Delta>=2. For EVERY Delta=2
pair, beta*h-alpha*e=1<e produces the original polynomial primitive root
D=(P^(1/p))_+. No active-gcd-one hypothesis is needed for polynomiality.

For active g*Delta=2, the already constructed leading form
(x^a*y^(a+2)-c*y)^(p/g) has weight a*p/g. The same inequality forces a=1:

    g*Delta=2 => g=1, alpha=1, beta=3.

The surviving cubic has an actual rational companion; that companion is
not polynomial and is explicitly retained. The rational-slice machinery
is reconstructed classical Dixmier/Keller machinery, not claimed as
historically new. `check_left_face_rational_slice.py` guards monomial
Keller controls, repeated-root resonances and the strict root threshold.

## Full-window face powers and the complete Delta=2 face types

Read `research/general-pq-carry-20260911/full-window-left-face-power.md`.
**PROVED HERE; independent Astra/max audit PASS.**

For the actual maximal left face containing the source corner, the complete
active window, including negative indices, now forces

    F=P_w=H_w^(p/g), H_w in C[x,y].

The proof uses the exact weighted Jacobian equation. With
K=beta*h-alpha*e, n=beta*p and D0=K*(p+q-1), EVERY retained root-coordinate
tail row j<=1-n is divisible by t^(D0+1). No scalar or later row is deleted.
Successive t orders then force every active initial fractional power to be
rational, and root multiplicities give the displayed original polynomial
power. This controls arbitrary moving coefficients, not just an endpoint.
The required pre-scalar window is independently reconstructed in section
1.1 at the literal chart; the broader finite-packet module is not promoted.

For Delta=2, K=1 and the necessary rational face equation has exactly two
types: one or two distinct nonzero levels of u=x^h*y^e. Type I retains its
full one-parameter rational-slice family, including both pole-cancellation
strata. Type II retains its l=0 source stratum. Both force

    delta=e-h odd, delta|g.

In Type II the stronger condition is delta*v/gcd(v,j)|g, with
v=p/delta and j=(r-l)/delta; equivalently p/g divides both v and j.
The proof gives every exponent and level relation explicitly.

These conclusions concern the maximal source-corner face, not the full P
or exclusion of every Delta=2 pair. The all-polar theorem below supplies
the separate alignment argument for later polar transitions.
The reusable checker `check_full_window_left_face_power.py`
retains nonzero infinite tails, nondepressed inverse roots and the exact
countercontrols to dropping beta>1 or the general-K window hypothesis.

The Delta=3 analogue is classified:
`delta-three-maximal-face-classification.md` (AUTHOR PROOF, audit pending)
proves that the maximal left face belongs to exactly one of ten K=1 or
three K=2 resonance types of the rational-slice equation, with
alpha*delta=3h-K, beta*delta=3e-K, delta|2g for K=1 (even delta not
dividing g is possible, so the Delta=2 divisibility does not transfer
verbatim) and odd delta|g for K=2; that the primitive root
D=(P^(1/p))_+ is polynomial in every Delta=3 type, the equality case
(xy^4-cy^2)^p included; and that the chart (D,1/y) is birational iff
alpha=1. This supplies the chart for a Delta=3 immersed/cuspidal analysis
but no reduction yet: polynomial D does not make the chart transforms
polynomial, and the composition controls satisfy every face statement.

## General polynomial effective root and all polar transitions

Read `research/general-pq-carry-20260911/all-polar-window-and-effective-root.md`.
**PROVED HERE; independent Astra/max audits PASS for the algebraic and
analytic/descent parts.** This applies uniformly to the actual source
family, including g*Delta>2, with N=p/g.

The monic characteristic and its complete constant-prefix factors are
defined over C[x][[u]]. They evaluate at EVERY discrete source valuation
with v(x)>=0 and v(P)<0. The full window error lies strictly beyond every
active negative mode. The actual local Galois group then fixes P^(g/p),
so an N-th root exists in that base completion. Every later literal
polar chart consequently has an N-th-power initial polynomial. Moving
prefixes, repeated roots, zero coefficients and all later tails remain.

At each first-bounded root cluster, its multiplicity is divisible by N.
Single-valued exterior roots and bounded contour integrals now prove

    R=(P^(g/p))_+ in C[x,y],
    deg_y R=beta*g, deg_x R<=alpha*g, deg_y R(0,y)=ell0.

Above x=0, P and R have exactly the same bounded paths; on polar paths
v(R)=v(P)/N. Norms over ALL source roots, with an explicit finite
coefficient-specialization argument, give

    R integral over C[x,P], P,Q integral over C[x,R],
    (Q^(g/q))_+=R+a_(q-g)/(q/g).

The two base rings have the same integral closure in C(x,y), and the
source projection degree decreases from beta*p to beta*g when N>1.
The residual restriction g<d supplies this strictness. No target-field
membership, regularity at the affine Kummer divisor, polynomial Keller
mate or Keller degree reduction follows. G0/G1 remain OPEN.

The reusable checker `check_general_effective_root.py` retains the exact
counterexample to corner-only descent: P=(x*y^5-y^3)^2+y^5 has a square
corner but (sqrt(P))_+=x*y^5-y^3+1/(2*x). Its later polar initial form
4*W^2+1 detects the missing square. Noncomposition norm, zero/repeated
and genuine infinite-tail automorphism controls are also retained.

## Active gcd two: full higher-root shapes and a produced reduction

Read `research/general-pq-carry-20260911/g2-delta2-higher-root-reduction.md`.
**PROVED HERE; independent Astra/max audit PASS.** This is an all-p,q
theorem with actual g=2, Delta=2 and g<gcd(p,q), not a fixed degree pair.

The source restriction on the maximal face gives h*ell0<=g*K, strictly
when that face is divisible by x. Together with the complete face types,
only (alpha,beta)=(1,3) and (3,5) survive. The full original roots in
both types are determined up to their explicitly retained coefficients.
In Type I,

    D=xy^3-cy+d0,
    R=D^2+Axy^2+Bxy+Cx+a*y+b.

In r=xy^3-cy,w=1/y the entire nonpolynomial part is a/w. When a=0,
actual integrality PRODUCES polynomial chart transforms of P,Q. If their
boundary parametrization is immersed, the full cyclic quotient constructs
a noninvertible polynomial Keller pair with degrees at most 3p,3q,
strictly below the original 4p,4q. Thus genuine reduction now reaches
this g*Delta=4 subfamily. Immersion is not inferred from the root form.

Type II has (alpha,beta)=(3,5) and retains its l=0 face. In the original
symplectic chart u=xy^2,v=1/y, its full root is

    R=-4c^3/v+H(u,v),
    H(u,0)=(-3cu+d0)^2+e12*u+e00, c!=0.

The compulsory pole is not removed. Type I a!=0, cuspidal a=0, all
Type II survivors, and other g,Delta remain open. Source shapes alone
have exact Jacobian-zero controls; they do not force the Keller producer.

Read also `type-one-pole-exclusion-moving-chart.md`. **PROVED HERE at the
Type I scope; Astra audit PASS.** In the moving source chart r=z/t, w=t^2
the Type I model becomes monic calP,calQ in C[t,z] with
calP(0,z)=(z^2+a)^(p/2) and t*J(calP,calQ)-p*calP*calQ_z+q*calP_z*calQ
=2*kappa*t^(p+q+3); the resonant coefficient t^(p+q+3)*T^(-p-3) in the monic
root coordinate equals -3*kappa*a^2/(4p) and must vanish. Every Type I
model therefore has a=0 and polynomial chart transforms, so
Type I reduces entirely to the boundary-cusp problem; Type II's analogous
coefficient is zero and this mechanism does not touch it.

## Active-gap-two geometry and the cubic source

Read `research/general-pq-carry-20260911/active-gap-two-finite-source-model.md`.
**PROVED HERE; independently audited, including noncoprime effective powers.**

The general strict-slope producer proves (P^(1/k))_+ is an original
polynomial if P has leading term x^(A*k)y^(B*k) and every generic P=s
root has pole slope at most H/E with B*H-A*E<E. Equality is insufficient.
The new left-face theorem supplies this strict hypothesis for every
Delta=2 source pair. The earlier Delta=1 polynomial-root result remains
valid but is superseded by exclusion of that entire family.

In every surviving active-gap-two class g*Delta=2, put

    p_star=p/g, q_star=q/g, a=alpha*g, b=beta*g.

The refined budget gives one escaping E with e=b-1, h=a=e-1 and
[F_E:C(s)]=p_star. The full finite jet proves F_E=C(s,q0), even though
gcd(p_star,q_star)=d/g>1. Its actual completion supplies constant pole
prefixes and literal polynomial transports P_j,Q_j, with residue degrees
p_star,q_star and C(K_j,L_j)=C(Y). The actual target ramification is e.

Here R=(P^(1/p_star))_+ has degree b in y and a nonconstant linear
restriction on the finite line and every escaping chart. The general
theorem above now supplies its polynomiality and both finite-normalization
directions without the active-gap-two restriction. This class retains
the stronger explicit transports and residue-field data just stated.
The distinction between primitive and effective roots remains valid;
the left-face theorem excludes the active-gap-two model's g>1 cases.

The surviving model has

    R=x*(y^3+A*y+B)-c*y+C, c!=0,

and P,Q are regular at y=infinity on its generic rational fibre. The
construction retains every cubic discriminant stratum and every x=infinity
place; the horizontal theorem below now excludes the double-plus-simple
stratum. Squarefree and triple-root cubics remain live.
The new checker `check_active_gcd_contact_controls.py` guards constant
versus x-dependent separation, negative-index inertia, contact versus
equality, primitive versus effective roots, and nonzero carries.

## Cubic right factors and a genuine polynomial degree reduction

Read `research/general-pq-carry-20260911/rational-cubic-right-factor-reduction.md`.
**PROVED HERE; independently audited.** Minimality here means the minimum
ordinary degree sum among ALL genuine polynomial Keller counterexamples.

For the surviving cubic R, the differential kappa*dy/(y^3+A*y+B) controls
every common rational right factor of P,Q over C(R). A double root of the
cubic forces field degree one. In the squarefree case, original polynomial
descent makes both source x-derivatives vanish at any ramified root, which
contradicts the constant Jacobian. All ramification indices are allowed.

The only remaining proper factor would be quadratic in the triple-root
case. Its actual parity gives a polynomial Keller pair in (r,h), h=1/y^2,
of degrees at most floor(5p/2), floor(5q/2), strictly below 4p,4q. A
polynomial inverse for it would make 1/y^2 polynomial in the original
P,Q, so it is a genuine smaller counterexample and violates minimality.
Consequently the original model satisfies

    C(R,P,Q)=C(x,y).

This does not yet put R in C(P,Q). The exact triple-root descent ring is
C[r,r*w,w*(c+r*w),w^2*(c+r*w)], with r=x*y^3-c*y and w=1/y.
The retained primitive Jac=w control has nondividing critical degrees
(4,10) but fails this ring condition by an explicit y^(-2) term. Thus a
general critical-degree assertion cannot replace original plane descent.

The polynomial-slice alternative is now **REFUTED at this exact scope**:
no R=x*C(y)+B(y) with nonconstant C has a polynomial S with J(R,S) in
C*. Highest-x-coefficient cancellation reduces any proposed S, modulo
C[R], to T(y), where C*T' would have to be a nonzero constant. This
independently audited obstruction includes all cubic strata. It rules
out that proposed next step, not the original Keller pair.

## Constructed Keller quotients for immersed source curves

Read `research/general-pq-carry-20260911/immersed-source-cyclic-keller-reduction.md`
and `nonmonic-immersed-squarefree-keller-reduction.md` in that directory.
**PROVED HERE at their stated scopes; independently audited.** These
construct full polynomial Keller pairs, with strict ordinary degree loss
and a separate noninvertibility proof. No common right factor is assumed.

For the monic source model r=x*y^beta+B(y), beta>=3, with the theorem's
source rectangles and pure leading edges, literal chart polynomiality
and gcd(F_r(r,0),G_r(r,0))=1 produce

    u=r+E(w), h=w^(beta-1), w=1/y,
    F=F0(u,h), G=G0(u,h), J(F0,G0)=-kappa/(beta-1).

The full-row argument constructs the cyclic action; an original-plane
pole-orbit budget bounds E. At beta=3 the new degrees are at most 3p,3q;
at beta>=4 they are at most 2p+floor(p/(beta-1)) and
2q+floor(q/(beta-1)), below the original (beta+1)*p,(beta+1)*q.
The actual triple-root cubic supplies every premise except immersion.

The squarefree cubic no longer needs monic r-leading coefficients. Its
immersed boundary produces a proper ORIGINAL rational coefficient field
from a separately identified Kummer field. A strict majority-of-roots
pole argument removes centroid poles at every zero simultaneously;
original affine polynomiality then forces the rational factor to have
degree two. The resulting full polynomial pair is in

    u=xy^3-cy-b/y, h=1/y^2,
    J(F0,G0)=-kappa/2,
    deg F0<=floor(5p/2), deg G0<=floor(5q/2).

In both constructions an inverse would make h=y^(-d), d>=2, a polynomial
in the original P,Q, which is impossible. This is genuine Keller degree
reduction at the explicit family scopes, not source projection descent.
Consequently every globally minimal surviving gap-two cubic model has
a common derivative zero on its escaping parametrization. Immersion
allows nodes of the image; generic target automorphisms cannot remove
the remaining derivative zeros. Cuspidal squarefree/triple models and
the unrestricted g*Delta>2 producer remain OPEN.

## Squarefree gcd-two sources have only balanced leading data

Read `research/general-pq-carry-20260911/low-leading-root-budget-and-balanced-squarefree.md`.
**PROVED HERE; independent Astra/max audit PASS.** No immersion or cusp
multiplicity restriction is imposed.

At a leading-x-coefficient root with multiplicity ratios lambda<1,
the actual Newton and logarithmic-root arguments give strict pole slopes
below one when d*lambda<=1, d=gcd(p,q). The local characteristic remains
monic after specialization; every residue-field P-degree is divisible by
p/d. The two original divisor budgets then force d*(1-lambda)>=2 when
lambda>0. This excludes lambda=1/2 for d=2.

Consequently every actual squarefree cubic with gcd(p,q)=2 has, up to
permutation, precisely (lambda_0,lambda_+,lambda_-)=(0,3/2,3/2), and

    C=y^3-(3/2)*a0^2*y,
    [x^p]P=(y^2-a0^2)^(3p/2),
    [x^q]Q=gamma*(y^2-a0^2)^(3q/2), a0*gamma!=0.

All asymmetric leading-data strata in this entire family are excluded.
The balanced cuspidal stratum, all later coefficients and d>2 remain.
The proof produces no proper coefficient field or Keller quotient there.

## The cusp obstruction pinned: local lemma and the thirteen d=4 strata

Read `research/general-pq-carry-20260911/local-boundary-cusp-lemma.md` and
`squarefree-cubic-leading-data-d4.md`. **PROVED HERE at their stated
scopes; independent Astra and Sol audits PASS**, recorded in
`chris-wave-independent-reviews-20260913.md`. The cusp lemma assumes a
nonconstant boundary germ (finite h), automatic for monic degrees p,q>=2.

In the chart J_(r,w)(F,G)=-kappa*w, at a common zero of f'=F_r(r,0) and
g'=G_r(r,0) of orders h1,h2: |h1-h2|<=1, the first transverse row (F_1,G_1)
has Wronskian -kappa there, the image branch has multiplicity h+1 with
Puiseux pair (h+1,h+2), and the local degree is h+2. Globally F_1=L*U,
G_1=L*V with d=gcd(f',g'), U=f'/d, V=g'/d, S=U'V-UV', and

    kappa+L^2*S=2*d*(F_2*V-U*G_2),  gcd(d,L*S)=1,  deg L<=deg d-1.

The immersed argument is exactly deg d=0 forcing L=0. The total cusp order
is at most min(p-1,q-1) and (f,g) has no common polynomial right factor of
degree above one. The exact chart family F=f+lambda*w, G=g+lambda*(q/p)*r*w
with f'=p*d, g'=q*r*d has J=-kappa*w and attains total cusp order p-1; in
original coordinates it carries the pole lambda/y. Hence the missing input
for every cusp stratum is original polynomial descent of the multiplier L,
not another chart row or another local jet.

At d=4, GGV's B=16 corner, the squarefree leading data admit exactly
thirteen strata: with Kummer degree two, 4*(lambda_0,lambda_+,lambda_-) in
{(0,2,10),(2,2,8),(0,6,6)}; with Kummer degree four, (0,1,11),(0,3,9),
(0,5,7),(1,1,10),(1,2,9),(1,3,8),(1,5,6),(2,3,7),(2,5,5),(3,3,6). Each has an
explicit (tau,H,C,A_p,B_q) normal form with nonzero cubic discriminant; the
d=2 half-integer exclusion does not apply and no other reviewed condition
removes a stratum. The B=16 job is therefore explicit: for each of these
thirteen squarefree strata and for the triple-root model, use original
descent to kill L or produce a genuine reduction at the cusp. GGV's
Corollary 7.13 opposite edge is NOT yet a checked input for this chart:
`gcd16-corner-normalization-and-controls.md` (PROVED HERE at its
conditional scope; Sol audit PASS) records that the calibration note quotes it without its
quantifiers and that GGV minimize the degree gcd, not the degree sum. The primary-source
dictionary `ggv-normalization-dictionary.md` (arXiv:1401.1784v3 quoted;
audit pending) shows that this mismatch is void at d=4, since a literal
cubic d=4 pair has gcd(deg P,deg Q)=16=B and is GGV-minimal, and pins the
remaining bridge exactly: Corollary 7.13 is existential through the
Corollary 5.21 normalization, which applies Proposition 4.7's unspecified
automorphism (able to change the Newton polygon and [x^p]P) and then a
y-translation (which preserves root multiplicities). The transfer needs a
proof that the literal chart, which already has monomial top forms,
satisfies the Corollary 5.21 successor condition, or that the automorphism
can be chosen as a y-translation. The bridge is now closed (PROVED HERE with GGV as quoted input):
`ggv-literal-chart-corner-theorem.md` (Astra lane with the primary source;
independent Astra audit PASS, 386 fresh checks) applies GGV's universal Theorem 7.11 and
Proposition 6.1(9) to the literal pair standardized by a y-translation
(Proposition 5.20) and proves [x^p]P=y^(3p), C=y^3 at d=4: all thirteen
squarefree strata are excluded for an actual Keller pair, and
gcd(deg P,deg Q)!=16 reduces to the cusp problem in the triple-root chart
and in the g=2 Type I chart. The same note gives conditional opposite restrictions
(res(xy^4)=lambda0, v(R)=-v(y), sum_B b_B d_B k_B<=2) and a (32,48)
near-Keller control that satisfies both faces, descent in both charts, the
field identities and the row-one cusp congruence yet fails the determinant
at w^2: the bridge must use the full determinant with the actual global
coefficients. Two further controls ported from `max` (f40f40c) close the
finite-depth routes: an original-polynomial family F_N=f+alpha*S_N,
G_N=g+alpha*(q/p)*r*S_N with S_N=(u/c)*sum_(j<=N)(-z/c)^j in A retains
L!=0 while agreeing with the determinant through row w^(N+1), and the
formal completion f+alpha*w has J=-kappa*w with any cusp but w is not in
A; the Laurent rewrite t=r*w (constant Jacobian) admits no
constant-Jacobian Laurent automorphism giving a strict degree loss. A
cusp proof must therefore use the complete descent ideal globally at
t=-c (x=0) with finite support and the rectangle bounds. With the corner
theorem the problem becomes finite: `chart-polygon-consequences.md`
(controller, review pending) shows that at d=4 the chart polynomials have
total degrees p,q with leading forms H^m,H^n, H=r(r-lambda_0 w)^3,
w-degrees 3m and 3n, forced top rows, row degrees deg_r F_j<=p-j and a
top-down row recursion from the opposite end, so the determinant identity
is a system of 3m+3n polynomial rows coupling the cusp (rows w^0,w^1) with
the GGV corner (rows w^(3m),w^(3n)).
Curve theory alone does not close it either: `boundary-curve-genus-budget.md`
(AUTHOR PROOF, audit pending) gives the exact genus budget of the boundary
curve with its cusps, nodes and infinity separations, proves that no
opposite boundary divisor maps onto Gamma, and shows on the boundary of
the (32,48) control (one cusp, 24 nodes, infinity pair (4,21)) that the
missing step is a strict inequality on the infinity separations that must
come from the complete descent ideal and the full Keller identity.
The fold-correspondence route (`fold-correspondence-block-structure.md`,
AUTHOR PROOF, audit pending) is pinned as well: the Gamma meridian is a
pure transposition, its conjugates generate symmetric groups on blocks of
size b with b-1 fold partners, a cusp forces b>=h+2 but no proper block,
and the fold transposition does not act on C(x,y) at a cusp; the exact
gate is that no fold block mixes retained sheets with sheets escaping to
an opposite divisor.
The algebraic route (`laurent-row-system-and-extreme-row-control.md`,
AUTHOR PROOF, audit pending) shows that the Laurent rows in (s,X) are
exactly the w-rows, that the rows above w^p consist of tails, and that an
(8,12) control with full descent, literal depression and a cusp with L=1
satisfies rows 0, 1 and the extreme row while failing row 2, so the proof
must use the complete finite system with all mixed terms.
The complete finite system CAN be solved: `chart-system-two-three-certificate.md`
(PROVED HERE at the fixed-system scope; exact reproducer; Astra audit PASS) proves that at
(m,n)=(2,3) it has no solution at all. The mechanism is the one to
generalize: F=A^2+B with A the w-adic square root and B the descent-forced
remainder, the top-down rows force G=[F^(3/2)]_+ up to F, A, 1, the
residual rows 4..1 kill the remainder coefficients through Euler operators
without polynomial kernel, the nonzero scalar forces W constant, and the
last row becomes 3TT'=z for a polynomial T. Row 0 and the cusp are not
used, so if the mechanism extends to all (2,n) (lane running) and to all
(m,n), the d=4 chart is empty outright and gcd(deg P,deg Q)=16 is excluded
for the degree-sum-minimal counterexample. The g=2 Type I chart with a=0
is literally the same chart (r=xy^3-cy, w=1/y, c!=0, polynomial
transforms, J=-kappa*w), so the same system and the same certificate cover
both surviving d=4 strata (`chart-polygon-consequences.md` section 7).
The uniform (2,n) proof is not yet there: `uniform-chart-reduction-and-n5-witness.md`
(AUTHOR PROOF, audit pending) proves the uniform reduction for arbitrary m
(root projections polynomial and descending, G=P_n+sum lambda_j P_j, residual
rows exactly w^0..w^(3m-2), closed tail formulas, resonances at 3,6,..,3m-3)
and exhibits an exact n=5 witness with all positive rows zero and R2!=0,
so the (2,3) chain does not copy verbatim; the remaining task is to exclude
the complete mixed-tail equations with kappa nonzero for every odd n and
then for every m.
By direct computation the next two cases are also dead:
`chart-system-two-five-seven-certificates.md` (PROVED HERE at the fixed-system scope; exact reproducers; Astra audit
PASS) proves that the (2,5) and (2,7) systems have no solution with kappa
nonzero; (2,7), degrees (32,112), is
the first case beyond the published degree bounds, and its chain uses row
0 for the first time.

Read also `descent-versus-boundary-cusp.md`. **PROVED HERE at the literal
triple-root chart scope; independent Sol audit PASS after a scope repair.** The
descent ring localizes to A[(c+rw)^(-1)]=C[r,w][(c+rw)^(-1)], so original
descent imposes no local condition at a boundary cusp, and the descended
polynomials W_N=w(1-(-rw/c)^N) agree with w to any finite order: replacing
w by W_N in the sharp cusp family gives original polynomials satisfying
any fixed number of Jacobian rows with a nonzero remainder. Hence no
finite-row, jet or local argument can force L=0; a cusp exclusion must use
the complete polynomials globally. The literature record
`nonproper-curve-singularities-20260913.md` confirms that no published
result excludes cusps on non-proper components; Nguyen Van Chau 1999,
Theorem 4.4, only forces every such component to be singular, so the
immersed strata carry at least a node and the cusp question is open in
the literature as well. Two bounded exclusions hold:
P=f(xy^3-cy)+x*B(y) with deg B<=2 always has a critical point, and the
displayed (4,6) boundary family with d=r^3-delta is excluded. The exact
unsupported implication is recorded there for the triple-root chart; the
squarefree stratum still needs its own chart-specific descent conditions.

## Complete cusp factors, source periods and the actual field equation

Read `canonical-cusp-field-exclusion.md`,
`affine-sheared-ordinary-cusp-field-exclusion.md`,
`cubic-source-period-and-target-moments.md` and
`cubic-actual-field-trace-polynomial.md` in the same research directory.
**PROVED HERE at the stated scopes; independent Astra/max audits PASS.**

For every complete canonical consecutive-exponent cusp factor, finite
chart descent and the exact original polynomial intersection exclude
containment of the actual target field. Every affine shear of the ordinary
cusp is excluded too; for a nonzero shear the intersection has only one
algebraically independent generator. A local cusp does not supply any of
these complete factors. Arbitrary cusp attachment is still missing.

On the actual two-chart cubic surface N, the coefficient functional

    L_c(H)=-sum_i c^(i+1)*[x^i*y^(2i+1)]H/(i+1)

vanishes exactly when H*dx wedge dy has a global regular primitive.
Every target polynomial has zero period, whereas L_c(R)=c^2/2. This
proves R notin C(P,Q) directly at the source hypotheses. It is not an
attachment theorem; minimal counterexamples already have a nontrivial
extension by the separate field-generation result. Full moment-null
non-Keller controls prevent treating the period kernel as an ideal.

For the TRIPLE-ROOT model, y is primitive over K=C(P,Q), and the full
moments are exact original-field traces:

    Tr_(C(x,y)/K)(y^k)=G_(y^k)(P,Q), k>=1, Tr(y)=0,
    Gamma*Y^mu+A_2*Y^(mu-2)+...+A_mu=0.

Here Gamma is the reduced escaping-curve equation. Every A_j is a target
polynomial with deg_Q<=p-1, deg_P<=q-1; A_2 has both bounds smaller by
one. The constant term retains the finite-line image AND every additional
missing-divisor factor. N is open in the actual finite normalization,
not assumed equal to it. ONLY if N is finite over the target does
mu=3+deg gcd(f',g') and deg gcd(f',g')<=p-2 follow. The trace equation
and these conditional bounds do not eliminate arbitrary extra factors.

The single independent review record is
`source-reduction-wave-independent-review.md`. The concurrent provenance
audit found no exact match for the earlier immersed reductions in its
scoped search; absence of a match is not a historical novelty certificate.

## Common-corner contact and the opposite source edge

Read `research/general-pq-carry-20260911/horizontal-corner-comparison.md`.
**PROVED HERE; independent audit PASS.** For alpha=1, the vertical and
horizontal roots embed into one explicit coefficient ring in 1/x,1/y.
Their actual Magnus coefficients satisfy

    b_r-a_r in (1/y)^(beta*(p+r)-1)*C[[1/y]], 1-p<=r<=q.

The horizontal Keller equation makes b_r constant for r>1-p, hence
b_r=a_r there. At the first scalar, a_(1-p)=kappa*tau/p, where
H=tau*C-y/(beta-1) is the horizontal reciprocal-differential polynomial.
The horizontal Kummer degree h divides p and every other active index,
so h|gcd(p,q) and h<p. Nonmonomial C forces a_(1-p)!=0 and g=1.

Together with the noninteger horizontal-slope argument this proves

    alpha>1 or g>1
      => [x^(alpha*p)]P=y^(beta*p),
         [x^(alpha*q)]Q=y^(beta*q).

The h=1 and zero strata remain; h=1 alone does not force tau=0.
The checker `check_horizontal_corner_comparison.py` verifies sharp
coefficient contacts and a rational-only unbounded-genus control.
No squarefree/triple-cubic exclusion or full-P power is asserted.

## Horizontal scalar excludes the double-plus-simple cubic

Read `research/general-pq-carry-20260911/horizontal-cubic-double-root-exclusion.md`.
**PROVED HERE with QUOTED/CHECKED arithmetic; independent Astra/max audit PASS.**

For an original polynomial Keller pair with p=deg_x P and monic depressed
A(y)=[x^p]P of degree 3p, put a=A^(1/p) and C=a_+. The horizontal first
scalar produces a rational function R_h satisfying

    R_h'-(a'/a)*R_h=1, R_h=tau*C-y/2 in C[y].

Every root of R_h is simple. The residues of (R_h'-1)/R_h are the
nonnegative rational numbers M_i/p, including zero. If C has a double root and a distinct simple
root, these conditions force three distinct rational numbers with sum zero
and product -2. The checked full rational group of Y^2=X^3+1 excludes them.
The note records the primary curve data and the controller/reviewer replay
of unconditional PARI rank bounds [0,0]; this is not a bounded point search.

An explicit formal coefficient-ring calculation identifies C with the
actual constructed source cubic, not an arbitrary member of its pencil.
Thus the double-plus-simple source class is excluded, without degree
minimality, a common-right-factor hypothesis or a polynomial slice.

Squarefree and triple-root cubics remain. Their retained rational controls
satisfy the first-scalar equation, so that equation alone cannot exclude
them. The next cubic step must use further original polynomial coefficients
and descent, or produce a different actual Keller degree reduction.

## Finite Magnus packet: banked universal construction at chart hypotheses

Read `research/general-pq-carry-20260911/finite-magnus-transverse-packet.md`.
**PROVED HERE at the stated chart, cover and conditional-detector scopes;
independent review PASS**, recorded in `finite-packet-and-suffix-independent-review.md`.
The starting hypotheses are an actual signed-strip chart

    x=z^beta, y=z^(-alpha)t-kappa0*z^(-beta),
    A=P(x,y), B=Q(x,y), Delta=beta-alpha>0,
    deg_t A=beta*p, deg_t B=beta*q,

with A monic/depressed, actual source invariance and the full Keller equation.
A is the literal pulled-back original P, not a source-dependent multiple.
The source theorem above now forces kappa0=0. Monomial zero endpoints
additionally require the integral monic hatted charts stated in that theorem.
The unrestricted minimal-counterexample front end above now supplies these
hypotheses and both integral hatted charts, without restricting gcd(p,q).

Root-coordinate differentiation and source covariance construct constants
and a finite scalar-window representative

    Y^p=P,
    U_box=sum_(r=-p)^q a_r Y^r,
    [U_box]_+=B,
    R_1=...=R_(p-1)=0,
    R_p=(kappa/(p*Delta))*z^Delta*t+rho, rho in C.

All moving-D, active-digit, zero and discriminant strata are retained at these
hypotheses. The discarded r<-p completion is retained as G_low, not set to
zero. The new representative has its own generally infinite tail; old pole
budgets and later prescribed completion data are not inherited without proof.
Its complete bracket comes from J(P,U_box)=0, not from deleting later rows.

The integral packet is

    V=P*U_box=sum_(r=-p)^q a_r Y^(r+p).

It has an explicit monic annihilator of degree at most p. The literal cover
Y^p=P is Eisenstein at a reduced P=0 component, smooth and normal, with group
mu_p over the original source field and affine branch support P=0. Thus
algebraicity, integralization, and identifying this cover/fixed field are
banked setup results; V's membership in the fixed field is not proved.

## Primary global gap P1: residual-specific transverse regularity

The dicritical fixed-field bridge (NV-1 step 2) is now pinned:
`escaping-divisor-kummer-specialization-obstruction.md` (PROVED HERE at
its obstruction scope; Sol audit PASS) proves that the transverse detector is a constant on every
geometric generic fibre and unramified along the escaping divisor E, so its
Kummer pole creates no extra place at infinity; that ordinary local
specialization from E to the affine Kummer divisor F is impossible (the
E-principal parts are t-torsion, the F-principal parts t-torsion-free, and
invariant marked data cannot produce a forbidden character); and that the
qualitative nonvanishing of the forbidden projector is automatic from p not
dividing q. Any G1 producer must therefore be a global, quantitative
comparison that uses the equality of the complete actual Q with an
original polynomial. The rational control P0=r^4+r,
Q0=r^6-1/(2(4r^3+1)y^2), r=xy^3-y (Jacobian one, escaping end, nonpolynomial
Q0) shows the local geometry alone does not force the demanded
specialization.
Three global comparisons were then tested (`g1-global-comparisons-tested.md`,
AUTHOR PROOF, audit pending): the norm and trace of the detector, a
whole-line residue pairing with the full-moment coefficients, and the
integral C[P]-lattice with the complete equality [U_box]_+=Q; none closes
(GAP), and regular character weights provably cannot detect the highest
detector mode, so any producer must control the moving residues and the
poles of a meromorphic character weight from the complete polynomial Q.

Put `D_P=kappa^(-1)(Q_y*partial_x-Q_x*partial_y)` and
`K=floor(q/p)+2`. The exact detector is

    p^K*Y^(K*p)*D_P^K(V)
      =sum_(r=-p)^q a_r*product_(j=0)^(K-1)(r+p-j*p)*Y^(r+p).

Its zero modes are exactly p|r; all other derivative terms have distinct
negative Y-valuations. Thus regularity at one generic divisor over P=0 is
equivalent to V in C[P], and to V in C(x,y). It kills the nonzero scalar
carrier. In the band p<q<2p, K=3. The detector is proved; the **regularity
producer is OPEN**:

    full actual residual/source/two-ended polynomial hypotheses
      => v_E(D_P^K(V))>=0,

or an independent contradiction/strict degree drop before that conclusion.
The active-gcd exclusions, actual Q integrality, full finite target contact,
all-polar effective root and common-corner restrictions do not automatically
prove this bound.
The attachment alternative recorded in main 3f6ef9d is superseded in its
polynomial-slice part: the constructed cubic R has no such slice. A further
argument must turn original polynomial descent and the attached source
valuations into a contradiction or a different genuine Keller reduction.
Boundary-valuation existence, same-field projection drop and conductor data
alone are not that contradiction. The cubic task is scoped to g*Delta=2;
all other residual families now have a polynomial effective root and the
same-normalization comparison, but the arbitrary-parameter multimode
producer remains OPEN.
The full-window face power, complete Delta=2 face types and cubic field
identity supply actual-source inputs. The horizontal scalar excludes the
double-plus-simple cubic. The new immersed-source theorems construct genuine
Keller degree decreases for immersed squarefree and triple-root models,
without assuming the old exceptional proper factor. Their cuspidal portions
still need a contradiction or further reduction. The new squarefree d=2
theorem restricts its leading data to the balanced stratum, and complete
canonical cusp factors are excluded without producing such a factor for
an arbitrary cusp. The higher-root g=2,Delta=2 theorem produces a genuine
reduction on its immersed a=0 Type I stratum; its other strata and the
remaining g*Delta>2 families survive. Finishing cubics alone would not
finish JC2.
The conductor/normalization route is now explicitly closed at its first
target-ring bridge; see
`cubic-target-ring-descent-obstruction.md`. Finite `C[x,R]`-order data and
the exact different do not imply `R in C[P,Q]`, `R in Frac(C[P,Q])`, or target
properness. More strongly, the actual `w=1/y` valuation gives
`v(x)=2,v(R)=0,v(y)=-1` while integrality gives `v(P),v(Q)>=0`, so
`C[x,y]` is not finite over `C[P,Q,R]`; the finite-target-order option is
closed, not the JC2 problem. The retained normalized model is a hostile
control only, not a Keller pair or a JC2 counterexample.
The separate boundary-divisor audit in the same note also closes the tempting
valuation transfer: source-infinity/end-point orders do not imply
`v_E(D_P^K(V))>=0` at the affine Kummer divisor over `P=0`. That divisor is
generic-affine, not the `w=0` boundary; the auxiliary `P=u*v-1` model passes
both endpoint orders while retaining the affine pole.
Astra’s max review also audited the affine-modification surface
`N=C[x,xy,xy^2,xy^3-cy]`: its boundary classes satisfy
`div_N(x)=F+2E`, `Cl(N)=Z[E]`, and `K_N~E`, while the pulled-back Keller
two-form has the same class. The balance gives no contradiction; direct
original-coefficient compatibility remains the live cubic route.

The cross-repository full-moment transfer is now exact; read
`dc2-full-moment-boundary-transfer.md`. **PROVED at its stated transfer and
active-cubic scopes; independently audited.** Every actual finite-valued
escaping divisor maps to a component of the reduced support of the DC2
full-moment class, and every such support component is an actual boundary
value curve. A direct Magnus identification is impossible more strongly than
the valuation mismatch: the integralized Magnus principal part is killed by
`P^K`, whereas the horizontal full-moment target has no `C[P]`-torsion.

In the active cubic sector the split marked first layer has an explicit
Vandermonde residue basis. A packet-linked source polynomial has nonzero
residue on every geometric branch. Its unmarked `z^(-1)` coefficient has
zero conjugate trace, but distinct target poles keep the full `z`-dependent
moment nonzero; componentwise marking must not be silently replaced by that
single unmarked coefficient. In the triple-root stratum a different
original-source trace gives

    Tr_(C(x,y)/C(P,y))(R^(p-1)*y^2*dQ)=kappa*dy/y.

It forces a compensating missing residue at `x=infinity,y=0`. The next exact
triple-root task is restricted to cuspidal models and retains the local relation
`(p-1)r+2b+l<=0` for every residue-contributing place with
`v(y)=b>0`, `v(R)=r`, and a contributing `Q` term of order `l`. Regular `R`
therefore forces polar `Q`; finite `Q` leaves the polar-`R` branch and makes
`x` polar. Classify those opposite-boundary places, including both branches,
and turn the full polynomial descent
conditions into the existing proper-factor degree reduction or another
genuine smaller Keller pair. The old equality omitted a subleading unit
index j>=0; only `(p-1)r+2b+l+j=0` is exact. The trace and both polar
branches survive this repair.

Read also `opposite-terminal-cluster-and-simple-face-exclusion.md`.
**PROVED HERE with QUOTED/CHECKED Nguyen input; independent audit PASS.**
In an actual finite constant-prefix first-bounded chart, finiteness of Q
on one generic P branch forces its WHOLE polynomial chart regularity.
The residue-polynomial P-degree is divisible by p/gcd(p,q), even with
original x polar and v(P)=0. For an escaping simple root in a polar
prefix chart, K=Omega+ell+e>0 gives a forbidden polynomial graph, K=0
gives a nonzero impossible residue, and K<0 retains a Q pole. This
excludes those supplied charts, not every repeated opposite cluster.
The first-corner degree-loss-one corollary is already implied by older
face-power algebra and is not counted as a new frontier closure.

The exact original-field trace equation above supplies further target
coefficient and missing-factor restrictions. A source-forced quotient or
contradiction for every surviving opposite configuration is still absent.
Read also `two-ended-dictionary-and-global-budget.md`. **PROVED HERE at
its bounded scope; Sol audit PASS.** It completes the dictionary between the
source-chart data of an x=0 escaping divisor and the finite-normalization
boundary budget: target ramification rho=e+ord_t(partial_s y)>=2, residue
dictionary delta_i=(p/g)m_i, f_i*m_i=ell_i, and assembles budget, Hurwitz
and Picard identities for the cubic and both g=2, Delta=2 types. They are
consistent: stratum-wise mu>=3, 6 or 9, N_int=0 under pure edges, and the
H=deg gcd(f',g') correction holds without finiteness. The proposed
contradiction fails at two named points (ell=1 forces f=1; extra finite-Q
ramification cannot be deleted), so the global route needs the opposite-end
coefficients, covers, point corrections and nu_P, not more bookkeeping.

The genuine automorphism P=x+y^n, Q=y+P^k has an integral finite packet but
its (k+2)-nd transverse derivative has a pole. Any producer must visibly use
residual nondividing-degree/two-ended hypotheses absent from that control.
Generic Keller identities, integrality, D_Q stability, or a diagonal full-rank
detector alone are insufficient.

`norm-v-pq-not-degree-descent.md` retains a second warning: for coprime p,q,
Norm(V-PQ) has degree `(p-1)*(n+m)+1>m>n`, Q^p coefficient `(-P)^p`, and zero
stratum `F(0,Q)=a_(-p)^p`. It is not a lower Keller coordinate and does not
admit universal division by P.

## Independent route P0: coupled source-digit producer

The forcing multiplier is now canonical:
`effective-root-characters-and-forcing-multiplier.md` (AUTHOR PROOF, audit
pending) shows that regrouping by the effective root or by source-deck
characters cannot supply a decreasing invariant (every complete Magnus term
is deck-invariant and the literal window has zero Newton area), defines the
polynomial multiplier M=rem_(A_t)(Q_f^(-1) S_force/c) of the source direction,
and proves that M cannot be independent of t on an actual rational source
pair with nonzero flux and 0<Delta<beta. The exact missing equation is
therefore partial_t(Q_f^(-1) S_force)=0 (equivalently S_1=...=S_(n-2)=0):
deriving it from the canonical, degree and marked ideals closes G0. An
all-p exact local family (q=2p-1, moving root D=t^2+b/(H_2 s^2)) satisfies
the whole scalar window with constant multiplier degree 2p-3 along its
source branch, so source transport and finite-deck splitting alone cannot
lower it; the family fails rational-source descent and has active gcd 1.
The complete ideals are now written explicitly
(`g0-explicit-source-ideals-and-containment.md`, AUTHOR PROOF, audit
pending): the containment partial_t T=0 is refuted if zero flux is
allowed (uniform control H=X^alpha Y^beta+bY, P=H^p+aH^(p-1), Q=H^q with a
cusp and deg_t T=n-beta-1), so any proof must use the flux inverse
kappa*nu=1 essentially; with nonzero flux the containment is neither
proved nor refuted.

Uniform scalar-flux annihilation or degree loss for tied, t-dependent,
moving-D digits remains OPEN outside the stated closures. The faithful
full-window linearization and its source-line kernel are now explicit;
the source-support ideal is supplied by the finite reconstruction below.
Isolated-face, fixed-D and pre-scalar-only rank arguments remain refuted.
New work must exploit the retained multimode forcing and full source ideal,
not another finite sample or another local-rank calculation.
The full primitive saturated 2:3 system, all coprime source powers and
ALL Delta=1 source pairs are excluded. General production must use
kappa0=0, monomial endpoints, the active-gcd restrictions, all-polar local
roots and the general polynomial R=(P^(g/p))_+. The common-corner theorem
forces pure opposite leading edges when alpha>1 or g>1. Primitive-root
polynomiality for Delta=2 and the explicit squarefree/triple cubic at
g*Delta=2 remain stronger inputs at those scopes. The immersed-source
reductions additionally force a common critical derivative zero in every
globally minimal gap-two cubic model; this is an exact necessary constraint,
not a production of the remaining source trajectory. Later POLAR chart powers
are now proved separately; neither they nor the maximal-face theorem make
the complete P a power or control a transition with v(P)=0.
In the surviving cubic chart `x=z^3, y=z^(-1)t`, the exact source equations
retain `b_(1-n)=-kappa*z^2/(2*p)` and
`R_p=kappa*z^2*t/(2*p)+rho=kappa*x*y/(2*p)+rho`. Hence the scalar carrier
has nonzero flux `z^(-1)J_(z,t)(A,B)=3*kappa` on all zero, repeated-root and
discriminant strata, including the x=infinity pole. This refutes endpoint
flux annihilation from the current equations, not the full source ideal;
the missing producer must tie the retained multimode coefficients to the
special cubic `R`.

### Full coefficient inverse, source-Euler exclusion and finite reconstruction

Read `research/general-pq-carry-20260911/source-euler-finite-reconstruction-20260913.md`
and its three proof notes. **PROVED HERE at their stated scopes;
independently audited.** The complete moving-root coefficient Jacobian is

    H_jk=[t^(-j-k)] B_t/A_t,
    det H=(-1)^((n-1)*(n-2)/2) Res(A_t,B_t)/n^(n+m_actual-2).

The actual Keller Bezout identity constructs its inverse, including repeated
roots and digit-zero strata. The pre-scalar/scalar-shape kernel is precisely
the source line, with nonzero scalar flux; it is not zero.

For p>=2, q>p, p not dividing q, an actual residual packet cannot have only
its top q noncomposition Magnus mode. After removing polynomial composition
terms, weighted Euler rigidity and 0<Delta<beta force A and B to share t=0,
contradicting the nonzero Jacobian there. Arbitrary moving D and t-dependent
digits are included. Multiple noncomposition modes remain in the exact
forcing term; this is not a one-active-digit theorem.
In the surviving cubic specialization, put
`C_r=([t^(-j)]A^(r/p))_(j=1,...,n-1)` and
`S_force=sum_(r=-p)^q beta*(q-r)*lambda_r*C_r`. The exact moving-D equations
then give

    H*((n-k)u_k)=N*sigma*e_last-S_force,
    H*(z*u_k')=Delta*sigma*e_last,
    H*(N*z*u_k'-Delta*(n-k)*u_k)=Delta*S_force.

Since `H` is invertible, these rows absorb `S_force`; they do not force it to
vanish. In the cubic chart `n=3p, Delta=2`, and the hatted root has
`Rhat=W^3+A*X^2*W+B*X^3-c*X*W+C*X^2`; the `-c*X*W` term has exactly the
admissible marked order. Thus direct coefficient compatibility still needs a
new theorem forcing `S_force=0` or a genuine plane degree decrease.
The higher marked tests do not repair this: `Rhat` has marked order two, so
`Rhat^p` and `Rhat^q` already lie in the required powers, while the `r=-p`
mode is invisible to `F_1,...,F_(n-1)` and to the polynomial part. Its free
coefficient changes `rho=a_(-p)` without changing those tests. The missing
containment is the full canonical/source/marked ideal forcing
`S_force=0` or genuine plane degree loss; a single exact tuple replay is not
universal.

At x=1, the n-1 first-coordinate coefficients and all packet constants
determine a unique formal source branch on the justified Keller regular
locus. Reconstruct through L=n+m-1 with n=beta*p and the declared cap
m=beta*q, including degree-drop strata. The forbidden coefficients
u_(k,ell)=0 for n-k<ell<=L are equivalent to all required polynomial degree
bounds: each finite canonical residual has degree at most L. The two full
marked ideals (x,w-kappa0)^(p*Delta) and (x,w-kappa0)^(q*Delta) then test
actual original-plane polynomiality. Passing reconstructs a polynomial
Keller pair, not merely a regular auxiliary cover. The source theorem
already forces kappa0=0 on any accepted depressed branch. L is source Taylor
order, not endpoint bracket depth.

The producer is now uniform emptiness or degree loss for this explicit
multimode source ideal. All packet parameters and zero strata remain.
The primitive exclusion and transverse-detector scopes are unchanged.

Both new checkers pass: 232 pairing assertions, 3,420 source arithmetic
cases, four genuine polynomial Keller reconstructions, and one all-active
p=3,q=5,beta=2 initial packet rejected at forbidden Taylor order three.
This last discriminator is not a tuple exclusion. Canonical invertibility
and homogeneous rigidity have acknowledged GGV prior art.

## Retained controls and allocation

Audited controls ported from max stay live at their printed scopes: canonical
Euclidean carry and the p=6,q=9 endpoint image; marked-factor divisibility;
boundary-rho gluing; full-Magnus chain rule before positive-part projection;
moving spectral Kummer nonsquares; first-order balanced tangent/cokernel;
and the fixed (8,12) isolated carry-mode ideal control. These are not universal
producer theorems. Endpoint-only E-ideal, one-step, valuation/count and
unreviewed extra max claims are not promoted by this update.

### Numbered inventory of remaining hard work

These are the complete live problem categories, including alternative
routes and verification obligations. They overlap: JC2 does not require
eleven independent breakthroughs in sequence. One universal producer could
discharge several entries and bypass the alternatives. The seven parallel
Astra/max discovery lanes covered all categories; separate lanes reviewed
their substantive outputs.

1. **Triple-root cusps:** construct a smaller polynomial Keller pair or
   contradiction for arbitrary derivative-zero multiplicities. Complete
   canonical factors are excluded, but arbitrary cusps need not have them.
2. **Squarefree cusps:** produce an original coefficient-field descent or
   another reduction. For d=2 only the balanced leading stratum remains;
   its full cuspidal coefficients and all d>2 cases remain open.
3. **Higher effective roots:** finish all g*Delta>2 families. Even at
   g=2,Delta=2 the Type I nonzero pole, Type I cusps and Type II compulsory
   pole remain after the proved immersed a=0 reduction. Other Delta and g
   are not replaced by this family theorem.
4. **G0 multimode production:** prove uniform emptiness or genuine degree
   loss for the complete t-dependent source ideal, retaining every Magnus
   constant, moving root, negative mode and zero/discriminant stratum.
5. **G1 affine regularity:** derive the actual one-divisor transverse bound
   at the Kummer divisor over P=0, or bypass it by a full reduction. Source
   periods, field traces and boundary integrality do not supply this bound.
6. **Complete reduction certificates:** every proposed construction still
   needs original/global polynomiality, constant Jacobian, strict ordinary
   degree loss and inherited noninvertibility. All four are proved for
   the integrated reductions; a new construction must establish its own.
7. **Opposite-boundary elimination:** turn the first-bounded degree rule,
   simple-root trichotomy and primitive y equation into a contradiction
   or reduction for all surviving repeated and Q-polar configurations.
   Extra missing-divisor factors cannot be discarded.
8. **Fixed-map global geometry, alternative:** produce a strict invariant
   that forces the actual full boundary defect to disappear. Periods and
   finite-N Euler bounds are available; properness of N is not produced.
9. **Operator route, alternative:** force mu=1 or construct an adapted
   polynomial slice using a genuinely plane-specific property. The new
   `rank-one-gaussian-defect-bound.md` proves that rank-one twisted defect
   cohomology can retain b1(C_a), and b1(C_a)+m-1 with nonzero linear term;
   automatic acyclicity is not this producer. All punctures remain.
10. **Doubled-Hessian route, alternative:** solve the actual span-seven
    doubled class or construct invertible two-sided changes with verified
    lowering and inverse transport. Ruling-preserving frame removal gives
    no such theorem; the fixed-base span-seven obstruction was already banked.
11. **Unrestricted proof assembly and review:** a successful producer must
    cover every residual family and feed the four-identity suffix without
    changing fields or quantifiers. The live packet/cover/detector and
    suffix reviews are now closed. Unused historical AUTHOR PROOF notes
    are not silently promoted, and a future terminal candidate still needs
    a complete independent audit.

Read `research/general-pq-carry-20260911/chris-wave-handoff-20260913.md`
before starting work on the g*Delta>2 families, and its companion
`obstruction-catalog-20260913.md` before proposing any producer: the
catalog lists every recorded refuted inference and hostile control with its
location. `docs/proof-map/proof-map.pdf` is a generated clickable view of
the proof graph (regenerate with `docs/proof-map/build_proof_map.py` after
any graph change); it is a view, not a status source. The handoff note records the ordinary-degree mapping
N=(alpha+beta)*p, M=(alpha+beta)*q, gcd(N,M)=(alpha+beta)*gcd(p,q) with
gcd(p,q)>=2 proved here, enumerates the admissible chart tuples
(`enumerate_residual_tuples.py`), and notes that the historical (72,108)
chart (alpha,beta,p,q)=(4,5,8,12) has Delta=1 and is now excluded, while
that degree pair retains thirteen admissible charts with Delta>=2.
`literature-calibration-20260913.md` verifies the published constraints at
their primary sources (Magnus; Nakai--Baba; Appelgate--Onishi; Nagata
1988/89; Abhyankar 2008; Moh 1983; Nguyen 2025; Heitmann 1990; GGV
2017/2026; GGHV; Orevkov and Domrina; Makar-Limanov; Lee--Li;
Abhyankar--Assi; Nguyen Van Chau) and corrects three misattributions in
earlier notes: gcd<=8 and prime gcd are Nagata/Abhyankar, not
Appelgate--Onishi; Crelle 340 is by Moh alone; Nakai--Baba's statement is
prime, 4, or larger degree 2p. In chart parameters, with d=gcd(p,q), GGV's
standard corner is A0=(alpha*d,beta*d) and B=gcd(N,M)=(alpha+beta)*d with
B>=16, B=16 or B>20, B neither p nor 2p, alpha*d>=4,
beta*d<=alpha*d*(alpha*d-1), d>=3; max(N,M)>100 (Moh), >104 (Nguyen
2025), >=125 unless {N,M}={72,108} (GGHV); mu>=5 (Orevkov, Domrina).
Consequences: the proved Delta>=2 agrees with every corner of GGV's Remark
7.14 list and is not a new exclusion (Delta>=3 would be); the proved d>=2
is weaker than GGV's d>=3; the cubic chart (1,3) is exactly GGV's B=16
corner (4,12) at d=4, whose Corollary 7.13 also fixes the opposite face
x^m*(x*y^4-lambda0)^(3m), m=p/4, so closing the cuspidal cubic strata for
all p,q would prove gcd(N,M)!=16, hence gcd(N,M)>20, beyond the published
bounds; the surviving GGHV (72,108) shape is A0=(8,28), i.e.
(alpha,beta,p,q)=(2,7,8,12) with Delta=5 and g in {1,2}, while the cubic
subcase (1,3,18,27) was discarded there; the "(75,125)" manuscript cited in
`literature-transfer-audit-20260912.md` could not be located and must not
be used as a premise or stress model. `max-branch-audit-20260913.md` audits every file on
`origin/max` at `a7a4d2e`: nothing there advances G0/G1 or the cuspidal
cubic; the a7a4d2e opposite-boundary control violates C(R,P,Q)=C(x,y) and is
repaired there by the variant P0=r^p+r*w, Q0=x-r^q, which keeps ring
membership, bidegrees, the finite-Q polar branch and the field identity while
remaining non-Keller. These are route/handoff records, not status.

`check_finite_magnus_transverse_packet.py` supplies reusable
`extract_root_coefficients`; its output is initially rational-function data.
Verify constantness and source compatibility rather than assuming them.
Reserve P0/P1 for a new proof mechanism, not routine coefficient expansion.

## Dead ends, checks, and integration

Hard refutations remain: integrality implies transverse regularity;
first/second derivative regularity implies order stability; automatic use of
Seidenberg across a larger algebraic field; order discriminant equals
normalized branch support. The literal finite packet bypasses the old
arbitrary-completion and unknown-cover setup queues without retracting their
hostile controls. Fixed-row recursion, endpoint positive-part mode lattices,
conductor-only bookkeeping and fixed (72,108) case accumulation remain parked.

The boundary-normalization route remains an independent OPEN fallback needing
a new invariant on the fixed original map. The inversion suffix and
one-generator discriminant theorem remain consumers, not supplied producers.

Run the directly relevant checkers. The new root-trace checker is independent
of the older timing/factor calculations; run their checkers when changing
those historical claims or their shared transport. The finite-packet
self-audit has its recorded 8 canonical-window,
162 source/chart and 13,158 derivative checks; none is independent review.

Follow the low-churn gate in AGENTS.md: reconcile current main, inspect the
whole mathematical diff, validate changed YAML/code, update authoritative
state once, and commit/push the coherent wave. Work on chris, reconcile
latest main, and promote independently reviewed useful advances to main.
Do not update, merge or push max under the user's current branch instruction.
Do not recreate a
generic executable game or parallel status dashboard.
