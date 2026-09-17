# R16 independent checkpoint 03: proof DAG and falsifier registry

Date: 2026-09-16. This is an additive mathematical review, not a replacement
for earlier C0 review-02.md or a main-branch promotion. Labels below apply
to exactly the named assertions. Independently checked means this execution
reconstructed the mathematics; it does not mean external journal refereeing
or a Lean/kernel check.

## Remote snapshot and inspected mathematical versions

The following snapshot was fetched before this checkpoint's publications.
Heads can advance concurrently. A fetched head is not a claim that every
file at that head was read or executed.

| Branch | Snapshot SHA |
|---|---|
| main | 9da00616268507be84b6c548bdf1ef222c43dde5 |
| r16-c0 | d2122c66192b08a7f7d88f2eaaa927e2f36f0a11 |
| r16-g1 | 908d3567363fadc37e9be13c14e543e670de2ed4 |
| r16-d1 | 5b7b9fd751bc5ed1e337c76055edc844dc4a9b17 |
| r16-p3 | f3e71f95fe54acf27819e0e3b28585dfc9275492 |
| r16-u3 | e7eb4cdb0dbf55b4b3d97c112f8ac70c8888a803 |
| r16-u4 | 1ebfd33a349ff72424da97fc1e1c649aa0a4978b |
| r16-x3 | afd41f02a629375e468125df7761e73b6d20ce49 |
| r16-hc3 | 03de20aa45f0318fdb711f45db23f8377d23c103 |
| R15-U2 | 041f533d5d13027f2395a35e04ce250125de9e8d |
| boundary/cokernel | 22d4f70d076d5e85e0618c957a982adfb118cffd |
| Pluecker/Newton | 7574fda5ad0636b89e988bd2ee53bc2959aa42d2 |

The new HC3 cross-lane handoff is 53d9a4fee3f39b298fac675f56ae61234c56ea70.
This run's additive X3 publications culminated at afd41f02a629375e468125df7761e73b6d20ce49.

Mathematical reads used here: P1 notes01-02 at b91484183ef88ad999f395a528b1a02dda18b2c6;
P2 notes01,02,05 at 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a;
X1 note05 at 777467962092a1060b9a8e94de28f9f89c12368c;
boundary continuation02 and04-arbitrary-genus-rational-controls at the tabled head;
Pluecker/Newton notes02-04 at the tabled head; X3 notes01-02 at
25d2004943666a0119e1b07016f20d12f9845b46; U4 note01 at its tabled head;
D1 note01 at 0b5156994ca94dcff8499b2c23176aecc8f378bb; G1 startup predictions
at 77df743d38165f0c477c46dfddce446df287be78; P3 note01 at
788876dc5385f3ee3c1d090cebf0c080134c450b; HC3 note02 at its tabled head;
U3 terminal record05 and earlier C0 status at their tabled heads.
No new independent pass of the entire U2 continuation, complete P1/P2
packets, or all recent producer files is claimed by this read list.

## Claim labels

| ID | Label | Exact assertion |
|---|---|---|
| NEG-COPRIME | INDEPENDENT-PASS | X3/U4: actual B2 pairs cannot have coprime negative depths; arbitrary positive tails retained. |
| NEG-PRIME | INDEPENDENT-PASS | U4: a prime negative depth, or depth1, is impossible by legal terminating target descent. |
| OUR-REPEAT | DUPLICATE | This run independently derived those same two results while X3/U4 published them; not two additional discoveries. |
| BOTTOM23 | AUTHOR-PROOF | Separate elementary two-row contraction proof, now subsumed by NEG-COPRIME. |
| HC3-45-EMPTY | INDEPENDENT-PASS | NEG-COPRIME excludes the entire HC3 bottom-(4,5) residual, without angular-degree bounds. |
| HC3-BOX | EXACT-COMPUTATION | Imported -48 coefficient certificate retains only its named bounded scope; not rerun here. |
| X3-ROOT6 | INDEPENDENT-PASS | Endpoint-degree guard and smallest root at bottom(4,6): h=c*T*(2w-1)^4. This is necessary data, not a pair. |
| X3-ROWS | OPEN | Completion of the first-root nonlinear rows and higher-root-degree cases. |
| D1-LOCAL | INDEPENDENT-PASS | Trace dual, regular differential cancellation and impossibility of a finite stable lattice when e>1. |
| PP-SHORTCUT | INVALID | Strict inverse-different enlargement does not force a nonzero principal part of f*dQ. |
| G1-CONTROL | NEGATIVE-CONTROL | Genuine original-field ramified end with polynomial P but rational nonpolynomial mate. |
| G1-JETS | NEGATIVE-CONTROL | Arbitrary finite transverse agreement with constant Jacobian does not give a global constant Jacobian. |
| P3-CONTROL | NEGATIVE-CONTROL | Selected finite-image attachment identities hold on a localized source; affine poles prevent a polynomial-plane example. |
| FE-CONSUMER | CONDITIONAL | FE gives degree1 and all four inverse identities, with finite holes removed only after denominator cancellation. |
| REPLAY | EXACT-COMPUTATION | 285 exact assertions passed; finite regressions calibrate, not replace, universal written proofs. |
| FE | OPEN | Universal finite-end unramifiedness for actual polynomial-plane Keller pairs. |
| LATTICE | OPEN | Production of a full finite delta-stable lattice at every original finite-Q place. |
| JD | OPEN | Universal positive weighted Jung divisibility. |
| COVERAGE | OPEN | Arbitrary original-plane coverage; fixed-B2 results alone do not supply it. |
| P3-EXCLUSION | OPEN | Impossibility of the attachments for actual everywhere-etale polynomial plane maps. |
| P3-EXHAUSTION | OPEN | Every hypothetical nonautomorphism supplies a selected finite-image configuration satisfying the exit antecedents. |
| PAIR | OPEN | No exact actual B2 bracket-one pair has been supplied by this execution. |

## Live implication graph

PROVED: NEG-COPRIME -> HC3-45-EMPTY.
PROVED: NEG-COPRIME + legal divisible-depth target cancellation + halfspace obstruction -> NEG-PRIME.
PROVED, scoped: NEG-PRIME + legal bottom cancellation -> nondividing composite negative depths; first possible pair (4,6).
CONDITIONAL: LATTICE + D1-LOCAL -> FE -> original degree1 -> polynomial inverse and all four identities.
CONDITIONAL: JD + fixed-surface decreasing invariant -> no B2 pair; COVERAGE remains a separate OPEN input before any JC2 conclusion.
CONDITIONAL: P3-EXCLUSION + P3-EXHAUSTION + the actual boundary dictionary -> a terminal geometric route; neither producer input is proved.
CONDITIONAL: PAIR + the checked literal decoder -> polynomial plane counterexample. PAIR is absent.

Forbidden edges: negative coprime -> positive coprime; divide actual weights
by a gcd; root field -> original coefficient field; finite support failure
-> universal inconsistency; inverse-different pole -> differential principal
part; FE -> absence of finite holes before inverse assembly; no B2 pair ->
unrestricted JC2 without coverage.

## Exact falsifier registry

1. D1: q=t^e, O=k[[t]], Ovee=(e*t^(e-1))^-1 O. For e>1,
   delta(t) is not integral but delta(t)*dq=dt. All Ovee*dq=O*dt,
   not just its total residue, is regular. The local shortcut is false.
2. G1: P=x+x^(e+1)y, q0=1/(e*x^e), J(P,q0)=1. On P=p,
   x=t^-1, y=p*t^(e+1)-t^e, q0=t^e/e. Here t is a true original-field
   uniformizer. The missing hypothesis is q0 in C[x,y]. Along the two
   components x=0 and 1+x^e y=0 of P=0, a correction h(P) needed to cancel
   the first pole necessarily creates a pole on the other component.
3. G1 jets: H=(1+x^e y)^e/e has J(P,H)=P^e. Multiplying H by the degree-N
   Taylor polynomial of p^-e at p=1 gives polynomial Q_N with
   J(P,Q_N)=1 modulo (P-1)^(N+1), while P=1 keeps end index e.
   This is not a globally constant Jacobian.
4. Noncoprime root field: z^2=T gives d((2w-1)/z)=-dw/(2Tz).
   The rational reciprocal lemma cannot be extended to algebraic primitives.
5. P3: P=u+w^3-3w-1, Q=uw+3w^4/4-3w^2/2,
   x=u, y=u^-1+uw. The rational original-plane Jacobian is exactly1,
   and the selected finite-image multiplicity/exit equations hold. But
   P and Q have affine x=0 poles of orders6 and8, respectively. This
   is neither a plane Keller map nor a refutation of P3-EXCLUSION.

## Sources, replay and limits

The native decoder was differentiated independently. Chau's Theorem4 in
arXiv:0711.3894v1 was checked in the primary PDF text AND image of page2;
it excludes an affine-line component of a polynomial map's nonproper set
when the Jacobian is nowhere zero. Its actual escaping-plane hypotheses
were checked for the two X3 endpoint lines. Stacks tags0C1B and0366 support
the fully expanded conditional consumer in finite-end-consumer.md.

check_cross_lane.py passed 285 exact assertions. The complete P3
13-component intersection matrix was not independently replayed here;
only the indicated local map, image polynomial, selected component
identities and affine poles were checked. Earlier C0's 2,761 assertions
are its own execution, not added to this run's count. This execution's
separate counts are 57,118,285; no single universal test is inferred from
summing them. No full checkout, repository gate, Lean build, main update
or background monitoring is claimed.

OPEN
