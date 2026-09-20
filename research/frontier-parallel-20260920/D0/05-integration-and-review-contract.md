# D0 integration note and finite review contract

2026-09-20. All mathematical additions in this directory remain AUTHOR-PROOF
or explicitly conditional; independent Luna review is pending. No full JC2
proof, polynomial Keller counterexample, CAS receipt, gate pass, or Lean
receipt is claimed. This note proposes shared-record changes without editing
any shared dashboard or another lane's files.

## 1. Actual commits and frozen packets

All paths below are relative to research/frontier-parallel-20260920/D0/.

| File | Actual author commit | Main result |
|---|---|---|
| 01-two-layer-critical-algebra.md | 76bd9de6aee4be9c1b97cc2e342a0fe964fc8a8d | Exact mixed-two-layer critical algebra, length (a+b)(s-1), with native lifts. |
| 02-balanced-three-layer-no-mate.md | 42f6235bce4fc6b8fb67df10d618f833f824d8d1 | No polynomial B_n mate for q^(-a)H+C+q^bK at any degrees; modular critical subfamily gives arbitrary-native-mate exclusions. |
| 03-rational-time-and-asymmetric-repair.md | 87802390459787e3087105f937149e2b8cb41c16 | All-n rational-time extension of U4; exact critical-free controls; asymmetric construction defeated and reflection-odd repair reduced to full equations. |
| 04-maximal-native-ring-and-pseudoplane-lift.md | d85694ce68e8649e67ae85e03ad798e7518a4db4 | Exact maximal native coefficient ring R_n and enlarged collision decoder; published pseudo-plane lift fails at an unavoidable pole. |

Each of those writes succeeded through the GitHub connector and was fetched
remotely at its returned commit. No force push, shared-file rewrite, or local
working-tree claim is involved.

## 2. What is actually removed or narrowed

POISSON_BRACKET_ONE remains OPEN. At author-proof scope, D0/02 removes its
ENTIRE balanced-three-layer construction family

    q^(-a)H(w)+C(w)+q^b K(w),
    n>=2, a,b>=1, T^ceil(a/n)|H, H*K!=0,

with arbitrary mate degree and arbitrary polynomial profiles. Consequently a
coordinate of a hypothetical B_n bracket-one pair, and every nonzero
constant linear combination of its coordinates, must have at least two
strictly positive or at least two strictly negative weight layers. This is
not a count of individual monomials. Two negative plus one positive layer
is not excluded by that statement.

D0/01 and D0/02's modular eliminant additionally produce critical points in
the original plane for their specified subfamilies. These stronger native
conclusions are proved by exact lifts, not by assuming every native mate
belongs to B_n. Polynomial field traces need not be regular; the countercontrol
Tr(y)/n=-r/(w-1) is retained.

U4_NEGATIVE_END_EXACTNESS is not promoted or overwritten. D0/03 explicitly
credits its existing n=2 argument and proposes a checked extension to all n
and rational mates. The polynomial endpoint identity is

    a H A'-(n-1)H'A=aH,

with all original higher coefficients retained. Exactness is necessary, not
sufficient. Composite-depth/all-genus U4 controls remain alive.

POISSON_COUNTEREXAMPLE remains OPEN. D0/04 supplies a larger CONDITIONAL
producer, not a counterexample. The new source-exact ring is

    R_n=C[x,y] intersect C(q,D^n)
       =C[u,q,r]/(q^n-u-u^2r),  u=x^n.

It is strictly larger than B_n. A bracket-one pair in this ring would decode
to original polynomial P,Q with an exact n-fold collision; no such pair is
supplied. The old B_n parent remains a sufficient smaller producer.

No A0, B0, C0, E-GENERIC, or E-SPECIAL red parent is removed. No theorem in
this packet asserts that every possible plane Keller source factors through
either surface ring.

## 3. Proposed proof-graph and route-ledger additions

Add only after fresh review, with scope preserved:

- D0_TWO_LAYER_CRITICAL_ALGEBRA: author theorem, explicit regular-mate and
  native critical-point exclusions. Retain repeated-root multiplicities.
- D0_BALANCED_THREE_LAYER_NO_MATE: author theorem, depends on the reconstructed
  halfspace/end-descent lemmas and literal source jets; narrows B_n only.
- D0_RATIONAL_TIME_EXTENSION: author extension of U4, with rational-field
  trace adapter and no claim that traces preserve polynomial regularity.
- D0_MAXIMAL_NATIVE_COEFFICIENT_RING: author source-adapter equality, with
  finite normal form sum_(e<n)q^e A_e(u,r).
- D0_PSEUDOPLANE_BRACKET_ONE: OPEN new construction antecedent in R_n;
  its conditional consumer is the exact polynomial/collision certificate.

The route ledger should retire arbitrary-degree zero-weight repair of a
balanced two-layer B_n coordinate. It should also retain these exact failed
construction controls:

1. H=w^2(w-1)^6, K=w^5+2, a=4,b=3: arbitrary C(w) still gives a critical
   eliminant with at least 42 off-HK zeros counted with multiplicity.
2. q^8r^6+lambda r+mu q^b, b>=2,lambda*mu!=0: the compatible bottom and
   noncritical boundary do not prevent the exact reflection-curve critical
   equation 1024b mu q^(b+4)+512lambda q^2-1=0.
3. The pseudo-plane lift P=xD,Q=2r/D^2 has rational Jacobian 4 but a double
   pole at D=0. Every polynomial vertical shear preserves that pole; changing
   charts moves it to x=0. Clearing the denominator changes the Jacobian to
   4(2D^2-1).

## 4. First remaining construction gaps, not refinement claims

In the original surface ring, the reflection-odd repair

    F=q^8r^6+lambda r+mu q^b+sigma(2w-1)

escapes the displayed reflection-curve obstruction for sigma!=0. D0/03 gives
the exact critical equations (9) and full mate rows (10), with all
T-divisibilities. It does NOT prove any parameter choice has no critical
points, let alone a finite polynomial mate. Checking excluded shear orbits
remains necessary before classifying this as a new surviving family.

In the enlarged R_n ring, the missing object is a pair of finite normal forms
with full bracket kappa!=0 under

    {u,q}=u^2, {u,r}=n q^(n-1), {q,r}=1+2ur.

The extra generator u is a proved native polynomial, not a free auxiliary
variable. The published non-proper surface endomorphisms do not supply this
pair: their plane-chart lift has the explicit pole above. A new mechanism
must remove that pole without changing the bracket or must construct a pair
in R_n directly. This is still discovery work, not a promised easy completion.

## 5. Finite independent review tests

These are mathematical expectations and requested tests, NOT execution
receipts.

| Test | Input and required independent conclusion |
|---|---|
| Critical algebra | Rebuild D0/01 from derivatives; cover shared/repeated roots and gcd(a,b)>1; verify native lifts and quotient length. |
| Balanced theorem | Reprove halfspace, top-weight-one descent, simple-bottom descent and both boundary-origin jets; check the a>=n-1 guard. |
| Three-layer eliminant | Derive the reduced exponent s=(a+b)/gcd(a,b); include C'=0 and W=0 strata, and separately demonstrate why modular resonances cannot be silently excluded. |
| Rational time | Reconstruct the E((t)) substitution for arbitrary rational G and smaller root-extension degree; check reciprocal two-root, simple-root, and rational-mate controls. |
| New native ring | Prove the exact intersection using x-exponent residue classes; verify all-n brackets and collision; test u at D=0 via x^n and retain the enlarged positive weight lattice. |
| Published lift | Check both target charts, J=4, the D=0 valuation and every polynomial vertical shear; verify that multiplying the denominator gives the nonconstant Jacobian. |

No local/free model was asked to referee these author proofs. Review and
optional CAS/Lean replay belong to the existing independent review workflow.

## 6. Literature and novelty proposal

Add a scoped reference to Dubouloz--Palka, arXiv:1701.01425v2, Theorem C,
Corollary 5.2 and Example 5.7, with variables k=n,rbar=1. Their object is
u(1+uv)=w^n and their conclusion concerns etale SELF-MAPS OF THAT SURFACE.
It is not a characteristic-zero plane Keller counterexample. The relevant
primary HTML hypotheses and explicit maps were read. D0/04 rederives the
specific map and its original-plane defect directly.

The U4 endpoint and halfspace/end-descent overlaps are acknowledged in the
proof files. Poloni's Danielewski classification was a comparison lead, not
an imported theorem. Historical novelty of these exact adapters/exclusions
has not been established; keep NOVELTY-UNRESOLVED rather than invent a claim.

## 7. Synchronization and execution record

Initial actual main was f18ef30dd71a1b213d1c99669025e546682a2992, not a stale
SHA from a prompt. Read AGENTS.md, PLAN.md, docs/target.md,
docs/agent/research-workflow.md, the actual Poisson graph/reviews/decoder,
relevant RNS controls, route ledger and literature/novelty records. The absent
old decoder author file was discovered by a directory read; its literal
substitution was reconstructed from the surviving independent review.

Further actual main reads included:

    21e80a99ec0ba216aff30c9dca84a9ad5b447c61
    076a0f07d7518979653a4f3c4bd3792e2e6ba3ce
    1cf68a48dfe6f7d2c3a504630993811192ee238e
    52a8ef04c880e50d637ef9ae34dcad4b21f93bf3
    9bb084063710bc6f58dba2f2850232ec18a80c4b
    87802390459787e3087105f937149e2b8cb41c16
    b9f8d3b956b8cb9ae30d0ece1be9a58f13678727
    4c2c34bb715d7e035bb3122b1beec1a4ed099faf

Changed paths were compared between checkpoints. The changed instructions,
PLAN and graph patch were read where relevant; the later dicritical-
terminality control 190 was read and not used as a theorem. Concurrent
A/B/C/E files were preserved, not rewritten or treated as reviewed inputs.
The last comparison before this note added only B0/04 to the preceding pin.

Execution limits: this was a connector-based mathematical session, not a
local checkout/build. No CAS, numerical solver, repository gate, Lean build,
or independent review ran. Symbolic identities and lengths are written
proofs, not fabricated computational receipts. The final response will report
the actual final live SHA after another refresh; it is intentionally not
predicted inside this file.
