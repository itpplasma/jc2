# JC2 dashboard

Unrestricted JC2 over C is **OPEN**. No polynomial plane Keller counterexample
has been produced or verified here. A note on any branch is not a promotion.
This is the sole live dashboard; history remains in git and the route ledger.

RF checkpoint: current main f26145a04c6c6a01f027516d86f4d667e0caffd9 is a merge
parent, including the C0 execution packet formerly at
9f9f0ba34bd31e0245e363965366ad1e9b75ccc1. All branches open at the successive
refreshes were compared. CAS, SW and C0 were integrated and retired by the
controller, not this worker. Only main and RF remain in the final collection.
New RF results below are AUTHOR-PROOF, pending independent review and gate.

## Read first and terminal target

Read AGENTS.md, docs/route-ledger.md, docs/literature.md,
docs/literature-statements.yaml and docs/proof-graph.yaml. The immutable target
is docs/target.md; the controller's proposals are in the critical-review note.
For arbitrary P,Q in C[x,y] with J(P,Q)=kappa!=0, construct polynomial A,B with

    A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,

or construct an exact characteristic-zero polynomial Keller counterexample
with a rigorous noninvertibility certificate. Neither is obtained here.

## Established interfaces and review boundaries

| Result | Exact scope | Status |
|---|---|---|
| U5/C0 RNS reduction | Minimal hypothetical nonautomorphism, legal moves, closed native rectangles | INDEPENDENT-PASS |
| All-row recurrence, half-divisibility, two-edge classifier | Arbitrary coprime r,s, exact endpoints and monomial short edge | INDEPENDENT-PASS |
| Common signed face and normal-cofactor rigidity | Original polynomial common powers; literal simultaneous stripping is not Keller descent | INDEPENDENT-PASS |
| Conductor/collision identities and slope-one sector | Their literal monic-frame/sector hypotheses only | INDEPENDENT-PASS |
| U1/U2 and MC | Quadratic/cubic and repeated-block families, not arbitrary coverage | AUTHOR-PROOF |
| C0 Faber high-band adapter | Nonstrict monic-variable gap iff scalar channels E-g<m<E vanish | AUTHOR-PROOF |
| C0/RF primitive removal | All P-c irreducible; rational primitive becomes polynomial modulo C(P) | AUTHOR-PROOF |
| RF native staircase | a^(r-i) divides p_i for i<r, and a^(s-j) divides q_j for j<s; all multiplicities | AUTHOR-PROOF |
| RF entire rational descent obstruction | delta^(-1)(A)/(A+ker(delta on K)) equals C[P]-torsion of A/delta(A) | AUTHOR-PROOF |
| RF high-channel target action | s-1=rk implies E_(s-1)(Q+cP^k)=E_(s-1)(Q)+c; J and native caps preserved | AUTHOR-PROOF |
| Four-inverse assembly | Exact consumer given a finite terminating legal sequence or original degree one | CONDITIONAL |

RF proofs, preregistrations, checks and the terminal audit are in
`research/r17/repeated-face-global-closer/reconstruction-20260917/`.
The inherited graph is retained, not independently promoted. New RF interface
nodes and gate entries remain controller integration obligations after review.

## Primary original-plane problem

Keep the complete reviewed RNS equation:

    H=x^u*y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1, beta,kappa!=0,
    P=H^r+U, Q=beta*H^s+V,
    H^(r-1) J(H,rV-beta*s*H^(s-r)U)+J(U,V)=kappa.

U,V have the CLOSED native rectangles minus only the northeast corners. Keep
all axes, edges, zero strata, homogeneous kernels and the mixed bracket.
Universal exclusion would close the reviewed minimal-counterexample route;
a full solution would be a nondivisible-degree counterexample.

Retain main's R18/R19 literature filters with their exact review boundaries:
g=u+v>=16, composite, g!=2p, and max(r,s)g>=125 except (72,108). The per-pair
composite filter is still conditional on its single-reader primary-source
check; C0 checked the translation, not the cited original proof. Heitmann's
unproved computer-produced corner list is not a universal classification.
The small CAS corpus is an oracle, not the surviving counterexample region.

## Exact next work, corrected by the executed RF tests

1. **High channels modulo legal target freedom.** Main's new E_(s-1) task
   and C0's Faber gap differ by the boundary scalar. In a monic direction
   the nonstrict gap means E_(s-1) is independent of the monic variable;
   under scalar Faber expansion it is the complex scalar c_(E-g). Zero also
   requires that boundary coefficient to vanish. For s-1=rk, Q+cP^k changes
   it freely and preserves the entire native RNS rectangle. Normalize that
   scalar, then attack the genuinely nonconstant/high channels. RF note 08
   proves the exact law; note 09 records the correction to the latest main.
   No vanishing block is yet a proved ordinary-degree descent.

2. **First coupled native reconstruction class.** The staircase gives
   polynomial h1 in h=p^(1/r), but for p1=a^(r-1)b1, p2=a^(r-2)c2,

       h2=[c2-(r-1)b1^2/(2r)]/(r*a).

   Control the numerator modulo the FULL ideal (a), retaining multiplicities
   and the moving-root term. The exact native prefix control has J=189x^2/128:
   all rows through su vanish while h2=3/(4y) has a pole. It is not Keller and
   also fails source-line. This refutes only the prefix implication. The next
   producer must use the later native rows, both edges and the nonzero endpoint.

3. **General signed-face lattice and actual branches.** For x=t^A X,y=t^-B,
   D=Bv-Au>0, a p term t^k X^ell is native only if

       0<=ell<=ru, 0<=(rD+Aell-k)/B<=rv,
       k>=0, k == rD+Aell (mod B),

   and q has the s-version. The endpoint is
   D C W'+(A-B)C'W=-(B*kappa/r)C, not always slope-one's affine W.
   Joint membership must fail for at least one component, not both separately.
   Keep main's A<B later-residue-coefficient question and the Chau branch/pole
   question: two projective points are not two normalized pole branches.
   Construct actual repeated-face limit curves before applying the degree-
   ratio/multiplicity consumer. C0's weighted native moments can see a steep
   branch missed by the unweighted residue, but no universal witness is proved.

4. **Kaliman and the remaining module obstruction.** All-irreducible fibres
   are available in a separate normalized frame, not yet simultaneously with
   minimal RNS. RF/C0 remove all finite affine poles of original rational
   primitives there. Finite algebraic primitives descend by trace first;
   infinite formal primitives are not thereby algebraic. RF note 06 identifies
   the entire rational descent obstruction with native fibre torsion. This
   does not supply a generic primitive or imply finite generation. Friedland's
   imported module criterion remains a consumer, not a consequence of being
   torsion-free. Preserve the compatibility problem and the remaining generic
   class instead of silently combining the two frames.

5. **Degree and geometry guards.** Classical approximate roots bound degree
   in the chosen monic variable, not ordinary degree. Native monicization
   changes the y-degree from rv to r(u+v). Even granting the proposed two total-
   degree upper bounds, the bare squeeze has width (s-1)g-2>=0 and no numerical
   contradiction. A legal strictly decreasing operation is still needed.
   Conductor and affine polar data need actual original-plane adapters; they
   are not already proved equivalent to the support bridge.

## Standing controls and secondary work

Retain all controls in docs/route-ledger.md and the graph. In particular the
rational exact-bracket pair and the polynomial-Q/one-pole-P control separate
corrected poles from original polynomial membership. The new normalization
control has J=1+2xy, NOT a Keller Jacobian; it only refutes unqualified target
preservation of irreducible fibres. C0's actual-Keller approximate-root control
uses root order two, not its reduced component exponent three, so its scope
must not be overstated. No finite check is extrapolated to arbitrary support.

Keep P1/P2, arbitrary-rank and conductor statements at their exact scopes.
The bounded Poisson counterexample alternative remains available in its
surviving mixed class. Do not reopen generic H9/H10. CAS should compare full
syzygy spaces or a proved uniform construction, not arbitrary selected duals.
Repeated-face self-similarity does not prove every monotone invariant impossible.

## Evidence and integration

Controller record retained verbatim from imported main:
Owner: chris (controller).
Status (chris, 17 Sep 21:00): literature ingested and cited, slope-one sector
closed, orphaned gate entries retired, worktrees and dead branches removed; the
ranking below is rewritten to match what the reading actually established.

Executed: 321 native checks, 97 cross-branch checks, 101 target-shear checks,
and a separate replay of the supplied old RF archive with 733 assertions.
Total 1252; reruns and superseded partial runs are not counted twice. These
are exact regressions, not independent mathematical reviews.

Only RF was committed and reconciled, without force. Shell Git fails DNS;
the authorized connector supplied remote refs and commits. No full repository
fast gate, freeze, proof-map build, Lean build or independent proof review was
run here. Main's inherited gate report is not this worker's execution. The
controller must review, register and gate the new scopes before promotion.
