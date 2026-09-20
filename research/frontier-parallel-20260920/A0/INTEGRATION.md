# A0 integration record — source adapters, not a terminal contradiction

20 September 2026. **All new mathematical results in this directory remain
AUTHOR-PROOF pending fresh independent Luna review.**

Pre-write live main: `cc46c7fbacfe8883fdf34857dca2f3637542cc21`.
Only research/frontier-parallel-20260920/A0/ was written. Shared plans,
proof graphs, route ledgers, literature files and historical reviews were NOT
changed. The proposals below are for integration after review, not promotions.

## 1. Actual mathematical delivery

A0-01 constructs the actual source-degree filtration and its finite normalized
order. A0-02 derives its exact trace/codifferent growth and the valid shifted
Keller derivation adapter. A0-03 identifies the full normalization quotient,
embeds the literal M1 witness as a nonzero intrinsic torsion class, and proves
an all-order pole producer with ORIGINAL POLYNOMIAL MONOMIAL witnesses.

The central formulas, for an actual target DVR and all sufficiently large d,
are

    F_d=ell^d O_h,
    length_R(F_d/S)=d*charge_h-epsilon_h,
    ord_h disc(F_d)=Delta_h+2epsilon_h-2d*charge_h,
    T/S ~= (K/R)^(missing_rank_h),
    ceil(k/sigma_h)<=d_h(k)<=c+ceil(k/sigma_h),  k>=1.

Here charge_h=sum f_i*a_i, missing_rank_h=sum_(a_i>0) e_i*f_i,
sigma_h=max a_i/e_i, and a_i=max(0,-v_i(x),-v_i(y)). The integer c is chosen
once from polynomial A-module generators of the finite normalization and
works for every h. The threshold d_h(k) uses actual source monomials with
trace pole order AT LEAST k, not arbitrary local functions.

These results do not merely repeat M1's regular-trace equivalence. They supply
a full source-to-normalization/lattice/module adapter, exact finite-order
stabilization and a quantitative arbitrary-order producer. They cover every
valuation sign and cancellation class; no common-power, negative-weight,
constant-residue, or both-polar branch was removed by an initial-term argument.

They also do NOT close A0. No independent Keller argument excludes the
computed growth or annihilates the nonzero class. In particular, none of A0,
B0, C0, E_GENERIC or E_SPECIAL is marked solved by this packet.

## 2. Exact dependency change proposed

The first incorrect objection in the earlier trace-lattice author note AND its
Luna review is the claimed failure of Cbar subset B. The inclusion is valid:
a Cbar element is integral over A subset B, lies in Frac(B), and B is normal.
The converse inclusion is not claimed. M1 already uses the correct localized
version. A0-01 adds the uniform degree adapter and explicit finite order.

Suggested child nodes, all initially AUTHOR-PROOF:

| Suggested identifier | Exact content | Logical inputs |
|---|---|---|
| A0_SOURCE_NORMALIZER_FINITE_ORDER | Uniform source-degree comparison; finite order and conductor; exact stabilization | Actual normal polynomial source and finite separable normalization |
| A0_SOURCE_TRACE_GROWTH | Trace-dual bounds, exact discriminant slope and trace-image slope | Previous child and finite DVR trace linear algebra |
| A0_KELLER_SHIFTED_DUALITY | D_U F_d subset F_(d+r_U) and the reverse shifted-dual inclusion | J(P,Q)=1 on the original B; trace duality |
| A0_NORMALIZATION_QUOTIENT_CLASS | T=S[1/a], full intrinsic torsion module and nonzero literal M1 class | Source adapter; reviewed M1 for the choice of its witness |
| A0_ALL_ORDER_MONOMIAL_POLES | ceil(k/sigma)<=d_h(k)<=c+ceil(k/sigma), with actual B-monomials | Source comparison and trace-ideal calculation |
| A0_EXPONENTIAL_LOCALIZATION_CONTROL | Polynomial twisted acyclicity fails to transfer to target localization, even for the identity map | Explicit closed nonexact one-form and rational pole calculation |

The universal source-to-lattice and source-to-N_h adapters are removed as
unproved dependencies of THESE mechanisms, subject to fresh review. The
independent annihilation/growth contradiction remains the first missing step.
The native-pencil-to-INTRINSIC-RELATIVE-DE-RHAM adapter of the dilation note
has NOT been supplied: N_h=T/S is a different module.

Keep the following statuses unchanged:

- R30_POSITIVE_BRANCH_TRACE_KELLER_GAP: OPEN.
- R30_POSITIVE_BRANCH_TRACE_SMOOTH_DIVISOR_OBSTRUCTION: REFUTED at its reviewed
  one-axis top-form scope.
- R30_A0_DILATION_TORSION_CANDIDATE: conditional, not a contradiction.
- The old filtered-codifferent CLOSURE: FAIL remains valid, although its
  objection to the normalization inclusion needs correction.

No top-level red parent is removed. A0 is narrowed by universal adapters and
quantified producers, not by asserting that regular traces imply finiteness.

## 3. Mechanisms actually pursued and exact failure points

1. The corrected finite-normalization route reaches exact source and dual
   lattices, but ordinary differentiation does not preserve the normalizer
   or codifferent. The valid replacement is shifted duality, not strict
   h-adic contraction. The u=t^2 calculation is retained.
2. The materially different exponential route supplies a real contraction on
   C[ell,z]. On R=C[x,y]_(x), however, dx/(1-x) is a closed nonexact one-form
   for d+lambda*dx wedge. Its exactness would require a rational solution of
   (partial_x+lambda)f=1/(1-x), ruled out by its pole at x=1. This is an H^1
   calculation, NOT a revived pure-pole top-form obstruction.
3. The full normalization quotient provides an actual nonzero M1 class and
   every torsion level, but no Keller connection on that quotient is automatic
   because its denominator submodule S is not known to be stable. The quotient
   is explicitly non-finitely-generated if missing branches exist. An unbounded
   torsion tower is therefore expected, not contradictory.

The precise remaining demand is a new original-plane Keller identity that
annihilates the constructed class, or an independently proved incompatibility
with the exact source-degree growth. A source-global complex would have to
carry BOTH the polynomial contraction and the polar class. No such common
complex has been constructed here. Rephrasing this demand as charge_h=0,
sublinear growth, or torsion boundedness would not itself be progress.

## 4. Exact all-m normalization control and finite replay specification

The following strengthens the control calculations in A0-01/A0-02 and supplies
fully specified expected values, not execution receipts.

For F_m=(x,xy^m+y), m>=2, put u=x, v=xy^m+y and R=C[u,v]_(u). Since v is a
unit in R, with a=1/y the actual normalization is

    S=R[a],   v*a^m-a^(m-1)-u=0.                                (C1)

Indeed this is a finite degree-m domain in L; modulo u its two primes are
(a) and (v*a-1). At the first one, u=a^(m-1)(v*a-1), so a is a uniformizer,
e=m-1 and f=1. At the second, the root is simple, with e=f=1. Both local
rings are regular DVRs, so this finite algebra is the normalization. The first
prime is missing and the second retained. Thus

    charge_u=1, missing_rank_u=m-1, sigma_u=1/(m-1), Delta_u=m-2.

Here ell=y, and a^d F_d is the R-span of 1,a,...,a^d. Therefore, for d>=m-1,

    O_u=S, epsilon_u=0,
    F_d=y^d S,
    length_R(F_d/S)=d,
    ord_u disc(F_d)=m-2-2d.                                     (C2)

For d<m-1 the lower power traces vanish, while for d>=m-1 the trace-ideal
formula applies to F_d=I^d. It follows for every d>=0 that

    Tr(F_d)=u^(-floor(d/(m-1)))R,
    d_u(k)=(m-1)k,   length_R N_u[u^k]=(m-1)k.                  (C3)

This is an all-m exact source control with ZERO normalization defect and
persistent poles. Its Jacobian is 1+m*x*y^(m-1), not a nonzero constant.
In the normalized chart that Jacobian is m*v*a-(m-1), a unit at both primes
over u=0. Thus source etaleness localized at this one divisor is also
insufficient: the original GLOBAL polynomial Keller hypothesis matters.

For a finite Luna replay, take m=2,...,8, k=1,...,4, and d=m-1,...,m+4.
Check (C1)–(C3), keeping charge, missing rank and maximum slope separate.
A particularly small exact matrix check at m=2 uses the basis 1,y:

    M_y = [[0,v/u],[1,-1/u]],
    p_0=2, p_1=-1/u,
    p_n=-(1/u)p_(n-1)+(v/u)p_(n-2).

For d>=1, F_d has basis y^(d-1),y^d and the Gram determinant is exactly

    v^(2d-2)*(1+4*u*v)/u^(2d).

For general m, use the companion matrix of T^m+(1/u)T-v/u; Newton sums give
p_j=0 for 1<=j<=m-2 and p_(m-1)=-(m-1)/u. The leading coefficient at u^(-k)
of p_(k(m-1)) is (-1)^k*(m-1). These are finite exact test targets, not a
bounded substitute for the proofs in the packets.

Required mutations to reject:

- multiply charge by e_i (fails the m>=3 discriminant slope);
- replace N_h[h^k] by N_h/h^k N_h (the latter is zero);
- treat N_h tensor Rhat as its h-adic completion (they differ);
- delete both source axes in a nodal chart and still invoke the retained-sheet
  premise;
- use only x,y on the localized exact-Keller control at U=-1/4, ignoring
  the extra generator (x-2)^(-1);
- interpret finite conductor or O_h=S as boundedness of the unscaled F_d.

The P-only control P=x+x^2y, localized exact-J=1 family, and polynomial
identity/triangular automorphism controls are recorded in A0-02/A0-03 with
their separate scopes. No two-coordinate Keller conclusion is inferred from
that P-only submersion.

## 5. Concurrent work checked, but not assumed

The C0 packet
research/frontier-parallel-20260920/C0/01-nodal-trace-image-and-point-defect.md
was read at `2d9904f88ac643205c9c8318e808a94f81ef49f6`, blob
`10e3ab3b5bc000f20afec48d5a79f258e7cbb9a4`.
It remains an AUTHOR-PROOF input of another lane, not a theorem imported here.
Its additive nodal trace image is compatible with this packet: a height-one
pole producer does not produce 1/(uv) at a node, and traces are never assumed
multiplicatively closed. No bound on preimages of all global C0 numerator
ideals is derived from our pointwise monomial-production theorem.

The dicritical terminality countercontrol 190 was read at
`9bb084063710bc6f58dba2f2850232ec18a80c4b`, blob
`685328bdd5f8a60fa740ab43040f407f23a426de`. We make no terminality or
minimal-compactification assumption, so no proof step depends on its rejected
bridge. B0/D0/E packet additions found by the successive comparisons were
preserved, not edited or promoted.

## 6. Read provenance

Initial ACTUAL main: `f18ef30dd71a1b213d1c99669025e546682a2992`.
The following core mathematical files were read there and were unchanged in
the subsequent compared dependency snapshots:

| File under research/r30-general-polar-rules/ | Blob SHA |
|---|---|
| 151-quasi-finite-trace-dichotomy-author.md | d00be87d0b5e963e4f42f841c371f516cd681504 |
| 153-quasi-finite-trace-dichotomy-review/153-quasi-finite-trace-dichotomy-review.md | 53fb0fabcb6b0ee59e57255674fb3986fd5461da |
| 139-positive-branch-trace-keller-review/139-positive-branch-trace-keller-review.md | 80a8dee0e2784bc932b45764a11ab89f321df8b4 |
| 139-positive-branch-trace-keller-review/139-positive-branch-trace-keller-luna-review.md | fab27f487a09b69030cf3343dfebde7c92e47ba6 |
| frontier-trace-lattice-20260920/01-filtered-codifferent-author.md | 7da62d6be70f6e24a6e0ccd9c121ad11fce1aa22 |
| frontier-trace-lattice-20260920/review-20260920-luna-filtered-codifferent.md | 6a277f12a93e9bffc96181b7eedbf9e49ba9cd5a |
| frontier-a0-dilation-torsion-20260920/01-dilation-torsion-scoped.md | 05d5da3f2aa00c9f1fc37dc91e40c390a1962565 |

The independent 139 review was fetched explicitly at the later 076a0f07
snapshot after its path was discovered in the graph; the blob is unchanged.
The dilation directory's scoped file contains its current review status.

Instructions, target and dependency records read:

- AGENTS.md, initially and after the instruction change at 076a0f07; updated
  blob 217cf8f66365276e5eff60672d8a1f8d29a83606.
- research/AGENTS.md, blob 5de1871bb05fd64de7cf352d0742629bc26c295c.
- docs/target.md, blob de4fa08a07b74bb7659891830e1619e69a063f3c.
- PLAN.md, initially, at 076a0f07 and its red-parent slice at f75267aa;
  latest of these blobs 000ba703d4ddd43fd20c0b0eced05786bc2d7088.
- docs/agent/research-workflow.md, initially and its changed execution/routing
  section at 076a0f07; updated blob 9807817c1cfa9e23a0fc826edcea55bac8499239.
- docs/proof-graph.yaml, actual A0/M1/139/dilation and neighboring trace slices
  at 076a0f07, blob 0d8c4bbfc0dc4a21c336f4c6e25ab5d6375f16cd. Later compared
  graph additions concerned the unrelated index-four boundary review.
- docs/route-ledger.md, current triage/control slices at 076a0f07 and 4c2c34bb;
  latter blob ed146f0dc46d427a0dd16ad338c77243304fd265.
- docs/literature.md, docs/literature-statements.yaml, and
  docs/state-of-art-and-novelty.md, relevant opening/classical/novelty records
  at 076a0f07. The latter two blobs were
  4c6baa2430781d9af28eb642dd8b0f8d70037c5c and
  299bc180985b193dc39933c4f1cc4d33524ec9c3 respectively.

Directories and trees were used to discover the current review paths and to
check that no deeper AGENTS file governed this initially absent lane directory.
No repository-presence-to-proof-status inference was used.

## 7. Synchronization and actual writes

Actual main snapshots resolved during the run, with successive comparisons:

    f18ef30dd71a1b213d1c99669025e546682a2992
    076a0f07d7518979653a4f3c4bd3792e2e6ba3ce
    f75267aac48e56b897dedabbc36a7f326c94c24a
    42f6235bce4fc6b8fb67df10d618f833f824d8d1
    72c138c322007c263042350196efa5e2219c4039
    2d9904f88ac643205c9c8318e808a94f81ef49f6
    9bb084063710bc6f58dba2f2850232ec18a80c4b
    87802390459787e3087105f937149e2b8cb41c16
    3b4a526240e57ff1d476112feed070b115109ccf
    4c2c34bb715d7e035bb3122b1beec1a4ed099faf
    cc46c7fbacfe8883fdf34857dca2f3637542cc21

The GitHub contents API commits against the server's current main. Other
writers advanced main between some reads and writes. Their edits were retained;
actual parents were fetched and the containing intervals compared afterward.

| Actual author commit | File/action | Remotely recorded parent |
|---|---|---|
| 72c138c322007c263042350196efa5e2219c4039 | Create A0-01 | 4be7a4b729c7ea48ca6658e5369688996d63ce93 |
| 2d9904f88ac643205c9c8318e808a94f81ef49f6 | Create A0-02 | dd8c97e6526291f5e6261933c8b870b37de99201 |
| 7b0ad2a0e3afb820ac23a9756c48674bd8ed4d9c | Clarify Js subset J in A0-02, with fresh blob SHA | d09f727b6c8e96ef8134da2aa52d56a92b98d813 |
| b9f8d3b956b8cb9ae30d0ece1be9a58f13678727 | Create A0-03 | d85694ce68e8649e67ae85e03ad798e7518a4db4 |

The three mathematical files were fetched back remotely at their author
commits. Current blobs before this integration write:

    A0-01: 327f9c10240cecbfe494075a2a5c886077ccc93b
    A0-02: 0a7fb1a475e4f9bb5b1be543574dcef7c5423855
    A0-03: 857b90c5af1eae52552100eae48de15dabb96aa2

This integration file's own commit and the final main refresh are reported in
the accompanying response rather than inserted self-referentially here.
No branch was reset, no force push was used, and no shared dashboard was written.

## 8. Literature, novelty and execution limits

Primary HTML statements checked: Stacks tags 032L (finite separable
normalization over a normal Noetherian domain), 0BVH (finite locally free trace
pairing/discriminant), 0BTC (different/codifferent), and 09E9 (tameness in
residue characteristic zero). Exact hypotheses and the limits of their use
are recorded in A0-01/A0-02. No JC theorem is imported from an abstract, and
no literature source supplies the missing annihilation theorem.

Normalization inclusion, DVR trace duality and divisible-torsion classification
are classical ingredients. The combined source-degree stabilization and
monomial-production formulations have unresolved historical novelty. The
appropriate status is AUTHOR-PROOF / NOVELTY-UNRESOLVED, not a claimed new
unrestricted Keller case. Proposed literature-record additions are confined
to this note because shared files are outside the authorized write scope.

A local Git clone was attempted and failed with a github.com DNS-resolution
error. No complete local checkout was available. The GitHub connector supplied
all live reads, contents writes, and remote verification. No CAS script,
repository gate, Lean proof, local model, independent reviewer, or background
job was run. The exact identities above are author proofs and finite replay
specifications, not invented execution receipts. Existing reviewed repository
receipts are not claimed as fresh executions of these packets.
