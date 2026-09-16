# R10-03 final read-back and explicit common exposing interval

2026-09-15. Decision: **FOLLOW THROUGH — delivered**.
Status: new repair AUTHOR PROOF; separate independent review in progress, not yet a final verdict at the frozen checkpoint below.

## 1. Read-back and source state

The GitHub connector comparison of base main `2eee20e8262c66033c8242ba76061f175d71436d` with our delivery checkpoint `1fb1b58376f15552a031d7f004611ef172359ae7` reports exactly six commits and six added files, all under `research/general-pq-carry-20260911/r10/03-review-r9-03-boundaries/`. No existing file was modified or removed. This addendum is the seventh local-branch commit/file.

A final connector read of main still returns `2eee20e8262c66033c8242ba76061f175d71436d`. The reviewed R9-03 head remains `a9400014f73d18326f96d9732910dd9bc56013e8`. The refreshed R9-02 additions and unchanged consumer are recorded in 004 and 005.

Read-back of the replacement's sections 8--12 confirms the actual radial source multiplier, the EW descent, the composite polynomial-center inverse and deck formulas, and the complete contact-defect coefficient. Its Git blob is `c7a7f60fe0ddfe2211d13542033ff86bde3df93b`.

Read-back of the checker returns Git blob `e9d99a9ab60b9b657666b58e19d502cb91cb9240`, exactly equal to the blob hash independently calculated from the locally executed 12078-byte script. SHA256 and all 211253 exact assertions are recorded in 005. No repository-wide gate or Lean result is represented by this standalone run.

## 2. The newly visible independent review is not a final PASS

At a later check the separate branch `worker/r10-08-review-r10-03-radial-20260915` advanced to `e15053a2ac7739a6cea00cda0222111b9a58546d`, adding only `r10/08-review-r10-03-radial/001-working-packet.md`.

That checkpoint says REVIEW IN PROGRESS, reports independent reconstruction of source extraction, root switch, contact threshold, root correspondence and determinants, and identifies no concrete mathematical gap so far. It explicitly does NOT issue a final verdict. Nothing here upgrades it to one. The earlier statement in 004 that this branch was at base main is a correct record of the earlier inspection, superseded only as a timestamped status by this paragraph.

The checkpoint requests a fully explicit COMMON exposing interval for the two complete supports. The next section spells out the already used finite-support argument, without relying on any pending R10-08 theorem or computation.

## 3. Common two-support interval after a slide: explicit finite proof

Use the repaired finite Laurent-polynomial pair and a crossed strict face at slope w0=b/a. Let its common root be

    Q=delta^k*t^l*psi(delta^b*t^a), psi(0)!=0.

For component index s in {m,n}, its complete face is a nonzero scalar times Q^s, with lower endpoint (t exponent,delta exponent)=(s*l,s*k). All actual support monomials are included, after collecting coefficients.

For any retained nonvertex monomial (j,eta) of this component, define the deficit against the lower endpoint by

    g_s,j,eta(w)=(eta-s*k)-(j-s*l)*w.

At w0 the lower endpoint is on the complete initial face, hence every deficit is nonnegative. Split all competitors in BOTH supports into three disjoint cases.

1. If j>s*l, then

       g(w)=g(w0)+(j-s*l)*(w0-w)>0 for every w<w0.

   This includes former face monomials with g(w0)=0 and all old globally higher rows. None can re-enter below the crossed face.

2. If j=s*l, the deficit is constant. Its value is strictly positive for every nonvertex monomial: equality would force eta=s*k and hence the same collected vertex monomial.

3. If j<s*l, then g(w0)>0. Equality is impossible because the MINIMUM t exponent on the complete face Q^s is s*l. For this competitor,

       g(w)=g(w0)-(s*l-j)*(w0-w),

   so it stays positive whenever 0<w0-w<g(w0)/(2*(s*l-j)).

The union of the two finite supports is finite. All bounds in case 3 are positive. Choose epsilon positive, smaller than every case-3 bound (if there are none, there is no such restriction) and also smaller than (w0-wc_new)/2. The strict-gap calculation in 002 section 8 proves w0>wc_new, so such epsilon exists.

For EVERY w in (w0-epsilon,w0), both lower endpoints are simultaneously the unique exposed vertices of their respective COMPLETE supports. The same epsilon works for m and n, not merely separate pointwise choices. Both vertices persist in the actual finite polynomials since their face coefficients are nonzero powers of psi(0).

Choosing any w1 in that interval starts the next downward sweep on the compact positive interval [wc_new,w1]. No coefficient, negative Laurent row, source equation or endpoint mark was deleted. This proves the exact common-interval statement used by 002 sections 4--5 and 8, including zero-coefficient strata, without pretending that a slid vertex is globally top in t.

## 4. Delivery scope

The complete repair and the A--I audit remain unchanged. This addendum makes one finite-support step explicit and records the latest actually read review checkpoint. No new boundary gap has been identified.

Integrate this addendum with 001--005 and the checker. Boundary entry into the exact radial contact interface is the supplied theorem. Positive-contact exclusion, UniversalCollapse and universal H10 remain separate downstream tasks, not conclusions of the boundary theorem.
