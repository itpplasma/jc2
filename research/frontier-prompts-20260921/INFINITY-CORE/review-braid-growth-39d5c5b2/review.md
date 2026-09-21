# Independent Luna Max audit: braid-growth marked continuation

21 September 2026. This is a review-only artifact. It does not edit the
candidate, `PLAN.md`, `docs/proof-graph.yaml`, the route ledger, or the idea
ledger.

## Freeze and exact inputs

I refreshed `origin/main` before the audit. The review base is

```text
HEAD = origin/main = ea118a912e1cfb950374ce3def51fba4cc0391b9
```

The candidate was introduced by `39d5c5b2c138da06c39dcdf029a28e5d6f816ad0`.
Its four files are unchanged at the review base. The exact candidate pins are:

```text
proof.md         blob 13cbc911193967c9647d2ed298c1b347df7c8190
                 sha256 db88df2abd1f050504af3b8bcbd15b2e27ff0ca2129f66a6315c4909f07465b7
profile.md       blob 72ff350f4cf32f2ad73e62d6d1def6b08413d055
                 sha256 a872de366bd90388e9f6b950dee3903b3d3564ce541ef7e6754b949b0dd43c97
check_controls.py
                 blob 9e151713c1fedc77e96f14f29e3e500b285f39c9
                 sha256 18c29f897df817e5404f75b2bbe77956122f0529809334ab0ee8d1ba26cd5e34
handoff.md       blob 001fa2d703523a9bebb61dbd3529d4018dae06e5
                 sha256 dcbee6ab0201a489648e444bf7a737bd9478b1a102cfe61327d7330778981cf8
```

The substantive source/review inputs were read at these current hashes:

```text
session-b169.../proof.md                         2da46417f5b7936a913884552c82362e482596108fb2fb606948695b69af5a72
C/forest-local-core-source-euler-20260921.md     bace602c578ce2d35788893056cd5ed50513f3450eb9f31c39322e3dba8a75de
C/300-luna-review-forest-local-core-source-euler.md
                                                   0ac4f9f64f38858784c3efbd00e738bfe0764b9a3cae01a5a5f552b119365187
C/284-heavy-r1-tube-frame-repair.md              0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7
C/285-luna-review-heavy-r1-tube-frame-repair.md  8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5
C/201-actual-keller-source-interface.md          1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
C/202-luna-review-actual-keller-source.md        ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
```

I read `AGENTS.md`, `docs/agent/worker-preamble.md`, the mathematical
workflow, `PLAN.md`, the selected `proof_context` for
`C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER` and its dependencies, and the
marked-continuation entries in `docs/literature.md` and
`docs/literature-statements.yaml`. The imported statements are used only at
their recorded scopes: Campillo--Greuel--Lossen for local flat reduced plane
germs with section, Mather Propositions 7.1/11.1 for compatible control data
and proper stratified submersions, and Helmer--Nanda Theorem 6.2 for a
flag-subordinate Whitney stratification. The registry itself warns that the
global marked-pair and normal-tube adapter is a separate argument.

## Execution and independent algebra oracle

The committed candidate checker was replayed from repository root with

```text
/opt/homebrew/bin/python3 research/frontier-prompts-20260921/INFINITY-CORE/braid-growth-4a1f75f3/check_controls.py
```

It passed its five displayed groups of assertions and reported its stated
limit: no marked topology, restricted seed proof, or Keller realization.

I also wrote and ran the clean-room oracle
`check_profile_independent.py` in this review directory. It reconstructs
`P,Q_delta`, the divided differences and their resultant directly, then
checks the displayed values, both discriminants, `Res(U,V)`, squarefreeness
and degree of `Pi`, the selected derivative determinant, and the infinity
series. It tests exact rational parameters `-1`, `1/7`, and `2`, and two
deliberate mutations (a changed `Q` coefficient and a changed `U` factor).
Command:

```text
/opt/homebrew/bin/python3 research/frontier-prompts-20260921/INFINITY-CORE/review-braid-growth-39d5c5b2/check_profile_independent.py
```

The oracle passed 20 exact identities/controls and printed
`INDEPENDENT_PROFILE_ORACLE_OK`. This is an algebra oracle only; it does not
certify the topology or a source application. No repository-wide gate was
run because the worker scope forbids writes outside this directory.
The oracle's SHA-256 at this freeze is
`9c0987bad42ea4303fa5e8084c309df2b272c46f7be622dbc88c56ec10412941`.

## Per-scope verdicts

| scope | verdict | effective status |
|---|---|---|
| based van Kampen quotient `Q` | `PASS-WITH-SCOPE` | exact conditional quotient statement |
| resultant, finite profile, infinity and A4 control | `PASS-WITH-SCOPE` | independently replayed algebra; no generation |
| local equisingularity to global marked normal-tube continuation | `FAIL WITH SCOPE` | author adapter remains unreviewed/unsupported |
| original restricted `delta=-1` hub seed | `FAIL WITH SCOPE` for the full seed claim | author-level, not refuted; cap/source-frame bridge remains open |
| C/300 applicability | `PASS-WITH-SCOPE` | valid only after actual same-tube generation is supplied |

The overall proof-audit verdict is therefore **`FAIL WITH SCOPE`**. The
cofinite exclusion is not an independent PASS: it remains conditional on
both the marked-tube adapter and the restricted seed.

## 1. Based quotient `Q`

Let `f(x,y)` be the reduced monic degree-`N` equation of the fixed affine
curve, let `D` be its finite discriminant support, and let `F_N` be the based
punctured-fibre group. Monicity gives a curve-free section over every compact
base disk after choosing a sufficiently large constant `y` coordinate. Over
the punctured disk, van Kampen gives the fibre group together with base-loop
generators and their actual Artin actions. Restoring each exceptional fibre
contracts the corresponding base loop through that same section, so the
relations are

```text
J = normal closure { beta_j(u) u^(-1) : u in F_N, j in D },
q : F_N -> F_N/J.
```

The base is the affine `x`-line, hence compact loops and homotopies lie in a
large disk and no projective-infinity relation is added to this affine
calculation. Thus the fibre inclusion identifies `F_N/J` with the affine
complement group, and for every actual base loop `w`,

```text
q beta_w = q,                 q(beta_w(A)) = q(A)
```

for every subgroup `A` of `F_N`. The implication is equality of subgroup
*images in the quotient*. It is not equality in `F_N`, an isotopy of a
fibre disk, or a statement about an arbitrary pure braid. The candidate
correctly preserves this distinction. Its `S_3` control is valid: the pure
braid `sigma^4` changes the generated subgroup with an acquired hub while
preserving meridian conjugacy types.

For this family, the independent finite-birational argument is also sound:
if a nontrivial right factor had degree `k`, then `k | gcd(6,9)`, so `k=3`.
The local degree four of `P` at zero forces a quadratic-after-cubic
composition with cubic critical points in ratio `2/3`; the actual nonzero
critical points are `+sqrt(2/3),-sqrt(2/3)`, ratio `-1`. Hence the implicit
equation is reduced and monic of degree six in `y`, so `Q` applies literally.
This result does not repair the endpoint braid/source-tube gap.

## 2. Exact finite and infinity profile

The clean-room oracle independently confirms the candidate's identities

```text
Res_t(A,D) = (3s^2-2)^2 U_delta(s^2)V_delta(s^2)/2^30,
Disc(U), Disc(V), Res(U,V), and Pi(delta),
```

including `deg Pi=13` and `gcd(Pi,Pi')=1`. Outside `Pi=0`, the leading
coefficient, endpoint values, discriminants, and pairwise resultant imply
that `U` and `V` have degrees `4,6`, simple disjoint roots, none at `0` or
`2/3`. Thus the divided-difference resultant has exactly two double roots
at `s=+/-sqrt(2/3)` and twenty simple roots.

At a simple residual root `s_0`, the partner roots of `P(t)=P(s)` are
holomorphic because neither branch is a projection-critical selected point
or the central point. A factor is

```text
Q(t_j(s))-Q(s),
```

and its derivative is

```text
Q'(t_0)P'(s_0)/P'(t_0)-Q'(s_0).
```

Simplicity forces exactly one partner and a nonzero tangent determinant.
Therefore each residual collision is an ordinary node; a third branch or
tangency would give a multiple resultant root. The twenty normalization roots
pair into ten nodes. Together with the two selected A2 cusps, the smooth
central selected point, and the unique infinity branch, this is a complete
finite profile outside `Pi`, not merely a genus prediction.

At infinity, with `t=1/s`, `x=P/Q`, and `zeta=1/Q`, the oracle obtains

```text
zeta+x^3+(2*delta+15/32)x^5
  = -3*delta*t^17 + (9/256-35*delta/4)t^19 + O(t^21),
zeta = t^9 + O(t^11).
```

For `delta != 0` this is one branch of type `(3,17)` with line contact
nine. At `delta=0` the first transverse order becomes nineteen, which is
why zero belongs to the sufficient envelope. The arithmetic-genus check
`28 = 10*1 + 2*1 + (3-1)(17-1)/2` is consistent but was not used as the
completeness proof.

The exact mutation at `delta=45/64` is also real: the endpoint tangent
determinant vanishes, the selected jets have primitive type `(2,5)` (A4),
and the critical-fibre gcd gives one normalization preimage at each endpoint.
Thus the A4 point remains component-simple and is eligible for the reviewed
C/300 source consumer, but it is a genuine marked-profile wall. It cannot be
crossed by the claimed constant-profile continuation. Likewise
`delta=-3/64` is a central `(4,3)` wall. Neither wall is evidence for a
Keller source or a source exclusion.

This scope is `PASS-WITH-SCOPE` only for the exact algebra/profile adapter.
It supplies no ambient isotopy, disk/cap attachment, subgroup generation, or
specialization across a wall.

## 3. Marked equisingularity, ambient isotopy, and tube transport

The cited literature is imported at the right local scopes, but the
candidate's global bridge is not proved at the required based strength.
Campillo--Greuel--Lossen gives local equisingularity for flat reduced germs
with section; it does not by itself glue the finite germs, the infinity-line
pair, and the complement connector diagram. Helmer--Nanda gives existence of
a compatible Whitney stratification, and Mather gives local triviality/control
data for a proper stratified submersion. The packet still has to construct
the following objects and verifications:

1. A relative simultaneous resolution or an explicitly compatible
   stratification of the complete projective pair, including the infinity
   line, every selected section, a complement basepoint, and the compact
   portions of the normal tube/connector paths.
2. Flatness/reducedness and stratumwise submersion after removing a finite
   parameter set, including the resolved boundary and all marked local
   neighborhoods. The observation that each algebraic stratum has finitely
   many critical values is useful, but does not itself provide this complete
   relative control-data construction.
3. An ambient marked isotopy, rather than only an abstract local triviality of
   the stratified pair, followed by a relative tubular-straightening argument
   showing that the transported connector paths are in one *actual normal
   circle tube* over the smooth curve. A generic radial retraction can change
   based paths or cross the curve unless the compact tube, collars, and
   endpoint charts are controlled simultaneously.

The sentence that control data “can transport such normal tubes,” followed by
the radial-retraction alternative, is exactly the load-bearing step needed by
C/300/C284--285 and is not a proof of it. The candidate's quotient `Q` cannot
fill this gap: the endpoint correction need not be an actual base-loop
monodromy. This is not a refutation of the claimed continuation; it is an
unresolved adapter, so the verdict for this scope is `FAIL WITH SCOPE`.

An exact repair would be a relative simultaneous-resolution proof: on each
short parameter interval resolve the fixed nodes, A2 germs, and the `(3,17)`
branch with its line contact; construct a vector field tangent to every
resolved marked divisor and section; integrate it in the compact projective
surface; descend through the labelled blowdowns; and explicitly transport the
basepoint, local balls, normal circle bundle, and finite connector paths.
Alternatively, a direct based braid calculation proving each endpoint
correction lies in `H N_G(K)` would repair the original approach. Neither
replacement is present in the frozen candidate.

## 4. The restricted `delta=-1` seed

I read the original restricted author file
`session-b169331c-noncyclic-complex/proof.md`, excluding the failed
`all-but-four.md` equal-label endpoint refinement. The value `delta=-1` lies
in the author's first real domain `Re(delta)<=-1/2`. At this value

```text
Q'_{-1}(0) = 61/32 != 0,
```

so the central hub is smooth and its local image is cyclic. The displayed
ratio identities and strict margins in the author checker imply, on the real
interval `0<x<4/27`, that the two outer real ordinates strictly contain the
two inner real ordinates, while the two imaginary ordinates remain off the
real attachment chords. The four-sheet central hub and the intended
two-puncture endpoint clusters are therefore plausible at this exact seed;
the pure-braid counterexample does not by itself retract this literal real
corridor.

However, the original file's Section 7 still *asserts* that the central disk
and the two endpoint disks have the required one-inner-puncture overlaps and
that the resulting fibre stems can be replaced by the actual normal-tube
connectors. The exact checker records no topology, cap construction,
van-Kampen subgroup generation, or source-frame comparison. The earlier
endpoint audit likewise preserved this restricted packet only as an
author-level conditional result. I found no algebraic counterexample at
`delta=-1`, but I cannot independently promote the full seed from the
displayed assertions.

Accordingly the full seed verdict is `FAIL WITH SCOPE` as a proof audit, with
effective status **AUTHOR-PROOF / UNREVIEWED**, not `REFUTED`. Its safe
conditional suffix is:

```text
literal real cap overlaps and actual common-tube connectors
  => the group-valued hub supplies the fibre generation;
reviewed C/284--285/C/300 source transport and Euler data
  => the Keller-source contradiction.
```

This keeps the seed distinct from the profile adapter and does not let a
profile PASS promote it.

## 5. Unchanged C/300 applicability

For `delta` outside the algebraic envelope, the selected central point and
the two endpoint points are distinct and have one normalization preimage;
the single-component incidence graph is a star, hence a forest. The actual
source interface C/201--202 and the common-tube transport C/284--285 are
reviewed at exactly the hypotheses consumed by C/300. Therefore, if the
three local groups are actually generated with those connectors, C/300's
fixed-sheet conclusion applies and contradicts a connected transitive
`mu>1` source action. No projection degree `N=6` is substituted for `mu`.

At `delta=45/64`, the selected endpoints are A4 but remain unibranch,
component-simple, and uniquely normalized, so the C/300 *consumer* remains
eligible. The missing input there is still generation, not source Euler.
At the other profile walls no generic continuation conclusion is available.

## Proof-audit handoff

```text
VERDICT: FAIL WITH SCOPE
REVIEWED SCOPE: frozen braid-growth packet at main ea118a9; exact Q,
  finite/infinity profile, marked-isotopy/tube adapter, delta=-1 seed, and
  C/300 applicability.
FIRST BAD BRIDGE: the claimed passage from local equisingularity plus a
  Whitney/Mather trivialization to one actual marked normal-tube connector
  diagram; the delta=-1 cap/source-frame construction is separately still
  author-level.
EVIDENCE: independent exact resultant/discriminant/infinity replay passes;
  CGL/Mather/HN scopes read; the packet does not construct the required
  relative tube/isotopy data; the seed checker explicitly omits its topology.
REPLACEMENT ARGUMENT: none complete in the frozen packet. Use an explicit
  simultaneous-resolution/vector-field/tube proof or a certified
  H N_G(K) endpoint-braid membership argument.
CONDITIONAL SUFFIX THAT SURVIVES: Q in the affine quotient; the complete
  finite/infinity profile outside Pi; C/300's source consumer once actual
  same-tube generation is supplied; the literal delta=-1 real inequalities
  conditional on caps/connectors.
UNNECESSARY DEPENDENCIES: the quotient Q is not needed for the profile
  algebra; C/300 does not prove generation; genus arithmetic is a check only.
NON-CLAIMS: no AB4, no generic-to-special generation, no special-parameter
  exclusion, no universal special-infinity theorem, no Keller counterexample,
  and no unrestricted JC2 conclusion.
REOPENING CONDITION: add and independently review the relative marked-tube
  transport (or based braid membership) and an exact delta=-1 cap/source
  generation proof; then audit the cofinite composition again.
```

No commit or push was made. The only new file besides this report is the
independent oracle in this review directory.
