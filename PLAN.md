# JC2 dashboard

The unrestricted two-dimensional Jacobian Conjecture over C is **OPEN**. No
polynomial plane Keller counterexample has been found either. Nothing on `main`
is a proof of JC2 merely because it is present in the repository.

This is the only live dashboard. History and killed routes belong in
`docs/route-ledger.md`; exact imported theorems in
`docs/literature-statements.yaml`; structural dependencies and blocked
inferences in `docs/proof-graph.yaml`; execution rules in `AGENTS.md`.

## Terminal target

For every `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, prove `(P,Q)` is a
polynomial automorphism and construct `A,B in C[U,V]` with

    A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V.

The alternative terminal outcome is an explicit characteristic-zero
polynomial Keller pair with independently verified noninvertibility.

## Reviewed structural input

| Result | Scope | Status |
|---|---|---|
| U1 quadratic classification | complete `deg_y P=2`, unrestricted mate degree | AUTHOR-PROOF |
| U2 cubic classification | complete `deg_y P=3`, unrestricted mate degree | AUTHOR-PROOF |
| U5/C0 reduction | degree-minimal nontriangular nondivisible counterexample reduces by legal moves to RNS | INDEPENDENT-PASS |
| RNS all-row recurrence | arbitrary coprime `r,s>1`, one inhomogeneous endpoint | INDEPENDENT-PASS |
| Half-divisibility | `a^r | p_1^2`; for `r=2`, `a | p_1` | INDEPENDENT-PASS |
| Two-edge coupling | short boundary root is monomial | INDEPENDENT-PASS |
| Shared signed face | first signed forms are `H_E^r,H_E^s` in the original ring | INDEPENDENT-PASS |
| Zero-root face exclusion | `H_E(X,1)` has a nonzero complex root under the exact RNS signed-face hypotheses | INDEPENDENT-PASS |
| Normal-cofactor rigidity | literal stripping cannot preserve Keller | INDEPENDENT-PASS |
| Conductor identities | explicit collision/conductor polynomial; degree one iff unit | INDEPENDENT-PASS |
| Slope-one RNS sector | no polynomial Keller solution, arbitrary root multiplicity | INDEPENDENT-PASS, but **NOT NEW** - GGV arXiv:1605.09430 Cor. 1.6, minimality-free, same mechanism |
| All-rank canonical D-adic formula | exact reduced digits; highest canonical coefficient identified | AUTHOR-PROOF |
| Faber scalarity | every Faber coefficient of a polynomial Keller mate is scalar | AUTHOR-PROOF, and in TENSION with the carry-safe channel - see below |
| Degree one => inverse | consumer gives all four identities | CONDITIONAL-REVIEWED |

The terminal positive dependency remains

    RNS_RECTANGULAR_RESIDUAL -> ORIGINAL_DEGREE_ONE -> INVERSE_THEOREM.

## RNS hard core

After U5/C0 a hypothetical survivor has

    H=x^u y^v,
    u,v>0, u!=v,
    1<r<s, gcd(r,s)=1,
    P=H^r+U,
    Q=beta H^s+V,

with `U,V` in the literal closed exponent rectangles minus the northeast
corners and

    H^(r-1) J(H, rV-beta*s*H^(s-r)U) + J(U,V) = kappa.

Excluding all such polynomial solutions closes the positive route. One full
solution is already a genuine nondivisible-degree counterexample.

Classical constraints force `g=u+v>=16`, composite, with the GGHV small-degree
exclusion; the old finite CAS corpus sits entirely in an excluded region and is
now only an oracle.

Lang's positive-slope formulation is equivalent to JC2. RNS is therefore a
terminal normal form of the hard core, not a small subproblem.

## What R20 and R21 changed

1. **Repeated-face geometry removes a real universal subclass.** The first mixed
   face is `C^r`; at a nonzero root, under total ramification, the branch's image
   in `A_f` is the graph `{(p,q_0(p))}`, which Chau forbids for `r>=2`. The
   apparent zero-root gap is closed: signed homogeneity makes specialization
   `H_E(X,1)` preserve distinct terms, so it has a nonzero root. Every subbranch
   of a split cluster also has a finite `Q`-limit: if `q` is its first
   parameter-sensitive Newton order and `tau=sigma^e`, then
   `ord_sigma(dQ/dsigma)=e(q+A-B)-1>=0`. The remaining gap is target monodromy:
   the finite limits can form algebraic orbits instead of graphs.
2. **The `A<B` Liouville obstruction is an explicit relation, not a
   contradiction**: `Delta = p_1 C'' - p_1' C' = 0` at the root, with the real
   survivor family `p_1 = lambda C'`. The open question is now the coupled `P,Q`
   system with `kappa != 0`.
3. **High channels are retired, on a proved basis** (`R21_FABER_SUBSUMES_CARRY`).
   The tension is resolved: there was no basis mismatch, and Faber scalarity
   subsumes the carry-safe channel. The condition `deg_y J(D,E_{s-1}) < v` is
   true and - once an extraneous `E_i` in the blocking family is removed, a bug
   found and confirmed by direct expansion - general for all `r,s,n`; but it is
   AUTOMATICALLY implied for any Keller mate, so it filters nothing and can
   never pin `E_{s-1}` to a constant. Only the CONSTANT case survives from that
   packet.
4. **Four routes died.** Kaliman inside RNS, the residue-pairing rank (identically
   zero by a theorem), Keller-variety connectivity (the scaling family
   `F_t = t^-1 F(tx,ty)`), and - by prior art - the slope-one closure's novelty.
   Full accounts in `docs/route-ledger.md`.

## Prior art: the slope-one closure is not ours

GGV arXiv:1605.09430 Corollary 1.6 proves that no edge of `H(P)` has slope one
for **any** Jacobian pair, minimality-free, by the same exact-differential
mechanism (their Theorem 1.5). Verified at the source; they attribute it further
back to Cassou-Nogues 2011 via Makar-Limanov 2014. It also supersedes Heitmann's
minimality-dependent slope `<=1` bound. What survives as ours, pending its own
check: the source-automorphism invariance of the residue, and the
arbitrary-slope formula with its three-case split. Full account and the lesson
about corpus-bounded novelty claims: `docs/route-ledger.md`.

## Ranked next work

The ranking rewards strict shrinkage of the survivor class and global
polynomial information over new necessary identities.

1. **Close the remaining repeated-face gap — `R20_HGEN_GAP`.** Branchwise
   finiteness is INDEPENDENT-PASS for every split cluster, and the zero-root-only
   subcase is INDEPENDENT-PASS. What remains is the target-image degree:
   a limit `q_i(p)` can be algebraic, and Chau forces its orbit degree to be
   `m_i r` with `1<=m_i<=mu`, where `mu` is the multiplicity of the chosen root
   of `C`. Prove that simultaneous original-plane polynomiality forces a
   degree-one orbit, or exclude every allowed orbit partition. Do not identify
   source ramification with target degree. Exact rational Kummer controls realize
   the allowed `m=1` image `(xi^r,xi^s)`, so face geometry alone cannot close it.

   Owner: `chris`
   Status (chris, 17 Sep 18:02): branchwise finite limits proved by Sol; Astra
   is auditing the residual target-monodromy architecture; expected end 18 Sep.

2. **Coupled `A<B` Liouville relation — `R20_RESIDUE_AB_RELATION`.**
   Feed `Delta=0`, especially the survivor `p_1=lambda C'`, into the complete
   coupled `P,Q` all-row recurrence and its inhomogeneous endpoint. Either prove
   incompatibility with `kappa!=0` or classify the surviving coupled family.
   Do not use P-only criticality or another finite prefix.

   Owner: `chris`
   Status (chris, 17 Sep 17:46): repair the R21 coupled checker and independently
   test the row-2 vanishing gain before any proof attempt; expected end 18 Sep.

3. **Low Faber/native-support closure — now the ONLY algebraic route**
   (item 0 is closed; high channels are provably exhausted).
   Start from the independently passed scalar Faber classification. Compute the
   first low digit among `C_0,...,C_(r-1)` on which the literal RNS rectangle
   imposes a nontrivial restriction. In resonant strata quotient the free scalar
   by the legal target shear. In nonresonant strata prove a support-compatible
   legal normalization or show why none exists. Success must produce either a
   support contradiction or a strictly decreasing polynomial invariant; more
   high-channel identities do not count.

   Owner: `chris`
   Status (chris, 17 Sep 17:40): repair and review the R21 low-digit packet,
   then test the scalar-Faber/native-support intersection; expected end 18 Sep.
   Status (Luna, 17 Sep 17:45): associated-graded scalar-Faber support
   arithmetic checked for all unequal g=16 splits; full intersection remains OPEN.

4. **Branches and Q-poles at the two points at infinity — `R19_FIBRE_AT_INFINITY`.**
   Compute normalized branch counts and actual `Q` pole behavior. Chau counts
   branches, not set-theoretic points; several branches may lie over one axis
   point.

5. **Bounded reverse `A_f` reconstruction — counterexample lane.**
   Use the smallest currently admissible degree shape and simplest allowed
   resultant leading form. Solve only the first nontrivial compatibility layer
   with full RNS support. One exact reconstruction may be terminal; finitely
   many failures are only scoped exclusions. No giant elimination without a
   new symbolic pattern.

6. **Composite approximate root inside RNS — secondary discriminator.**
   Work directly in RNS, never through Kaliman. Ask whether
   `D=phi(h)` with mixed monomial leading form can satisfy the low canonical
   equations and literal support. This is downstream of item 3, not a primary
   route.

7. **Literature follow-through.**
   Read GGV arXiv:1605.09430 in full for lower-side/corner restrictions and
   Makar-Limanov arXiv:2106.06869 for the geometric-degree/Euler interface;
   recheck Lang's positive-slope equivalence in the primary proof. Verified
   published failures go to the route ledger as maintenance.

## Standing decisions

- Conductor is an interface, not an engine unless a new global input proves its
  unit property.
- Last-row work is a sector-theorem factory, not the primary closer.
- Poisson/Danielewski remains one bounded counterexample lane.
- Generic H9/H10 is parked; reopen only with a new producer surviving its
  controls.
- No new edge/row-only identities, fixed-support CAS escalation, or
  support-independent finite dual search.
- No Kaliman-to-RNS transfer, residue-rank route, or raw high-Faber-channel
  vanishing route.
- Of the parked unorthodox ideas, only bounded reverse `A_f` reconstruction is
  promoted to mathematical work; published-failure cataloguing is maintenance.
  Exact verdicts/reopen conditions are in `docs/unorthodox-ideas.md`.

## Review and evidence state

R16-C0 checkpoint 17 independently reconstructs the corrected all-rank
canonical D-adic formula, Faber scalarity, the resonant target gauge, the narrow
`A<B` relation, and the rational-primitive/fibre-torsion interface. The
split-cluster finite-limit theorem is INDEPENDENT-PASS; its target-orbit collapse is
OPEN and is now the exact extension beyond total ramification. Late U1/U2 still
lack hostile review. All reviews are model reviews, not human refereeing.

Evidence labels remain distinct: `INDEPENDENT-PASS`, `AUTHOR-PROOF`,
`QUOTED-CHECKED`, `EXACT-COMPUTATION`, `CONDITIONAL`, `NEGATIVE-CONTROL`,
`REFUTED`, `OPEN`. Finite computation proves only its finite system.

## Branch and gate state

`main` now contains the R20 approximate-root/Faber packet, R16-C0 checkpoint
17, and the repeated-face reconstruction packet; the repeated-face branch's
stale PLAN was deliberately not merged. Live worker refs should be treated as
execution/provenance lanes, not dashboards.

The merged worker packets report their scoped checkers passing, but this
controller update has **not** rerun the full repository gate or Lean build.
The terminal verdict remains **OPEN**.
