# Independent hostile review: BP22 exact source-budget slack and equality sector

21 September 2026. Reviewer: Fable (fresh, no prior context on this packet).
Unrestricted JC2 remains OPEN. This review is not a promotion; Codex integrates.

## Frozen inputs

Repository HEAD when reading began: `37e23a38e83f21f4c302f2c9d589a3ea1e486f56`.
The shared checkout advanced to `1ce2d8f60cf84cd1b150b6ff3dece6b8d3ef6f5a`
before this file was finished (merge including `b2bd9b60 review: promote
BP22 slack and cap-polar bounds`, which adds a concurrent Luna review at
`review-luna-277a0a5e/` and a graph node `BP22_20260921_EXACT_SOURCE_BUDGET_SLACK`).
I did NOT read that review or node; this review is independent of it. All
candidate and input blobs below were re-hashed at the new HEAD and are
unchanged. Every blob is `git hash-object` of the working-tree file I read.

| Role | File | blob |
| --- | --- | --- |
| Candidate | `research/big-picture-20260921/BP22-6e6ff82e/source-budget-slack.md` | `d0437e60` (sha256 `eb13f877...`) |
| Candidate checker | `.../BP22-6e6ff82e/check_slack.py` | `ad32a69a` |
| Candidate execution record | `.../BP22-6e6ff82e/execution.json` | `1fb835ef` |
| Rationale | `docs/strategy-review-20260921-bp22.md` | `c79c112b` |
| Input identity (author) | `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/proof.md` sections 1--4 | `a8558e4c` |
| Input identity review | `research/frontier-prompts-20260921/R1-TUBE/review-source-index-663c97d4/review.md` | `72afc79a` |
| Ledger | `research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md` section 2 | `0cdd83cc` |
| Ledger review | `.../C/288-luna-review-intersecting-union-source-core-budget.md` | `db6f86ea` |
| Local counts | `.../C/31-local-retention-and-source-euler.md` | `63a86c53` |
| Branch separation | `.../C/126-luna-review-t123-branch-separation.md` | `ee7313cd` |
| Capacity certificate | `research/frontier-prompts-20260921/UNION-CORE/ordered-multicore-c00b3ee8-astra/source-capacity.md` | `9485b507` |
| Capacity review | `.../UNION-CORE/review-ordered-addendum-f08caaf8/review.md` section B | `7917b500` |
| Handoff consumer | `research/route-A-20260921/CA-663c97d4-astra/02-two-traces-and-pole-order.md` Theorem T | `aaf17185` |
| Comparison sector | `research/unblock-round-20260920/torsion/workers-20260921/R1-no-fixed-sheet/02-result.md` Theorem 1.1 | `ac1f4a9a` |
| Graph nodes read | `docs/proof-graph.yaml` entries `C_20260921_UNION_SOURCE_CAPACITY_CERTIFICATE`, `C_20260921_SOURCE_MERIDIONAL_INDEX_IDENTITY`, `C_20260921_CA_TWO_TRACE_ENDPOINT`, `C_20260921_IRREDUCIBLE_MISSING_DEGREE_ONE_GATE` | working tree |
| Reviewer checker | `.../BP22-6e6ff82e/check_review_slack_fable.py` | `144baf1c` |
| Reviewer receipt | `.../BP22-6e6ff82e/check_review_slack_fable.receipt.txt` | `b451bcd2` |

Review status of inputs as recorded: source-index identity sections 1--4
PASS-WITH-SCOPE (review 663c97d4); C/287 ledger (B) reviewed by C/288;
capacity certificate PASS (scoped) in review f08caaf8 section B; Theorem T
INDEPENDENT-PASS-WITH-SCOPE; e>=2 gate INDEPENDENT-PASS-WITH-SCOPE. I did not
re-review any of these; I reconstructed the ledger (F) from C/31 (2) and the
identity (S) from the two displayed inputs, and I read each input's scope.

## VERDICT

**PASS-WITH-SCOPE.** Identity (S), the nonnegativity of its six summands
under the certificate signs, and every stated equality-sector consequence
(Q=L_tot=s_i=0, n_y=Delta_y=0 at weighted points, J_i=e_i-1 and hence one
missing prime of residue degree one over the unique I_i=1 component, global
one-prime only for irreducible support, handoff with a=e to Theorem T) are
correct as scalar consequences of the reviewed source-index identity, the
C/287 ledger and their exact hypotheses. The result is an equality
classifier that adds no exclusion: its irreducible sector is, up to
nonordinary two-branch points, the already reviewed R1 one-`A_{2h}`-point
sector of Theorem 1.1, with the same conclusions (mu=2e, one prime, f=1,
a=e), and the trace-regularity implication it hands to remains OPEN.

Scope qualifications that must travel with every use: the candidate's
equality statement is a theorem about sources ADMITTING a certificate
(lambda_y>=0, Lambda=1, s_i>=0 for EVERY i); `s_i>=0` is load-bearing
(section 5c below); all C/126, C/201--202, C/287--288 hypotheses (complete
reduced nonproper divisor, A1 component normalizations, actual finite
normalization, one connector frame, no dropped unramified missing cycles)
are inherited; nothing is proved for reducible support beyond the
componentwise prime statement; no source-realization, cap, cusp
divisibility or JC2 conclusion is obtained.

## 1. Reconstruction of (S) with every definition explicit

Setting (inherited, not re-proved): F:A2->A2 polynomial Keller, mu=[L:K]>1,
D=union_{i=1}^h C_i its COMPLETE reduced nonproper divisor, every C_i with
normalization A1, pi:Y->A2 the actual finite normalization, X=A2=Y\M, M the
union of the missing primes, one connector frame for all sheet sets.

Definitions used by the candidate (all present in the reviewed inputs):

- d_i = generic retained sheet degree of C_i; e_i = mu - d_i. Completeness
  gives e_i>0 (C/287 section 2: every component is dominated by a missing
  prime). Not the projection or parametrization degree.
- Missing primes over C_i: the irreducible components of M whose image is
  C_i, with generic normal index a_j>=1 and residue degree f_j>=1. Every
  missing prime lies over exactly one C_i (its image is an irreducible curve
  contained in D, hence a component). Review 663c97d4 section 1:
  e_i = sum_j a_j f_j, J_i = ind(sigma_i) = sum_j (a_j-1) f_j,
  c_i = e_i - J_i = sum_j f_j >= 1, so 0 <= J_i <= e_i-1.
- I_i = sum over finite analytic branches beta of C_i of (m_beta - 1),
  m_beta the analytic multiplicity; I = sum_i I_i >= 0. Smooth branches at
  ordinary or nonordinary multibranch points contribute 0.
- b_(y,i) = number of analytic branches of C_i at the finite point y in D
  (a branch count, not a multiplicity; C/287 section 2).
- n_y = #F^{-1}(y) >= 0, the actual source fibre over y (C/31 (1)).
- Delta_y = mu - sum_i b_(y,i) e_i - n_y (C/287 section 2 definition;
  proof.md section 4 with sum_{beta at y} e_{i(beta)} = sum_i b_(y,i) e_i).
  Delta_y >= 0 because n_y <= |intersection of retained sets| =
  mu - sum_i b_(y,i) e_i (C/126, C/287 section 2). So the candidate's second
  displayed line mu = sum_i b_(y,i) e_i + n_y + Delta_y is definitional.
- L_(y,beta) = c_i - t_(y,beta) + sum_{z assigned to beta} b_z >= 0, with
  t_(y,beta) <= c_i and b_z = m_beta j_z - |O_z| + 1 >= 0 (review 663c97d4
  section 3). L_tot = sum over all finite branch occurrences (y,beta); at
  smooth branches (D) forces L_(y,beta)=0, so the sum may be taken over the
  singular set S only.

Ledger (F), reconstructed from C/31 (2): with chi(X)=1, d_i=mu-e_i,
beta_i=sum_{q in S} b_(q,i), chi(D_i^o)=1-beta_i, chi(A2\D)=1-sum_i(1-beta_i)-|S|,
   1 = mu - sum_i e_i - sum_{q in S} (mu - sum_i b_(q,i) e_i - n_q),
i.e. mu-1 = sum_i e_i + sum_q Delta_q. Reviewed (C/288). Input identity 1
is then (F) plus review 663c97d4 (D),(E): Delta_y = sum_beta [(m_beta-1) J_i(beta)
- L_(y,beta)], summed: mu-1 = sum_i (e_i + I_i J_i) - L_tot.   (F')

Derivation of (S). From (F'): 1 = mu - sum_i (1+I_i) e_i + I + Q + L_tot,
using I_i J_i = I_i e_i - I_i - I_i(e_i-1-J_i). For any rational weights
lambda_y on a finite set T of points of D, s_i := sum_y lambda_y b_(y,i) - (1+I_i)
gives sum_i (1+I_i) e_i = sum_y lambda_y sum_i b_(y,i) e_i - sum_i s_i e_i
= Lambda mu - sum_y lambda_y (n_y + Delta_y) - sum_i s_i e_i. Substituting,
   (1-Lambda) mu + I + Q + L_tot + sum_i s_i e_i + sum_y lambda_y (n_y+Delta_y) = 1.  (S)
(S) is an algebraic identity for ARBITRARY weights, even negative ones; the
reviewer checker verifies it symbolically for (h,t)=(1,1),(3,3),(4,2)
(section 4 below). Weighted points outside S are allowed: a smooth point of
C_i has b_(y,i)=1, Delta_y=0 (C/31 section "smooth points"), n_y=d_i.

Sign check, term by term, under lambda_y>=0, Lambda<=1, s_i>=0 for all i:
(1-Lambda)mu >= 0 since mu>0; I >= 0; Q = sum_i I_i (e_i-1-J_i) >= 0 since
I_i>=0 and J_i<=e_i-1 (reviewed; equivalently e_i-J_i = sum_j f_j >= 1, with
equality iff one prime with f=1); L_tot >= 0 (reviewed); s_i e_i >= 0 since
e_i>0 (completeness); lambda_y(n_y+Delta_y) >= 0. All correct. Dropping the
inequality Lambda<=1 or any s_i>=0 destroys the sign discipline, not (S).
Theorem B of the capacity certificate is the specialization
(1-Lambda)mu <= 1-I obtained by discarding the four nonnegative slacks; the
candidate's contribution is to retain them exactly.

## 2. Certificate conditions and the equality boundary

Equality-sector hypothesis, made explicit (the candidate states it one
sentence earlier, and it must be part of the statement): there exist
lambda_y>=0 with Lambda = sum lambda_y = 1 and s_i >= 0 for EVERY component,
and I = 1. Then (S) reads 1 + Q + L_tot + sum s_i e_i + sum lambda_y(n_y+Delta_y) = 1
with all terms >= 0, so each vanishes:

- Q=0: for every i with I_i>0, J_i=e_i-1. Since I_i are nonnegative
  integers summing to 1, exactly one component i0 has I_{i0}=1, i.e. D has
  exactly ONE non-immersed finite analytic branch, of multiplicity 2 (a
  unibranch A_{2h} germ, Puiseux pair (2,2h+1)), on C_{i0}; all other
  branches of all components are smooth.
- J_{i0}=e_{i0}-1 gives c_{i0} = sum_j f_j = 1 with f_j>=1 integers: exactly
  one missing prime over C_{i0}, residue degree 1, normal index a = e_{i0}.
  Verified: this is the (1.1)/review-section-1 count, which the review
  states holds with nonconstant residue maps and unramified missing cycles.
- L_tot=0: every L_(y,beta)=0; in particular Delta_{y*} = J_{i0} = e_{i0}-1
  at the cusp point y* (from (D),(E) with m=2). The candidate does not say
  this; it is a consequence, used in section 3.
- s_i=0 for all i: sum_y lambda_y b_(y,i) = 1 + I_i exactly.
- n_y=Delta_y=0 at every positively weighted y, hence mu = sum_i b_(y,i) e_i
  there.

Consistency of the boundary. Explicit datum (reviewer checker 5f):
irreducible C with one A_2 cusp y* and one ordinary node y0, e=2, mu=4,
J=1, L_tot=0, lambda_{y0}=1: node b=2, n=0, Delta=0; cusp b=1, Delta=1,
n=4-2-1=1. Local permutation model on the cusp orbit O={1,2,3}:
A=(12), B=(23), sheet 4 the source point; node meridians (12),(34) with
disjoint missing sets and empty common retained set. All six summands of
(S) are 0,1,0,0,0,0 (six terms) and sum to 1. So the boundary is numerically
consistent; whether an actual Keller source realizes it is exactly the OPEN
R1 heavy sector (PLAN, `02-result.md` Theorem 1.1 lists (4,2,2),(6,3,3),
(8,4,4) as the surviving local models for mu<=8). No reviewed result
excludes it (section 5).

Derivation "J_i=e_i-1 => one missing prime, residue degree one": correct
and exact; the only inputs are e_i=sum a_j f_j, J_i=sum(a_j-1)f_j with
f_j>=1, so e_i-J_i=1 forces a single j with f_j=1. It does NOT say a_j=1;
the index is a=e_{i0}, unramified only when e_{i0}=1.

## 3. Scope: completeness, irreducibility, immersed components, node defects

- Complete divisor: needed twice. e_i>0 for every i (otherwise s_i e_i>=0
  fails to carry information and the "one prime over C_{i0}" count is not
  the total over C_{i0}); and ledger (F) is reviewed only for the COMPLETE
  reduced nonproper divisor of the ACTUAL finite normalization. A partial
  support or a divisor computed from a parametrization is outside scope.
- Irreducibility: the equality sector gives J_i=e_i-1 ONLY for the unique
  component with I_i=1. Components with I_i=0 contribute I_i(e_i-1-J_i)=0
  to Q whatever their J_i, so their missing primes are unconstrained
  (reviewer control 3b: 2174 reducible equality data in the enumerated box
  whose immersed component carries two missing primes). "Globally one
  missing prime" therefore needs h=1, as the candidate says. For h>=2,
  Theorem T's hypothesis "exactly one missing prime" is NOT met and the
  handoff does not exist; the candidate's conditional handoff is correctly
  restricted to irreducible support.
- Immersed versus nonimmersed: I_i>0 iff C_i has a non-immersed finite
  branch. In the sector, I=1 makes exactly one branch non-immersed and it
  has multiplicity two; all remaining singularities of D are contacts of
  smooth branches (nodes, tacnodes, higher two-branch contacts, ordinary or
  nonordinary multibranch points). C/287 section 5 (immersed components
  force residue degree one) was not used and is not needed here.
- Node/immersed-point defects: Delta_y for a point whose branches are all
  smooth is forced to 0 by (D) with m_beta=1 (both sides nonnegative). So
  in the sum sum_y Delta_y only the cusp point contributes, and (F') already
  contains every node. In (S) every Delta_y is absorbed into
  sum_i I_i J_i - L_tot via (D),(E), and the weighted points' Delta_y
  reappear explicitly through the definitional identity; this is an
  identity, so nothing is double-counted or dropped. The candidate's
  "nodes' Delta" are included (and are zero).
- Which sources admit a certificate at all (the candidate does not say):
  for h=1 a certificate with Lambda<=1 and s>=0 exists iff C has a point
  with b_y>=2 (weight 1 there). An irreducible cuspidal C with no
  multibranch point (the "N=0" case of proof.md section 5) is OUTSIDE the
  equality sector and BP22 says nothing about it. For h>=2 existence is an
  LP feasibility question on the branch-incidence matrix; the equality
  conclusions then also force sum_y lambda_y b_(y,i)=1+I_i exactly.
- Reviewer-derived corollaries (consequences of (S) with weight 1 at a
  chosen point; not claimed by the candidate, recorded for the consumer,
  needing their own author write-up if used):
  (a) an irreducible complete divisor with I=1 has NO point with three or
      more analytic branches (s=b_y-2>=1 gives s e>=1 > budget; checker 5d);
  (b) every two-branch point of such a C has n_y=0 and mu=2e;
  (c) if the cusp point itself carries a second branch of C and is weighted,
      Delta_{y*}=0 and Delta_{y*}=J-L_tot=e-1 force e=1, which the reviewed
      e>=2 gate excludes for irreducible support (checker 5e); so in the
      irreducible sector the cusp point is unibranch and n_{y*}=mu-e-(e-1)=1,
      recovering C/284--285's fibre count from the ledger alone.
  For reducible D, (c) is not excluded: e_{i0}=1 with an unramified
  residue-one missing prime over C_{i0} is a legal equality datum there.

## 4. Replay of check_slack.py and reviewer mutations

Command (in the candidate directory): `python3 check_slack.py`. Output:
`PASS_EXACT_SCALAR_REGRESSION total=10106 scope=algebra_only`. What it
tests: for 10000 random data (including NEGATIVE weights and arbitrary L in
[0, sum I_i J_i]) and 100 equality data (e=2..100, J=e-1, I=1, node b=2,
cusp b=1, L=0), the value of the left side of (S) equals 1 after mu and n_y
are eliminated by the two input identities. It is a tautology check of the
substitution, nothing more: it does not test signs, the equality
implications, or any prime count. Its execution.json says so.

Reviewer checker `check_review_slack_fable.py` (receipt
`check_review_slack_fable.receipt.txt`, Python 3.14.7, sympy 1.14.0, 8 s):
1. Symbolic: (S)-1 == 0 identically in sympy for (h,t)=(1,1),(3,3),(4,2)
   with free e_i, J_i, I_i, lambda_y, n_y, b_(y,i), L_tot and mu, Delta_y
   eliminated by the two input identities.
2. Signs: 502 random data drawn from actual prime multisets (a_j,f_j) with
   Delta_y+n_y = mu - sum b e enforced, Lambda<=1, s_i>=0: all six
   summands >=0, sum 1, and (1-Lambda)mu <= 1-I (Theorem B).
3. Equality: exhaustive box (h<=2, e_i<=4, one or two missing primes with
   f in {1,2}, two weighted points with weights (1,0) or (1/2,1/2),
   b<=3, all consistent (n,Delta) splits): 4064 data with I=Lambda=1, s>=0;
   every one has Q=L_tot=0, s=0, n=Delta=0 at weighted points,
   J_{i0}=e_{i0}-1 and a single f=1 prime over C_{i0}.
   Control 3b: 2174 of them are reducible with two primes over the
   immersed component.
5a. Mutation: Q with flipped sign gives value -1 on a datum with Q=1.
5b. Mutation: two f=1 primes over the singular component (a=(1,2), e=3,
   J=1): Q=1, so I+Q=2>1 and no nonnegative completion of (S) exists;
   the datum cannot be in the equality sector.
5c. Mutation: weight 1 on a UNIBRANCH cusp point (s=-1): (S) holds with
   n_y+Delta_y=3; nothing is forced. The s_i>=0 hypothesis is load-bearing.
5d. Control: irreducible I=1 with a >=3-branch point is infeasible.
5e. Control: weighted two-branch cusp point forces e=1.
5f. Example: e=2, mu=4, A_2+node datum is a consistent equality point.
Final line: `PASS_REVIEW_SLACK_FABLE scope=scalar_algebra_and_mutations_only`.
Neither checker is a geometric or source-realization certificate.

## 5. The equality sector as a class of Keller sources; existing controls

Exact class. A polynomial Keller map with mu>1 whose complete reduced
nonproper divisor D (A1-normalized components, actual finite normalization,
C/126 hypotheses) satisfies: (i) exactly one non-immersed finite analytic
branch in all of D, of multiplicity two (type A_{2h}, h>=1), lying on a
component C_{i0}; (ii) there is a probability weight lambda on finitely many
points of D with sum_y lambda_y b_(y,i) >= 1+I_i for every i (>=2 for i0,
>=1 for the others). Conclusions at that scope: the weighted branch counts
are exact (=1+I_i), n_y=Delta_y=0 at weighted points, L_tot=0, and over
C_{i0} exactly one missing prime, residue degree 1, normal index e_{i0}.

Irreducible case (h=1): (ii) is "C has a multibranch point". With the
reviewer corollaries of section 3 and the e>=2 gate, the irreducible
equality sector is exactly: complete irreducible C with one A_{2h}
unibranch point y* and otherwise only two-branch contacts of smooth
branches (ordinary nodes or nonordinary two-branch points), at least one of
them; then mu=2e, e>=2, no source point over any two-branch point, one
source point over y*, one missing prime with f=1 and a=e.

Same sector as R1-no-fixed-sheet Theorem 1.1? Theorem 1.1 (reviewed PASS
WITH SCOPE in review-luna-51b82ecf, at scope: complete irreducible,
N>=1 ORDINARY nodes, exactly one unibranch A_{2h} point) concludes d=e>=2,
mu=2e, one prime, f=1, a=e, plus the local topology 2e-1 | 2h+1 and the
two-orbit structure. Comparison: the BP22 irreducible equality sector
CONTAINS Theorem 1.1's sector (ordinary nodes are two-branch points) and is
slightly larger (nonordinary two-branch contacts allowed); on the common
part the numerical conclusions coincide, and both are consequences of the
same ledger (F) plus the source-index identity. BP22 does not obtain the
divisibility 2e-1 | 2h+1 or the orbit structure, which need the cusp
group presentation; it does not need the C/284 tube frame. Neither result
excludes anything: PLAN lists this sector (H_A heavy coprime R1) as OPEN.
I found no reviewed exclusion of it; the e>=2 gate composed with the
31/1728 residual excludes an e=1 member, which is off the equality sector.

BP21-01 (e>=2): consistent with the sector, and used above to kill only the
"weighted cusp point" subsector for irreducible support. Capacity Theorem B
(I>=2 or I=1 with Lambda<1 impossible): the equality sector is precisely
its declared open boundary I=1, L=1; BP22 is the exact description of that
boundary, not a closure of it.

Countercontrol search on universal intermediate claims. I tried to break:
(1) "every summand nonnegative": fails only when a certificate condition
is dropped (5c), so the claim is correctly conditional; (2) "J_i=e_i-1
=> one prime f=1": no counterexample, the count is a partition identity;
(3) "global one prime for irreducible": no counterexample, every missing
prime lies over the unique component; (4) "handoff a=e": Theorem T's
hypotheses (exactly one missing prime, residue degree one, a = generic
normal index) match the sector output and it needs no cusp cap; the
conditional application sentence in Theorem T's file already anticipates
this with a=e=mu/2, which agrees. (5) "(S) for rational weights": real
weights work identically; rationality is immaterial. No universal
intermediate claim of the candidate is false at its stated scope.

## Exact scope boundary and non-claims

Proved (scalar, conditional on reviewed inputs): identity (S); sign
discipline under lambda_y>=0, Lambda<=1, s_i>=0 for all i; the equality
consequences listed in section 2; componentwise one-prime residue-one for
the I_i=1 component; global one-prime for h=1; interface match with
Theorem T for h=1, a=e.

Not proved, not claimed, and not to be read into this packet: existence
of a certificate for a given D (it is a hypothesis on D); any statement
for irreducible cuspidal C without a multibranch point; anything about
the missing primes of immersed components in reducible D; e_{i0}>=2 for
reducible D; cusp divisibility; actual source realization of any datum;
regularity of Tr(x^e), Tr(y^e); any exclusion of the R1 heavy sector; any
JC2 conclusion. The reviewer corollaries (section 3 (a)--(c)) are my
derivations from (S), recorded for the consumer, and would need an author
packet and a fresh review before entering the graph.

Suggested status: candidate `INDEPENDENT-PASS-WITH-SCOPE` as an equality
classifier depending on `C_20260921_SOURCE_MERIDIONAL_INDEX_IDENTITY`,
`C_20260921_ARBITRARY_SINGULARITY_CORE_BUDGET` (C/287--288),
`C_20260921_MISSING_BRANCH_SEPARATION`, `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`;
its handoff remains CONDITIONAL on `A_20260921_SINGLE_MISSING_TRACE_REGULARITY`.
Codex performs any promotion.

## Reopening condition

Reopen this review if: the source-index identity review 663c97d4 or the
C/287--288 ledger is retracted or rescoped (in particular L_(y,beta)>=0,
Delta_y>=0, or e_i=sum a_j f_j / J_i=sum(a_j-1)f_j); a consumer applies the
equality conclusions to a source without exhibiting weights with s_i>=0 for
EVERY component; a consumer uses "global one missing prime" for reducible
support; Theorem T's hypotheses change; or the candidate file's blob
`d0437e609f2b6b0ba8d4ccc1c1d5ef28649d2c9a` changes.
