# Proposed integration only — coordinator ownership retained

Base: `0e85fd7b132ec74ed9771440dfa1a0aec2e06f3a`. Status: NOT PUSHED / AUTHOR-PROOF.
Scope: `research/frontier-prompts-20260921/INFINITY-DEFORM/branchwise-composite-8b81fcd4-astra/` only.

## Exact proposed graph deltas

Add a candidate node, without changing any parent status:

```yaml
id: C_20260921_BRANCHWISE_COMPOSITE_SOURCE_OBSTRUCTION
status: AUTHOR-PROOF
review: PENDING_FRESH_INDEPENDENT_RECONSTRUCTION
source_scope: COMPLETE_REDUCED_IRREDUCIBLE_NONPROPER_DIVISOR
statement: >-
  For the actual monic birational parametrization p=A(H), n=dr<s=dell,
  d=gcd(n,s)>=2 and r>=2, if (H,q) is injective on complex points and
  A'(H(t))=0 implies q'(t)!=0, no polynomial Keller source of original
  field degree mu>1 has this complete reduced nonproper divisor.
proof: research/frontier-prompts-20260921/INFINITY-DEFORM/branchwise-composite-8b81fcd4-astra/proof.md
checker: research/frontier-prompts-20260921/INFINITY-DEFORM/branchwise-composite-8b81fcd4-astra/check_branchwise.py
new_unreviewed_bridges:
  - noncoprime separation/member cyclicity, reconstructed in section 2
  - explicit relative exterior/collar adapter, section 5
  - structural finite-profile exhaustion, section 7A
imported_scope:
  - C/122 abstract monic line lemma
  - C/168-170 conditional branch-product actual-action transport
  - C/126 and C/201-202 actual-source interface
parent_status_change: NONE
```

Record the exact falsifier separately: for H=t^3+1/2,
p=H^2,q=H^3+t^2/4, the full-ring separation space is span(1,p),
although the individual branch rings allow H. This refutes the universal
full-ring direction premise, not JC2. The higher control H=t^3+4,
p=H^2,q=H^5+512t^2 has full V=span(1,p,p^2). Its conductor-square repair
has degree s and is inadmissible in the fixed-degree family.

The proof supplies an explicit right-factor multiplier (section 3), not
an assertion that delta_bad<h_inf-h_R always holds. The maximality result
(7) concerns only ALL-parameter constant-delta affine polynomial families;
it must not be used against the adjacent exceptional-delta boundary route.

## Immediate handoff to adjacent authors

`cubic-composite-04ba2bb1-astra/proof.md` at
`db14c632fc2ff5381d1af222099fbdbacbe3dbe1`, blob
`61143649865b8676b7d8783e6afc939f2db3e63e`, leaves four source classes
at ell=3,5. G and its explicit family T cover all their nonzero coefficients,
including both exceptional strata. No use of that author's classification
is needed for our implication. After independent review, add a source-
exclusion edge for these four classes; DO NOT change that author's claim
about the original complement group to cyclicity. Do not edit their proof.

The N-sheet corridor worker keeps direct core construction. This packet
neither assumes their unproved corridor nor constructs a substitute local
sheet core. Its conclusion is an alternative source obstruction on G.

Fable torsion/48 and the C/ separation author keep their general separation
adapter. Our section 1 is a self-contained input/attribution, not a claim
of priority over that live route. The new target is the producer plus
branchwise source geometry beyond full-ring rigidity.

## Shared files — proposed only

PLAN: add an author-level alternative special-infinity producer G and route
the four low-ell cubic-composite source residuals to a fresh review. Keep
universal special infinity and overall JC2 OPEN.

Route ledger: record the coefficient-level full-ring falsifiers, exact
same-H persistent-tangency control, and the branchwise repair. No red-to-green
promotion by the author.

Literature/novelty: align any new entries for Oka--Sakamoto
10.2969/jmsj/03040599 and Stacks 0BVH/0C3Q with the already checked primary
statements. The product theorem is imported only abstractly; natural
markings are proved in section 2. No published-novelty claim is made.

Formalization: do not import G as a proved foundation until paper review.
A conditional theorem interface may expose G1, G2 and the marked geometry,
but must not identify a transported representation with a new Keller map.

## Application of the supplied patch

The unified patch only ADDS this directory and was syntax/application-tested
in an isolated empty git repository. This is not a claim of testing against
a local checkout of the private base commit. Resolve fresh main, inspect
intervening dependencies and confirm no path collision, then use
`git apply --check` before applying. Stop and merge on any conflict. Never
force-push, reset or replace the concurrent lane files. Review-manifest
hashes identify the exact candidate supplied here.
