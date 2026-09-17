# JC2 endgame dashboard — R16 consolidated

Updated 17 September 2026 after history-preserving integration of all fetched worker packets through R16. The unrestricted two-dimensional Jacobian Conjecture over C is **OPEN**. No exact polynomial plane Keller counterexample has been produced. Presence on `main` preserves provenance and does not promote AUTHOR-PROOF claims beyond their reviewed scope.

## Terminal target

For every `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, prove that `(P,Q)` is a polynomial automorphism and construct polynomial `A(U,V),B(U,V)` with

    A(P,Q)=x,  B(P,Q)=y,
    P(A,B)=U,  Q(A,B)=V.

The alternative terminal outcome is an explicit characteristic-zero polynomial Keller pair with an independently verified collision or generic degree greater than one.

## Integrated provenance

`main` now materializes the complete reviewed R14/R15 packets, the R16 producer and referee packets, the one-shot continuations, and the exact cluster archives. Exact heads and scope are recorded in the packet notes and the compact dependency graph is `docs/proof-graph.yaml`. The conflicting X1 branches remain distinguishable in their separate theory and compute directories. Chat-only results that could not push are preserved in `r15/chat-recovery/README.md`.

## Primary positive frontier

### U1 quadratic theorem — AUTHOR-PROOF, independent review pending

For `P=A(x)y^2+B(x)y+C(x)` with a polynomial mate and constant nonzero Jacobian, U1 proves

    A=a in C*,
    B^2-4aC=alpha*x+beta, alpha in C*,

classifies every mate and supplies all four polynomial inverse identities. There is no degree bound on the mate.

### U2 complete cubic theorem — AUTHOR-PROOF, independent review pending

For every `P=A(x)y^3+B(x)y^2+C(x)y+D(x)` having a polynomial Keller mate, U2 proves that the leading coefficient is constant and combines this with its monic cubic analysis to classify **all degree_y(P)=3 Keller pairs as polynomial automorphisms**, with unrestricted mate degree.

U2 also gives the necessary falsifier `P=x+y^d,Q=y`: a polynomial primitive can coexist with a ramified generic `x`-projection. Therefore the unrestricted theorem cannot be “ramification is impossible” or “deg_y>1 is impossible.”

### Active target — ARBITRARY_DEGREE_LAST_ROW

Generalize the rank-3 original-field connection / trace-dual denominator removal / highest-`p` last-row termination to arbitrary rank, or produce a legal polynomial source-coordinate move that strictly decreases an invariant complexity and terminates in the proved rank <=3 sectors.

Higher-rank issues already isolated by U2:

- multiple repeated branch clusters;
- trace-dual pole bounds may not remove every coefficient denominator by the cubic proof;
- more highest-`p` channels;
- `deg_y` itself is not coordinate invariant.

If this produces original degree one, the independently audited degree-one -> four-inverse consumer closes the theorem.

## Original-source residue / boundary support

R15-P1 proves the individual-place residue image and a finite-`P` boundary-pole contradiction at its exact scope. Its higher-moment recurrences produce unbounded pole ladders, so “finitely many punctures => finite Brieskorn/coherence” is invalid. The earlier unpushed P1 chat packet is preserved in `r15/chat-recovery/`; it contains a restricted module decomposition/non-finite-generation control and explicit same-target-value puncture selectors, not an unrestricted theorem.

R15-P2 gives the simultaneous original-source divisor/puncture dictionary and exact exit balances. C0 independently passed the contracted-positive-exit refinement under its explicit finite-image antecedents. P2's unbounded forced-minimal family shows that minimality, source-tree, frame and Camacho-Sad data alone cannot give the missing universal lower self-intersection bound. The surviving geometric target is elimination of contracted positive attachments in the genuine finite-image case, preferably driven by the higher-rank generic-fibre obstruction rather than another broad boundary campaign.

## Direct counterexample frontier — Poisson/Danielewski producer

For even `n`, R14-X2 constructs

    B_n=C[q,w,r]/(q^n r-w(w-1))

and an exact polynomial decoder such that one `{F,G}=1` yields native polynomial `P=F(phi_n)/n,Q=G(phi_n)`, `J=1`, and the collision `(1,0)!=(-1,-2)`. No bracket-one pair has been found.

R15-X1/HC2/U1 now exclude, without mate-degree bounds where stated: fixed `q/r`, one-sided weights, weighted-homogeneous coordinates, broad affine-`r`, monomial-`r`, separated-potential and Poisson-shear families, HC2's independently reviewed `F=a r^m+q^k` family, every LND Hamiltonian pencil direction, every chart-degree <=2 first coordinate, and a genuine constant-`wr` cubic family with no rational mate. Any surviving pair is genuinely two-sided/high-chart-degree and outside all known critical/dual/shear families.

The X1-ERT archive contains exact finite-support and fixed-F certificates through cap 16 at `n=2,4,6`. Cap 20 was launched but no interpreted result was committed; it is not evidence.

## R16-U4 weighted Jung — worker packet, review pending

Owner: R16-U4, `worker/r16-u4-weighted-jung-20260916` only.
Status (R16-U4, 16 Sep): completed scoped lower-end proofs and exact controls; positive-end JD and arbitrary-plane transfer remain OPEN. No terminal success is claimed.

For an actual B_2 pair with negative depths a,c, the full fixed-F coefficient equation forces exactness of `dw/zeta`, `zeta^a=F_{-a}(w)`. The rational reciprocal obstruction then proves `gcd(a,c)>1`; legal bottom subtraction excludes every coordinate of negative depth one or prime, with arbitrary positive support and unrestricted mate degree. Both surviving depths are composite and at least four. The first remaining unequal pair is (4,6), not an existence assertion.

For common bottom root R and g=gcd(a,c), the necessary certificate is `g R A'-R' A=g R` with A polynomial. Explicit regular (4,6) endpoint data pass this certificate on normalized root curves of arbitrarily large genus. Their bracket is zero, not one, and no intervening-row completion is supplied.

Conditional top descent is fully explicit: JD on B_2 would decrease the fixed positive integer `maxwt(F)+maxwt(G)` after each legal target subtraction. No weight change is needed. Thus universal JD on this surface is equivalent to absence of bracket-one pairs, but neither assertion is proved. The corresponding necessary exact-differential invariant transfers to arbitrary plane pairs; the forced two-root regularity does not. An identity-map divisorial control refutes a transfer based only on leading powers and a regular canonical form.

Packet: `research/r16-u4-weighted-jung-20260916/`, notes 00-03. The exact checker passed 280 recorded checks; executed SHA256 `94d5196304340dd7c2a82a95369da0e7ad5fa9f024589ddc4853c3334bd9f039`. These checks supplement the written all-degree arguments. Independent review, the complete repository gate, proof-map build and integration freeze were not run in this worker environment and remain controller obligations; no Gate-F promotion is made.

## R16-U5/C0 rectangular residual frontier

R16-U5's positive-cancellation reduction is now independently reviewed by R16-C0 at the stated scope. For a nontriangular, nondivisible minimal hypothetical Keller pair, all positive Newton faces glue to one polynomial boundary root. The exact full defect is retained, rather than replacing it by a leading-form calculation:

    J(P,Q) = H^(r-1) J(H, rV - beta*s*H^(s-r)U) + J(U,V).

The radial first coefficient forces the ordinary leading form to have at most two distinct linear factors, with unequal multiplicities in the two-factor case. Every guarded nonmonomial unequal positive face has an explicit legal source shear lowering both ordinary degrees. Thus the remaining exact target is the rectangular original-plane equation

    H=x^u*y^v, u,v>0, u!=v, r,s>1 coprime,
    P=H^r+U, Q=beta*H^s+V,

    H^(r-1) J(H, rV-beta*s*H^(s-r)U) + J(U,V) = kappa,

with U,V in their closed integer rectangles minus only the northeast corners; all edge and axis terms remain. Here `1<r<s`, `gcd(r,s)=1` and `beta,kappa!=0`. This RNS equation is OPEN: proving it has no polynomial solutions closes the positive route, while one solution gives a genuine nondivisible-degree JC2 counterexample. The nonlinear mixed bracket and all rectangular support conditions are part of the target.

R16-C0 also independently passed the square-free marked-ramification `(2,3)` theorem: for `B_T=C[q,w,r]/(q^2r-T(w))`, a constant-bracket pair of maximal weights `(2,3)` forces `deg(T)<=2`. The original two-root surface survives this theorem and remains open.

The next work is RNS itself, not generic positive-weight agent expansion: exact coefficient/Newton recurrences; Minkowski extreme-monomial contradictions; Hamiltonian-image and quotient-ring arguments modulo `H^(r-1)`; minimal parameter experiments such as `(u,v;r,s)=(1,2;2,3)` for identity discovery; and direct exact counterexample search inside RNS. Finite computations remain discovery or fixed-system certificates only.

## Review status

R14-C0 independently reviewed the guarded R14-P1 classes, R14-P2 original-source puncture interface, X2 sufficient decoder, bounded X1 certificates and the original-degree-one/four-inverse consumer. Its sparse-source arbitrary-`Q` theorem remains AUTHOR-PROOF.

R15-C0 independently passed at least HC2's mixed-binomial theorem, X1's enlarged finite-support Pluecker obstruction for `n=2,4,6`, and P2's contracted-positive-exit refinement. C0 ended before the strongest late U1/U2 results; those remain AUTHOR-PROOF pending hostile review.

R16-C0 independently passed the U5 positive-fan gluing, exact nonlinear defect, leading-line restriction, guarded source-shear reduction and the resulting RNS formulation. These are scoped structural reductions, not a proof of RNS. There is no remote `R5` ref; the promising branch referred to here is recorded as R16-U5.

## Legacy H9/H10 route

The complete marked H6/U1 -> H9 -> H10 route remains an available fallback and is not declared false. It is no longer the sole dashboard path. R13-R15 controls rule out contact-only, finite-row, scalar-different, automatic polynomial-descent and finite-jet arguments as standalone closers. Do not reopen generic H9/H10 saturation without a new producer from the current original-source/Poisson frontiers.

## Exact next work

Owner: chris (controller), review and integration of returned worker packets.
Status (chris, 17 Sep 07:38): audit the U5/C0 RNS reduction, replay its exact controls, and prepare the complete coefficient-system packet and ranked terminal strategy; expected end: after independent coefficient checks and the preparation gate.

Owner: R17-RNS, `worker/r17-rns-terminal-solver-20260917`.
Status (R17-RNS, 17 Sep 08:52): resumed toward the terminal target and reconciled controller status b895864b; adjacent R17 packets do not supply closure. Next step: complete native top-edge/first-row elimination, retaining every root-multiplicity kernel and testing its U2 divisibility consequence. Union Alpha owns the separate sparse-support CAS campaign below. The reviewed sparse exclusion and six cluster certificates remain valid at their stated scopes; full RNS remains OPEN.

R17 packet: `research/r17-rns-terminal-solver-20260917/`. The resonant identity `pi_0(E(U)*V)=0` retains the primitive kernel. A single axis strip is generically surjective even within its transverse degree caps, and `U=x,V=y` passes the entire Hamiltonian cokernel test while failing the prescribed-W equation. These are exact controls on proposed closing mechanisms. Notes 02/05 exclude sparse components by native critical points, signed weights, explicit denominator removal and the literal U2 source-line lemma. The three-term proof retains a noncritical repeated-factor exception and all zero strata; no universal exclusion is inferred from finite computations.

Owner: chris / Union Alpha, `worker/r17-rns-cas-union-20260917`, exact sparse-support CAS campaign.
Status (chris / Union Alpha, 17 Sep 08:45): enumerate all three-lower-term support pairs for (u,v;r,s)=(1,2;2,3), retain edge/axis terms and coefficient saturation, then certify survivors with independent exact CAS; inspect acluster/scluster and submit bounded useful follow-ups. Finite support results are not unrestricted RNS.
Status (chris / Union Alpha, 17 Sep 09:55): four-term campaign complete and clean-checkout verified: tiers a(2,3;2,3)+b(1,2;2,3)+c(3,2;2,3) = 985 families, every one EXACT all-c,d no-mate on the complete Q rectangle (465+55+465, zero timeouts/strata); per-point ground-truth solves and positive control pass; evidence incl. raw transcripts on worker/r17-rns-cas-union-20260917. Open: >=5-lower-term supports, 4-term without {x,y}, other (u,v;r,s), unrestricted mate degree.
Status (chris / Union Alpha, 17 Sep 10:13): five-lower-term campaign complete: all 20 C(6,3) triples on H=x^4*y^6+x+y at (2,3;2,3) exclude the full Q rectangle for ALL complex (c,d,e) via polynomial duals over Q[c,d,e], independently replayed; 985 four-term families reconciled (aggregate 9068812f). Next: five-term at other parameter points, six-term, and mechanism extraction from 985+20 duals. Finite support results are not unrestricted RNS.
Status (chris / Union Alpha, 17 Sep 10:32): exhaustive replay artifact done: all 1005 committed certificates (985 four-term + 20 five-term) re-verified case-by-case through independent native differentiation (66k+ columns, 28k dual rows), verification-all.json committed. Six-parameter pool system (subsumes 63 subsets) running on both clusters, 8h/120G caps. No counterexample found anywhere in these classes.

1. Attack RNS under its literal rectangular support for arbitrary `u,v,r,s`: exact Newton/initial-form recurrence and quotient-ring analysis.
2. Run minimal RNS exact systems, especially `(1,2;2,3)`, only to discover an identity or a liftable characteristic-zero component; verify every candidate in the original plane.
3. Continue the arbitrary-rank last-row route in parallel, using RNS as the preferred degree-divisibility handoff rather than reopening generic H9/H10 saturation.
4. Continue Poisson search only in genuinely two-sided/chart-degree >=3 survivor classes; any found pair goes immediately through the native J=1/collision validator.
5. Use P1/P2 only to interpret a concrete higher-rank obstruction placewise and eliminate contracted finite-image exits. Formalization consumes only independently reviewed statements at their exact scope.

## Promotion policy

Keep `PROVED-HERE`, `INDEPENDENT-PASS`, `AUTHOR-PROOF`, `EXACT-COMPUTATION`, `CONDITIONAL`, `NEGATIVE-CONTROL/REFUTED`, and `OPEN` separate. No completion percentage is maintained. The terminal theorem remains OPEN.

## R16-D1 worker checkpoint — finite different / stable lattice

Branch: `worker/r16-d1-stable-lattice-different-20260916`. Owner: GPT-6 Astra Pro. Status: completed local-falsifier deliverable; unrestricted terminal target OPEN. All new mathematics is AUTHOR-PROOF / NEGATIVE-CONTROL pending independent review.

The exact proposed local implication is false: at `Q-a=t^e`, the trace-dual lattice is `(e*t^(e-1))^-1 O`, but `O^vee*dQ=O*dt`. Its strict enlargement therefore produces no differential principal part. The packet realizes every `e>=2` in the ORIGINAL field with `P=x+x^(e+1)y`, `q0=1/(e*x^e)`, the actual generic source `C(P)[t,t^-1]`, and `J(P,q0)=1`. It explicitly retains `q0 notin C[x,y]`. The two components of `P=0` prohibit every rational-constant correction from becoming polynomial; the native class `[1]` has exact annihilator `(P^e)`.

Files: `research/general-pq-carry-20260911/r16/d1-stable-lattice-different/01-trace-dual-principal-part-falsifier.md`, `02-original-field-and-vertical-divisor-control.md`, and `03-conditional-endgame-and-provenance.md`. Final local checker: 4413 exact assertions PASS; script hash and categories in `verification.json`. The four-inverse consumer is included with universal lattice stability explicitly unproved. No full repository gate, upstream replay, Lean build or independent review was run. Main/sibling refs and the terminal proof graph are untouched. The missing implication remains original polynomial-frame/global regularity -> finite-Q integral-lattice stability, not an additional local residue identity.
