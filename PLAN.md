# JC2 dashboard

Unrestricted JC2 over C is **OPEN**. No polynomial plane Keller counterexample
has been produced or verified here. Presence of a note is not a promotion.
This is the sole live dashboard. History remains in git and the route ledger.

RF branch snapshot: main f3942564268e5ae9ccc11baa086b6633432819c6 is a merge
parent; the live C0 execution packet at 9f9f0ba34bd31e0245e363965366ad1e9b75ccc1
was read separately in full. This worker writes only its assigned RF branch. Its new
proofs below are AUTHOR-PROOF pending independent review and controller gate.

## Orientation and terminal contract

Read AGENTS.md, docs/route-ledger.md, docs/literature.md,
docs/literature-statements.yaml and docs/proof-graph.yaml. The exact target is
in docs/target.md. The controller's proposed mechanisms and their provenance
are in docs/critical-review-20260917.md.

For every P,Q in C[x,y] with J(P,Q)=kappa!=0, construct polynomials A,B with

    A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,

or give an exact characteristic-zero polynomial Keller counterexample with a
rigorous noninvertibility certificate. Neither has been obtained.

## Established interfaces, retaining review scope

| Result | Scope | Status |
|---|---|---|
| U5/C0 reduction | A minimal hypothetical nonautomorphism admits the full native RNS form | INDEPENDENT-PASS |
| R17 all-row recurrence and endpoint | Arbitrary coprime r,s; full native-to-corrected identity, not a finite-prefix extrapolation | INDEPENDENT-PASS |
| Half-divisibility and two-edge classifier | a^r divides p1^2; both endpoints force a monomial short edge | INDEPENDENT-PASS |
| Shared signed face | Native first forms H_E^r,H_E^s; the perfect-power principle is classical | INDEPENDENT-PASS |
| Normal-cofactor rigidity | Simultaneous stripping of two proper powers does not preserve Keller | INDEPENDENT-PASS |
| Conductor/collision identities | Cnd(B,A)=H A and an actual divided-difference resultant in the stated monic frame | INDEPENDENT-PASS |
| Slope-one sector | Complete original polynomial wedge exclusion, all multiplicities | INDEPENDENT-PASS |
| U1/U2 and MC | Quadratic/cubic classifications and repeated-block family theorems at their literal scopes | AUTHOR-PROOF |
| Degree one to four identities | Exact polynomial inverse assembly given the missing degree-one input | CONDITIONAL |
| RF native staircase | a^(r-i) divides p_i for i<r and a^(s-j) divides q_j for j<s, all multiplicities | AUTHOR-PROOF |
| RF/C0 irreducible-fibre polar removal | If every P-c is irreducible, delta^{-1}(C[x,y])=C[x,y]+C(P) inside C(x,y), delta=J(P,-) | AUTHOR-PROOF |
| Entire rational descent obstruction | delta^{-1}(A)/(A+ker(delta on K)) is exactly the C[P]-torsion of A/delta(A) | AUTHOR-PROOF |
| High-channel target freedom | For s-1=rk, Q+cP^k changes E_(s-1) by exactly c and preserves J and native caps | AUTHOR-PROOF |

The new RF proofs and exact controls are in
`research/r17/repeated-face-global-closer/reconstruction-20260917/`.
They do not promote the inherited graph. Its proposed interface changes are
spelled out in that packet's terminal-composition audit for controller review.

## Primary native problem

Retain the reviewed RNS equation in the ORIGINAL polynomial plane:

    H=x^u*y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1, beta,kappa!=0,
    P=H^r+U, Q=beta*H^s+V,
    H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa.

U,V range over the closed rectangles minus only their northeast corners.
Axes, edge terms, zero strata and the full mixed bracket are indispensable.
Excluding every such solution closes the reviewed minimal-counterexample
route; one full solution is a nondivisible-degree counterexample.

Retain the R18/R19 imported numerical constraints and their exact literature
status: g=u+v>=16, composite, g!=2p, and max(r,s)g>=125 except (72,108).
The source-to-native translation and quantifier boundaries are in the
literature-constraints packet. The corner target lists are not used as extra
proved constraints. The small CAS corpus is an exact oracle, not a search of
the surviving counterexample territory.

The repeated first face is forced by the coupled leading equation, not an
independent additional exclusion. This does NOT prove that every possible
monotone invariant is impossible. A legal move and its actual decrease would
still have to be established.

## Current production obligations

The latest main ranks E_(s-1), the A<B residue coefficient, actual axis
branches, repeated-face limit degrees, and Kaliman compatibility. This branch
keeps those questions, with the following demonstrated scope corrections.

1. **High channel modulo its actual target freedom.** In the monic
   approximate-root frame, the desired degree gap means E_(s-1) is independent
   of y, not necessarily zero. For s-1=rk, the legal target operation
   Q -> Q+cP^k changes E_(s-1) by c exactly and preserves the native RNS caps.
   After C0's scalar Faber adapter, a remaining complex scalar in this resonant
   channel can be normalized away. The next substantive question is the
   nonconstant/high-channel obstruction, not the freely adjustable scalar.
   Neither raw vanishing nor the degree gap alone supplies a legal descent.
   Note 08 proves the target-shear law and records its non-existence boundary.

2. **Native reconstruction, not separate divisibility.** For the reviewed
   edge expansion, the new staircase makes h1 polynomial in h=p^(1/r).
   With p1=a^(r-1)b1 and p2=a^(r-2)c2 the first coupled class is

       [c2-(r-1)b1^2/(2r)] in C[y]/(a),
       h2=[c2-(r-1)b1^2/(2r)]/(r*a).

   Full multiplicities are retained. The new exact prefix control has
   J=189*x^2/128: all rows through su vanish, but h2=3/(4y) has a pole.
   It is not Keller and also fails source-line. It disproves only the prefix
   implication, not an all-row theorem. The next producer must use later
   native equations, both edges, and the nonzero endpoint.

3. **Higher-slope native lattice.** Slope one is already closed. For
   x=t^A X,y=t^-B, D=Bv-Au>0, a p coefficient t^k X^ell is native only when

       0<=ell<=ru, 0<=(rD+Aell-k)/B<=rv,
       k>=0, k == rD+Aell (mod B),

   with the corresponding s-version for q. The endpoint is
   D C W'+(A-B)C'W=-(B*kappa/r)C. Neither the slope-one affine W formula nor
   its support wedge is universal. The target is incompatibility of JOINT
   membership: at least one component must fail, not both separately.

4. **Irreducible-fibre route.** Kaliman allows a separate frame with every
   P-c irreducible. Compatibility with degree-minimal RNS is still OPEN.
   RF now proves removal of all original affine poles of a rational primitive
   modulo C(P), and finite algebraic primitives descend by trace first.
   This does not make an infinite formal primitive algebraic, does not prove
   invertibility of an already-given polynomial mate, and does not make the
   quotient A/J(P,A) finitely generated. It proves torsion-freeness only.
   C0 independently derived the same descent theorem. Its fibre-torsion
   sequence and RF's full quotient isomorphism now identify the entire finite
   rational-descent obstruction; this is overlapping work, not two novelty
   claims. The remaining generic class is not removed.

5. **Approximate-root audit.** The classical monic-root bound is in the
   chosen monic variable, not ordinary total degree; native RNS is not monic
   in that variable. Even granting both hoped-for total-degree upper bounds,
   the proposed rigidity squeeze has gap (s-1)g-2>=0 and gives no numerical
   contradiction. Retain approximate-root reconstruction, but do not call
   this bare interval a terminating descent. A separate compatibility theorem
   or a new decreasing operation remains required.

6. **Actual nonproper geometry.** Keep the new Chau/Jelonek/BCW inputs at
   their literal scope. The native RNS top gives two set-theoretic points at
   infinity, not a normalized-branch count. A repeated-face limit curve and
   its parametrization degrees must actually be constructed before any
   no-graph or pole-branch consumer applies. C0's weighted native functional
   Lambda_gamma(h(P)F) can detect a steep-branch obstruction missed by the
   unweighted residue; the supplied calibration was independently replayed.
   A universal nonzero witness is not produced. Corrected endpoint values are
   not automatically original affine polar coefficients.

These are distinct candidate production arrows, not already proved equivalent
intermediate statements. Conductor-unit and finite-generation criteria remain
consumers; neither follows from the RF staircase or torsion-freeness.

## Standing falsifiers and secondary lanes

Retain the rational exact-bracket control C=x(1+xy), Z=y/(1+xy),
P=C^r,Q=C^s+Z/(rC^(r-1)), with its genuine poles. Retain the polynomial-Q
control H=y^2(xy-alpha),P=H^2+1/y,Q=H^3+(3/2)y(xy-alpha),J=3/2:
a corrected pole need not be a pole of Q. Each proposed closing implication
must distinguish its actual missing polynomial hypothesis.

The RF normalization control P_N=x+x^2y+y^N (N even>=4), Q=y has all first
fibres irreducible, but inverse target subtraction restores a reducible fibre.
Its J=1+2xy is NOT Keller: it refutes unqualified preservation, not a
Keller-specific bridge. The monic-root total-degree control likewise has no
asserted Keller mate. No area is blacklisted by an unguarded inference.

Keep arbitrary-rank last-row, P1/P2 and conductor work at their exact sector or
interface scope. U4 and Poisson share an unproved positive-divisibility target;
equivalence alone neither proves it nor proves the research route futile.
Do not reopen legacy H9/H10 without a genuinely new native producer.
CAS should compare full syzygy spaces or a proved construction, not infer
nonexistence of a universal mechanism from chosen support-dependent duals.

## Evidence and integration

Controller status retained from the imported main, not a new worker report:
Owner: chris (controller).
Status (chris, 17 Sep 21:00): literature ingested and cited, slope-one sector
closed, orphaned gate entries retired, worktrees and dead branches removed; the
ranking below is rewritten to match what the reading actually established.


The RF checker executed 321 exact assertions with an independent monomial
Jacobian oracle, plus 97 cross-branch selector, torsion, weighted-moment and
actual-Keller inverse checks, and 101 high-channel target-shear checks. The
supplied earlier RF archive was separately replayed: 733 assertions. These are regression checks, not independent proof reviews.
The new written proofs are AUTHOR-PROOF; no terminal claim is promoted.

Shell Git still fails DNS. The authorized connector committed and reconciled
only RF, preserving the current main as a merge parent. No full repository
fast gate, graph freeze, proof-map build, Lean build or independent review was
executed here. The inherited main gate report is not this worker's run.
Controller integration must review the new theorem scopes, attach their graph
nodes/checker, run the complete gate and freeze the reviewed packet. Main and
sibling refs remain untouched by this worker.
