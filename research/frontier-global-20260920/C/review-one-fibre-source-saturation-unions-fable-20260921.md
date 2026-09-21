# Independent review: source saturation and the complete-union one-fibre obstruction

Reviewer: Fable (context-free, hostile pass), 21 September 2026. PLAN lane 7.
No prior knowledge of the programme was used; every input below was read
from the frozen files named here. No file other than this review, the
companion check script and its log was written. No git operation was run.

## Frozen inputs (paths and hashes, verified with `git hash-object` / `sha256sum`)

Candidate: `research/frontier-global-20260920/C/one-fibre-source-saturation-unions-20260921.md`
git blob `b093a98f71a48383c9c7443a3185fceaa947bc6b`, SHA-256
`a8c259ee290d25e350a242285171efdf40cc89a5651cd0bf1cffc338b01e32b6`.
Both agree with the values in the review brief. Checkout HEAD at review time:
`7a7100a644b125e1c174f2f2f0f4a48c0e5cf35a`; the candidate is unmodified in the
working tree. Commit `d3932487` (cited by C/287) exists.

Dependencies, each read at the scope the candidate claims (blob / SHA-256):

- `C/one-fibre-r2-source-exclusion-20260921.md` f166aa1e / c3dcf4c6... (first packet)
- `C/267-luna-review-one-fibre-r2-source-exclusion.md` 721a66a1 / 7a9ba962... (PASS with interface clarification)
- `C/126-luna-review-t123-branch-separation.md` ee7313cd / 6bfe38cc... (orbitwise (L), lines 118-160; scope lines 161-168)
- `C/124-universal-affine-cusp-groups.md` 367b11e3 / 766ee226... (only lines 25-41, the monic fibre lemma)
- `C/251` 5f07ad10, `C/252` 10488086, `C/262` 1ad7aa72 / 0b32b041..., `C/263` a3dc2088 / 828da8d7...
- `C/201` 6b172e8f / 18944461..., `C/202` e6c76373 / ae6dd997...
- Consumers inspected: `C/287` lines 70-100 and 170-185, `C/288` lines 80-95 and 199, `C/291` lines 125-140, `C/292` (grep), `PLAN.md` lines 40-75, `docs/proof-graph.yaml` lines 783-800.

Reviewer check: `C/check_review_saturation_unions_fable_20260921.py`
(SHA-256 `ad999fed2ef66c278f43c66206e3357f99c375e57bbdda8e2f4283bc56773744`),
log `C/check_review_saturation_unions_fable_20260921.log`, 19 exact assertions,
exit 0. The author's own `check_one_fibre_*` scripts were NOT rerun here.

## VERDICT: PASS-WITH-SCOPE

All three theorems (saturation (S)/(S-low), all-point nontransitivity for
complete rational unions, and the common-collapsed-fibre exclusion) were
reconstructed independently and hold with exactly their stated hypotheses; the
only genuinely new steps beyond reviewed inputs are the multibranch orbitwise
contradiction and the common-ball generation, and both are correct. The scope
is narrow and coordinate-dependent (COMPLETE divisor, every p_i nonconstant in
the fixed target coordinates, one COMMON collapsed point (a,b), mu>1), no
reviewed downstream node currently depends on the packet, and nothing here is
a universal JC2 statement, so the pass is scoped rather than plain.

## 1. Section 1: the saturation identity (S) and (S-low)

Statement reconstructed. C = complete irreducible nonproper divisor of an
actual Keller map, mu>1, normalization A1 -> C given by t |-> (p(t),q(t))
(finite because p is nonconstant, birational because it is the normalization).
E=C[t], R=C[p], K=C(p). Claim: E ∩ (K+Kq) = R+Rq.

Independent proof. Take f in E with f = alpha + beta q, alpha,beta in K, and
clear to `d(p) f = a(p) + b(p) q` with a,b,d in C[u], gcd(a,b,d)=1 (divide out
any common factor; the identity survives). Suppose d has a root c. Pick any t0
with p(t0)=c (exists, p nonconstant). Evaluating gives `0 = a(c) + b(c) q(t0)`.
If b(c)=0 then a(c)=0, so (u-c) divides a, b and d, contradicting the gcd. Hence
b(c) != 0 and `q(t0) = -a(c)/b(c)` for EVERY root t0 of p-c. That is exactly
hypothesis (F) of the first packet with (a,b) = (c, -a(c)/b(c)); its theorem
(C/267 PASS: "no finite projection fibre supported at just one affine target
point") excludes it. So d is constant, f in R+Rq. Reverse inclusion trivial.
The deg p = 1 case is E=R, trivial as stated. Correct.

Where each hypothesis enters: completeness/irreducibility, A1 normalization,
the actual-source interface and mu>1 enter only through the imported first
packet; the denominator algebra is unconditional. The coordinate u (first
target coordinate) is fixed: (S) is a statement about C[p] for the actual
projection, not an affine-invariant statement. The candidate's lines 40-45
("ACTUAL-SOURCE NECESSITY ... not a replacement proof of that
source-independent conductor theorem") state this correctly.

(S-low), lines 47-56: for r = deg p not dividing s = deg q and f = U(p)+V(p)q
with V != 0, deg(V(p)q) = r deg V + s is not divisible by r while deg U(p) is,
so no cancellation and deg f >= s. Hence V=0 for deg f < s. Pure degree
argument; correct. The sentence "This consumes a rank-two premise; it does
not prove that every curve is rank two" is the right non-claim.

Monic decomposition, lines 58-66: C[t] is free over C[p] on 1,t,...,t^{r-1}
for monic p of degree r, so `q = a_0(p) + sum a_i(p) t^i` is unique. A
nonconstant common factor B of a_1..a_{r-1} gives q = a_0(p) + B(p) h with h
polynomial, which the first packet's section 3 excludes. Necessary only: for
p=t^3, q=t the coordinates are (0,1,0), gcd a unit, but the fibre p=0 is the
single point t=0 with q=0 (replayed, log lines 8-9). Correct.

Countercontrol for (S) as a curve statement (log lines 1-7): for the cusp
(t^2,t^3) and for (t^2,t^3+t) the element f=t lies in E ∩ (K+Kq) but not in
R+Rq (odd part V(t^2)(t^2+1)t forces V(u)(u+1)=1). The reduced-denominator
mechanism finds the collapsed fibre in each case: d=u, c=0 resp. d=u+1,
c=-1, with q identically 0 on the fibre. The separating hypothesis is the
imported theorem that a complete actual nonproper divisor has no collapsed
fibre; (S) is false for arbitrary polynomial curves and is not claimed there.

## 2. Section 2: every local action of a complete rational union is nontransitive

Hypotheses as stated (lines 70-76): D = D_1 ∪ ... ∪ D_k the COMPLETE reduced
nonproper divisor, every affine normalization A1, all C/201-202 hypotheses
retained (finite normalization Y, no isolated omitted points, full SNC
boundary with H1(;Q)=0, connected finite etale complement cover of degree mu).

d_i < mu (lines 75-77), reconstructed. By C/201 lines 15-16 the omitted set
Y\X is a union of prime divisors M_j; by C/201 lines 90-95 F is proper over
A2\D, so a point y lies in D iff some point of Y over y is missing. The image
of the union of M_j is therefore exactly D, and each D_i is dominated by some
M_j. At a generic y in D_i the fibre of Y has mu = (number of X-points, each
etale, local degree 1) + (missing local degrees, each >= 1 and at least one
present). Thus d_i <= mu-1. C/262-263 only use 0 <= d_i <= mu; the strict form
is exactly what C/267 section 1 derived for k=1 and it is componentwise here
because every component of the COMPLETE divisor is dominated by a missing
prime. Dropping completeness (adding a curve that is not actually nonproper,
retained degree mu) breaks the multibranch step below.

Stratification S ⊂ D (lines 83-87) matches the C/263 repair (no off-divisor
point). The bound n_z <= sum_i b_(i,z) d_i - (b_z-1) mu is C/262 (2), reviewed
in C/263, and rests on (L) giving pairwise disjoint complements of the branch
retained sets; each actual source point over z is a distinct sheet retained by
every incident branch. Read at scope.

(E), lines 94-99: I verified symbolically (log line 10) that
`mu[1-k+sum_z(b_z-1)] + sum_i d_i[1-sum_z b_(i,z)] + sum_z n_z` equals
`mu - sum_i m_i - sum_z Delta_z` identically once d_i = mu-m_i and
n_z = mu - sum_i b_(i,z) m_i - Delta_z. The left side is C/262 (3) (C31
source Euler decomposition, A1 normalizations give chi(D_i\S) = 1 - sum_z
b_(i,z)), so (E) is a rearrangement of a reviewed identity, as the candidate
says ("No novelty is claimed for (E)"). (U1), lines 101-103, verified (log
line 11): with b_(j,y)=1 and all other b_(i,y)=0, n_y = 1 + sum_(i!=j) m_i
+ sum_(z!=y) Delta_z >= 1. Since each Delta_z >= 0 and each m_i > 0 this is a
sharper but equivalent form of C/262 (4). The etale source point over y is a
singleton orbit of L_y, so L_y is not transitive on mu>1 sheets. Correct.

Multibranch case b_y >= 2 (lines 108-115), the new step. Suppose L_y acts
transitively. By C/126 lines 118-129 (orbits of L_y are indexed by the points
of the normal finite cover Y over y, after shrinking the ball), there is
exactly one point z over y and its orbit O_z = Omega. z is not in X (an
X-point is etale, orbit a singleton, mu>1). So z is missing. C/126's
separation theorem (lines 92-110, needs the tree boundary from C/201 item 3)
makes the missing germ at z analytically unibranch over ONE target branch
beta_j; assertion (L) (line 141) then gives R_l ∩ O_z = O_z = Omega for every
l != j, i.e. |R_l| = mu. But |R_l| is the generic retained degree d_(i(l)) of
the component carrying beta_l (C/126 lines 131-133, branch-test definition),
and d_(i(l)) < mu by the first paragraph. Contradiction. b_y >= 2 guarantees
some l != j exists. The argument does not care whether beta_l and beta_j lie
on the same global component (self-node) or on different ones, and uses no
ordinarity or transversality, as claimed. Correct.

Case split exhaustive: b_y = 1 (total divisor unibranch, handled by (U1)) or
b_y >= 2 (multibranch). The candidate does not confuse a unibranch value of
the TOTAL divisor with a unibranch point of ONE component: (U1) is stated for
"one total branch, on D_j" (line 101), and the multibranch case covers every
other point regardless of which components contribute. The distinction
between an actual source point (n_y, fixed sheet) and a retained sheet (R_l,
may lie in the orbit of a missing point, C/126 lines 143-146) is maintained.

Countercontrol for the "orbitwise" requirement (log lines 12-13, candidate
lines 117-119): mu=4, two branches with chosen meridians (3 4) and (1 2),
fixed sets R_1={1,2}, R_2={3,4}, complements disjoint. The group they
generate is intransitive, but a conjugate meridian (2 3) of branch 1, which
the local group may also contain, gives S_4, transitive. So disjointness of
missing subsets plus fixed sets of ONE chosen meridian per branch does not
exclude transitivity; the orbitwise statement R_l ⊇ O_z (an invariant set)
is what forces |R_l| = mu. The separating hypothesis is geometric: the
missing germ is unibranch over a single target branch, which is C/126's
tree-boundary consequence and needs the full SNC/H1=0 interface of C/201.

## 3. Section 3: a common collapsed projection fibre excludes the complete union

Hypotheses (lines 126-130): each D_i finitely birationally parametrized by
(p_i,q_i) with EVERY p_i nonconstant, and one common (a,b) with (F) for all i.

Reconstruction. Each D_i is finite over the u-line (t integral over C[p_i],
hence q_i), with reduced equation H_i monic in v of degree r_i = deg p_i.
H = prod H_i is a product of distinct irreducibles, hence squarefree, monic in
v, discriminant not identically zero: a generic vertical line meets D in
sum r_i distinct points. Fix the small Milnor ball B about (a,b) used to
define L_(a,b). As u -> a the roots of p_i(t) = u stay bounded (p_i proper)
and converge to p_i^(-1)(a); by (F) and continuity their q_i-values converge
to b. So for a regular u = a+epsilon with epsilon small, ALL punctures of the
line {u = a+epsilon} lie in a disc Delta = {|v-b| < delta} inside B. Take
the basepoint in Delta \ D. The inclusion (Delta\D) -> (line\D) is a homotopy
equivalence (no punctures outside Delta), so meridians in Delta generate the
full fibre group with the same basepoint and connectors.

Fibre surjection, read as the direct one-polynomial lemma (C/267's interface
clarification, C/124 lines 25-41 with base B = C): over the complement U of
the finitely many discriminant values the projection is a locally trivial
bundle of punctured lines; choose |v_*| large so that H(u,v_*) != 0 over a
disc containing all discriminant values (possible since H is monic in v, so
roots are bounded over bounded u); the section u -> (u,v_*) splits
pi_1(total over U) = pi_1(fibre) ⋊ pi_1(U). Restoring each critical line
{u=c} (not contained in D, since H is monic) kills the meridian of that line,
which is the section lift of the base meridian around c (it bounds the disc
times {v_*} inside A2\D). pi_1(U) is generated by those base meridians, so
pi_1(A2\D) is the image of pi_1(fibre). No universal-to-member inference and
no incidence-space group is used; this is an argument about the one fixed
polynomial H. Hence L_(a,b) contains the image of the fibre group, i.e.
L_(a,b) -> G is surjective. The cover of A2\D is connected (C/201), so G acts
transitively on Omega; then L_(a,b) does, contradicting section 2 (which
applies: complete divisor, A1 normalizations, all C/201-202 hypotheses).
Correct. Lines 137-141 ("Bounded u bounds every parameter t ... no vertical
component or additional uncontrolled puncture") are exactly the two facts
needed (no escape to infinity, no vertical line in D).

Family (T), lines 145-156: with common A, B and deg B >= 1, any root a of B
gives p_i(t)=a => q_i(t) = A(a) for every i (replayed exactly for two
components and both roots of B = u(u-1), log lines 16-19). Individual
(A_i,B_i) suffice when the B_i share a root a and the A_i(a) agree. Correct.

Countercontrol for "common (a,b)" (log lines 14-15): D_1: v^2 = u^3 and
D_2: (v-1)^2 = u^3 each collapse over u=0 but to different points (0,0) and
(0,1). Over u=1/100 the punctures sit near v=0 and near v=1; no small ball
about (0,0) contains all four, and in H_1(A2\D;Z) = Z^2 the local group at
(0,0) maps into the D_1 summand, so L_(0,0) -> G is not surjective. This is
precisely the case the candidate excludes at lines 158-161 and the case C/287
handles by a different (Euler-budget) argument (C/287 lines 174-180). The
separating hypothesis is the COMMON collapsed point, not completeness alone.

## 4. Section 4: checks, handoff and non-claims

Lines 168-173 cite the author's two scripts and a "448 assertions" receipt
(`one-fibre-r2-execution-20260921.md` lines 28-41: 300 + 148). I did not rerun
them and this review does not rely on them; they are finite exact controls,
not the proof, as the candidate itself says (line 171). My separate replay is
described in the computation answer below. The three proposed nodes (lines
178-183) are correctly left AUTHOR-PROOF, and lines 185-188 correctly
disclaim R1-heavy, exceptional-monodromy, deep-special-infinity and general
nongraph-union coverage and any JC2/four-identity claim.

## Applicability (protocol question 2)

The intended source is an actual polynomial Keller map with its COMPLETE
reduced nonproper divisor D. C/201-202 (INDEPENDENT-PASS in the graph)
supply the finite normalization, no isolated omissions, the full SNC boundary
with connected H1(;Q)=0 plumbing boundary, and the connected finite etale
complement cover of degree mu. These are exactly C/126's scope conditions
(C/126 lines 161-168), so (L) and the orbit correspondence are read at scope.
C/262-263 are consumed at their scope (complete divisor, A1 normalizations,
S ⊂ D). C/124 is consumed only as the direct one-polynomial monic lemma.

Which hypotheses the actual source satisfies automatically, and which not:

- A1 normalization of every D_i: automatic given C/126 sections 1-3. Each
  missing prime M_j has affine normalization A1 (C/126 lines 78-91) and maps
  finitely onto some D_i, so D_i's normalization is a smooth curve dominated
  by A1, hence A1. The candidate assumes it rather than deriving it; harmless.
- Polynomial finite birational parametrization (p_i,q_i): automatic from the
  A1 normalization.
- Every p_i nonconstant: NOT automatic. It fails exactly when some component
  is a vertical line u = const in the fixed target coordinates. A lawful
  affine target change (transported per docs/target.md) removes this, but
  (F) is coordinate-dependent, so a consumer must verify (F) in the same
  coordinates in which all p_i are nonconstant. This is scope, not an error.
- Common collapsed point (a,b) for ALL components: NOT automatic and not
  claimed to be; it is the consumer's input (e.g. a common B root in (T)).
- mu > 1: the consumer's standing assumption.

## Computation (protocol question 3)

The candidate contains one explicit polynomial example, p=t^3, q=t (line 66),
and no numerical certificates of its own; its universal statements are
proofs, not computations. I replayed p=t^3, q=t exactly and added controls,
all in `check_review_saturation_unions_fable_20260921.py` (SymPy, exact
rationals; command `python3 check_review_saturation_unions_fable_20260921.py`,
output in the `.log`, 19 assertions, exit 0):

1. (S) fails for (t^2,t^3) and (t^2,t^3+t) with witness f = t; the
   reduced-denominator mechanism locates the collapsed fibre (c=0 resp. c=-1).
2. p=t^3,q=t: coordinates (0,1,0), gcd a unit, fibre p=0 collapsed.
3. (E) and (U1) hold as polynomial identities in mu, m_i, b_(i,z), Delta_z.
4. Disjoint complements + one chosen meridian per branch allow a transitive
   S_4 once a conjugate meridian is added; the orbitwise (L) is load-bearing.
5. Two cusps collapsed to different v-values: punctures over u=1/100 in two
   separate discs; intersection at u^3=1/4, v=1/2 (C/287's example).
6. (T) with A=u-1, B=u(u-1): both sample components collapse over both roots.

None of this certifies the topological or source hypotheses; it is a
mechanism replay plus hypothesis-separation controls.

## First unresolved ancestor and downstream dependence (protocol question 4)

Ancestors: every dependency used is INDEPENDENT-PASS at the scope used
(C/126 via C/201-202; C/251-252; C/262-263; C/267; C/124's monic lemma as
clarified by C/267). No ancestor is unresolved for the stated theorems. The
unresolved items are all APPLICATIONS: (i) producing, for an actual complete
union, a common collapsed point (a,b) or a common-root twist (T); (ii) the
(S-low) consumer needs a rank-two/affine family actually supplied for the
intended member (candidate lines 53-56). Neither is proved here or claimed.

Downstream: `docs/proof-graph.yaml` has no node for this packet; the three
proposed ids are not yet registered, so no reviewed node depends on it.
C/287 lines 81-85 cite section 2 as "already proved at author scope" and
state "It is not a new claim here and is not needed below"; C/288 lines
92-94 confirm that no all-points nontransitivity statement is needed for
C/287 sections 2-4.1, and C/288's component-simple bound (lines 80-89) is
weaker than section 2 (it gives an actual source point only at
component-simple points) but sufficient for its own consumer. C/291-292 do
not cite this packet (their "section 2" is C/291's own). So C/287-288 and
C/291-292 neither rely on nor replace this candidate; C/287 covers a
DIFFERENT case (distinct collapsed values z_i, lines 174-180) by an Euler
budget rather than by one local ball. PLAN section C's reducible endgame may
use C_20260921_COMPLETE_UNION_COLLAPSED_FIBRE only as a scoped consumer for
intersecting unions that actually exhibit a common collapsed fibre.

## Exact scope boundary and non-claims

Valid, after this review, at the stated scope: (S) and (S-low) for the
COMPLETE IRREDUCIBLE nonproper divisor with p nonconstant in the fixed
target coordinate; all-point local nontransitivity for a COMPLETE reduced
union with A1 normalizations under the C/201-202 interface; exclusion of a
COMPLETE union all of whose components collapse over the same u=a to the
same v=b (in particular the common-B family (T)). Not claimed and not proved:
(S) for a component of a union; nontransitivity for a noncomplete divisor or
without the finite-normalization/SNC interface; exclusion when the collapsed
values differ between components (see the two-cusp control); any vertical
component; any statement about mu = 1; any R1/R2 classification, template
production, exceptional-monodromy, special-infinity or universal coverage;
any JC2 or four-identity inverse claim.

## Reopening condition

Reopen if a consumer (a) drops completeness, the A1 normalization, or any
C/201-202 hypothesis (especially full SNC boundary / no isolated omissions,
on which (L) rests); (b) applies (F) or (T) in coordinates where some p_i is
constant or where the collapsed points differ between components; (c) reads
C/124 as a universal-to-member statement rather than the direct monic lemma;
or (d) if C/267, C/263 or C/126 is retracted or rescoped. Otherwise this
review may be reused unchanged for the frozen blob b093a98f.
