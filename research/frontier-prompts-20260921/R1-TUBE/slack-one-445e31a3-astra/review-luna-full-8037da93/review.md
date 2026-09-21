# Independent proof audit — contact-unrestricted `I <= 1` composition

Date: 2026-09-21. Reviewer: fresh Luna proof audit.

This review is confined to the new directory. It does not edit PLAN, the
proof graph, route ledgers, or any author packet. The worktree had unrelated
changes in `scripts/README.md`, `scripts/gate.py`,
`research/r24-common-prefix/global-prefix-verification.json`, and an
unrelated incoming review directory; none was used or modified.

## Frozen input

The audit is frozen at

```text
HEAD = 8037da93d26272159931f4acec7217f89bbd418d
origin/main = 8037da93d26272159931f4acec7217f89bbd418d
```

The packet files and SHA-256 digests at this head are:

| file | SHA-256 |
|---|---|
| `proof.md` | `abd67f4d6ef8652e343b0662a008a28fb1fbca08bde1a308f16398bf3f9b4f93` |
| `01-source-extension.md` | `50f7eaac9a864824dd018b9a301e64c2cf08122ec590de9ba8529f92d1e04d0e` |
| `02-filling-obstruction.md` | `c8944d7b6bb8d86e6aa822eaa53b27ffca00ac3e9b699827b916e448e5e997df` |
| `03-marked-collar-repair.md` | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |
| `review-marked-cap-3bacfcbf/review.md` | `a8eed3eff2939112e0d6cb0346e8c066caa0a27e119e58001dcd73140689278a` |
| `check_slack_one.py` | `0c5506d7edce279011baac3601af84c3ae2d8039aa1275b42392641098b1b6df` |
| `check_marking.py` | `bd9aabf85ccacf6ffcdb7769c957474595ec824f0ddb23e63f76029ac904a50b` |

The principal inherited inputs were read at these current blobs/digests:

| input | Git blob | SHA-256 |
|---|---|---|
| source-equality `proof.md` | `a8558e4c9406377d6f2f6934d29f9a583833ccaf` | `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52` |
| source-equality `local-normalizer.md` | `cd9bb273768f1a657691c8fcca858b40a0bf8102` | `3e0c56e5fe563281174f782cae1d661588ec4e3d21b22236d8e35ecdf0ac2ced` |
| source-equality `global-line-reduction.md` | `f45135d96a8eb8c921cbe779a37d6ff9f3c587cf` | `f0e220e640a72a384d3e4cd0aa27bb039020efd0be15866141af447f6768cf45` |
| source-equality `node-free-exclusion.md` | `477c1dc34ecbdbf5dc4078cb9a020c13ca451f91` | `44121edffac84f0a5ce18981e91e928cff39db8ca89bc83ebcd1585ae17e0085` |
| source-index review | `72afc79a8156e14bacf812cb9314b1f71faa94a1` | `0418272bd6c603598b177519b265059812ad60e49dba023f7a03cd5d669216a1` |
| global-line review | `9137717cd8ff428bff3d9de1b8a032a1e022c0e5` | `5ad0bfccf2dc5c00e7fa37e538b6e37c97e4a4c540abe749a2bec6487ca1d0cc` |
| actual-source interface review C/202 | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| C/287 source packet | `0cdd83ccdd375743d361b5ec4d14ff4182b9513d` | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |

The current packet manifest agrees with all packet file bytes. No uncommitted
packet change was included in this freeze.

## Verdict summary

| scope | verdict | exact boundary |
|---|---|---|
| 01 source extension | `PASS-WITH-SCOPE` | The equality and source-to-local-normalizer extension pass under the reviewed actual-source/C126/C287 hypotheses and the independently reviewed local-cover input. It is not a universal R1 theorem. |
| contact marking and arbitrary finite contacts | `PASS-WITH-SCOPE` | The two smooth branches may have arbitrary contact order, including `e \mid t`; the same connector frame gives two separate Kummer germs. The retained pullback may split, but this does not create a missing prime or a singular normalizer. |
| imported 03 marked cap | `PASS-WITH-SCOPE` | The incoming marked-cap review accepts the repaired construction at SP1--SP4 plus its explicit compactification/marked-end contract. This review does not promote any parent/source interface. |
| 02 filling arithmetic after the congruence correction | `PASS-WITH-SCOPE` | The transfer, orbifold Euler, integral determinant, cone reduction, and both cone-origin cases are consistent conditional on the actual cap package. |
| final `I <= 1` composition | `FAIL WITH SCOPE` | The branchwise arithmetic is valid, but the packet invokes 03 as though 01 had supplied every parent compactification/marked-end premise, and it invokes the unreviewed node-free composition in the no-multibranch branch. The cap review cannot promote these interfaces. |

The first invalid bridge in the full composition is the sentence at
`02-filling-obstruction.md:180--186` that consumes the cap on the output of
01 without carrying the full Section-0 cap contract as a proved dependency.
The no-multibranch branch has a second independent open bridge at
`02-filling-obstruction.md:192--205`: `node-free-exclusion.md` remains an
author/classical-import composition, not an independently reviewed suffix in
this packet.

## 1. 01 source extension

**VERDICT: PASS-WITH-SCOPE.**

The reviewed Sections 1--4 source identity gives, for one irreducible
component,

```text
e = sum a_j f_j,       J = sum (a_j-1) f_j,
c = e-J = sum f_j >= 1,
mu-1 = e + I J - L,    L >= 0.
```

These are actual-source identities, not identities for a permutation
passport. The proof correctly retains unramified missing cycles. For `I=1`,
`J <= e-1` gives `mu <= 2e`. Hence a point with at least three analytic
branches has negative source count. If the multiplicity-two branch shared a
point with a smooth branch, nonnegative source count forces `mu=2e`, then
`J=e-1`, `c=1`, `L=0`, while the same point has defect `J=e-1>0`, a
contradiction. Thus the only multibranch points left are two smooth branches,
and their source count forces

```text
mu=2e, d=e, J=e-1, c=1, L=0.
```

The step `c=1 => one missing prime of residue degree one` is valid because
`c=sum f_j`, not because a special fibre happens to have one point. The
remaining cusp has one source point and the local missing orbit has size
`2e-1`.

The proof also correctly excludes `e=1` using normal generation only to show
that an identity meridian would make the connected complement action trivial;
it does not substitute normal generation for ordinary local generation.

The source-index review supplies the full-germ meridian, orbit, and
orbit-to-defect interfaces at its stated scope. The C/126 branch-separation
review and C/202 actual-source review must remain explicit hypotheses. No
unreviewed conclusion about universal R1, higher `I`, reducible support, or
special infinity is used here.

## 2. Contact marking and arbitrary finite contacts

**VERDICT: PASS-WITH-SCOPE.**

At a contact of two smooth analytic branches, analytic target coordinates
can be chosen as

```text
B_1: V=0,       B_2: V=U^t,       t>=1.
```

The actual C/126 frame assigns each missing local orbit to one distinguished
branch and makes the other branch's meridian normal closure trivial on that
orbit. Quotienting by that normal closure gives the complement of one smooth
branch, whose group is `Z`. Since `c=1` and `mu=2e`, the two distinguished
branch supports are disjoint `e`-cycles partitioning the `2e` sheets. Thus
the two actual local covers are, in the same marked target coordinates,

```text
(u,z) -> (U,V)=(u,z^e),
(u,z) -> (U,V)=(u,u^t+z^e).
```

This is a statement about the full local representations, not only cycle
lengths: the quotient kills the other branch and the finite normal analytic
extension is unique. Both source germs are smooth. Their retained pullbacks
are `z^e=u^t` and `z^e=-u^t`; if `e` divides `t` these can split into `e`
components, but they are retained curves inside the same smooth normalizer,
not new missing primes. No finite contact-order bound or real chamber is
used. The cusp is a separate one-branch local group and is handled by the
reviewed actual local-cover/Artin construction; it is not silently treated
as a smooth contact.

The boundary is exact: this scope still requires one common actual connector
frame and the C/126 full-SNC/no-isolated-omission hypotheses. Rewhiskering
the two branch groups independently would invalidate the conclusion and is
not part of this proof.

## 3. Imported marked-cap repair

**VERDICT: PASS-WITH-SCOPE (imported repair; no parent promotion).**

The incoming independent marked-cap review accepts the repair at its stated
scope. Its frozen candidate was the pre-clarification 03 blob; the current 03
file adds the requested projective-regularity
clarification: in the corner

```text
P/Q = u^(s-r) A0(u) + u^(k+s-r) w^e
```

is regular at `(u,w)=(0,0)`, so `k+s-r>=0`; after shrinking the product
corner the exhaustion is exactly `|Q|^2` there. This addresses the old
whole-corner omission without changing the contract.

The decisive map directions are source-faithful:

```text
X=A2 = Y\M  --pi-->  A2_target,
W=pi^{-1}(Sigma),
eta=u^k w^e,
Mbar\(infinity disk) = Delta ~= D2.
```

The target moving-disk flow fixes `Q` and the labelled `eta`; the logarithmic
source-level flow is zero on the full M corner; the normal disk bundle of
`Delta` replaces `S1 x D2` by `D2 x S1` on that same torus. The slope
calculation then gives

```text
h=(k/e)h0-d0,
lambda=d0-bh0=((r+s-1)/e)m_M-h.
```

The finite retained intersections with `M` are inside the disk cap, not
punctures of it. The cap's `S3` identification is the full-source plumbing
comparison, not a determinant passport.

This pass is strictly conditional on SP1--SP4 and the Section-0
compactification/marked-end hypotheses: smooth `Y`, one reduced `M=A1`, one
residue-one prime, the coprime `(r,s)` frame, a morphism compactification,
one transverse Mbar end, separated marked ends, and the full reduced source
boundary. The incoming review does not certify 01, the parent local
normalizer, the C/126/C287 source interfaces, or the final composition. The
cap therefore cannot be used as evidence that those hypotheses hold for an
arbitrary output of 01.

## 4. 02 filling arithmetic

**VERDICT: PASS-WITH-SCOPE.**

Conditional on the actual marked cap, the transfer equation, Seifert Euler
identity, and integral determinant give

```text
E_fill = mu/(rs)-1/a,
L E_fill = 1-t+sum_i 1/A_i-1/a,
L = |a prod_i A_i E_fill|
```

for an `S3` filling, with `E_fill=0` separately impossible. The orbifold
quotient reduces to at most two genuine cones; with two cones, `gcd(A,B)=1`
is necessary. These are the actual boundary counts with all order-one lifts
retained.

The reduction `a>1` and the zero/one-cone cases is correct. It leaves
`a=1`, `e=L-1`, and exactly two coprime cone orders with

```text
L=2AB-A-B,       E_fill=-1/(AB).
```

For one cone over each target cone, writing `r=Au`, `s=Bv`, the corrected
argument uses the degree equation itself:

```text
B(v+1)=0 mod A,       A(u+1)=0 mod B,
```

not the invalid modular cancellation from the original version. Hence
`u=Bj-1`, `v=Ak-1`, and `j+k=2`, so `j=k=1`. The resulting formulae cannot
satisfy `mu=2e`. If both exceptional lifts come from one target cone, then
`R=AB`, `S=AB-A-B`, and `mu=2e` would imply

```text
(S-2)(AB-3)=4,
```

which has no solution with `A,B>=2`, `gcd(A,B)=1`, and `S>=2`.

The imported T123 transfer/filling identities are used only at their stated
actual exterior scope. This audit verifies the arithmetic and cone cases;
it does not turn an abstract Seifert package into the actual source cap.

## 5. Final `I <= 1` composition

**VERDICT: FAIL WITH SCOPE.**

The author’s branchwise conclusions are valid conditionally:

* If `I=1` and a multibranch point exists, 01 gives the `mu=2e`, one-prime,
  smooth-normalizer, and SP4 data; 02 then excludes the actual cap package
  if the full 03 contract has been established on this source.
* If `I=0` and a multibranch point exists, the reviewed source identity gives
  `mu=e+1`; at a point with at least two smooth branches,
  `n_y=mu-2e<=1-e<0` for `e>=2`.
* If there is no multibranch point, the normalization is a proper bijection,
  so the target is contractible and the separate Lin--Zaidenberg/weighted-
  scaling argument is the appropriate route. It does not use the cap.

The first unsupported composition bridge is the use of 03 at lines 180--186
of 02. 01 proves smoothness of the finite normalizer and, via the imported
affine-normal-surface theorem, `M_red ~= A1`; it does not explicitly prove
the full Section-0 marked compactification contract consumed by 03. The
marked-cap review expressly keeps that contract, the source-line interface,
and the parent local-normalizer/equality inputs separate. Passing the cap
under those hypotheses cannot establish them for the new contact adapter.

The exact repair is a named source-contract adapter, independently reviewed
at the same base revision, proving from the 01 hypotheses (or carrying as
explicit hypotheses) all of:

1. a smooth projective compactification with `pi_bar` a morphism and
   `pi_bar^{-1}(A2)=Y`;
2. a full reduced SNC boundary with `Mbar=P1` meeting it once and
   transversely;
3. separation of the retained marked ends from that corner without changing
   `Y` or any finite contact; and
4. the source-plumbing `S3` and the exact marked torus/framing used in 03.

C/201--202 supplies the general same-source compactification/boundary
interface and C/126 supplies the one-end/separation consequences, but the
composition must cite and preserve those hypotheses explicitly rather than
silently inheriting them from the cap review.

There is a second branch-local open dependency: the no-multibranch case at
lines 192--205 invokes `node-free-exclusion.md`, whose Palka import and
weighted global-generation argument are not independently reviewed in this
composition. A separate review of that exact classical/source adapter is
required before the entire `I<=1` theorem can be promoted. The `I=0` with
multibranch argument does not need the cap or node-free theorem.

### Conditional suffix that survives

The following statement is supported at this audit’s exact scope:

> Under the reviewed C/126/C31/C201--202/C287 interfaces, the current
> contact-unrestricted source extension, and an independently established
> full Section-0 cap contract on the same source, every coprime irreducible
> A1-normalized `I=1` divisor with a multibranch point is excluded by the
> corrected filling arithmetic. The `I=0` multibranch case is excluded by
> the source identity.

This is not a promoted unrestricted R1 producer. No assertion about `I>=2`,
reducible support, special infinity, singular `Y`, multiple missing primes,
or unrestricted JC2 follows.

## Execution and independent oracle

I replayed the packet controls in temporary `/tmp` outputs under Python
3.14.6:

```text
check_slack_one.py  PASS, 72,658 assertions, 9 deliberate mutations
check_marking.py    PASS, 128,691 assertions, 3 deliberate mutations
```

The controls are finite algebra/local-frame checks only; they do not verify
topology, compactification, source realization, or the final composition.

I also ran the independently written
`independent_oracle.py` in this review directory. It uses no packet checker
and independently enumerates 36,411 half-degree cover packages, validates
243,144 source-identity assertions and 312 contact/splitting controls. It
retains two positive `mu != 2e` exterior controls and rejects deliberate
wrong-degree, dropped-cone and wrong-cap-sign mutations. Its SHA-256 is
`dca7bc061b90c26a4e3f23e0b8fe0a4d1bc28bb487188fc9f46346c4fd44a12b`.
The oracle is behavioral evidence for the arithmetic only, not a topology
or source proof.

## Required output fields

VERDICT: `FAIL WITH SCOPE` for the full composition; the component verdicts
are listed above.

REVIEWED SCOPE: 01 source equality/contact extension, arbitrary smooth finite
contacts, current marked-cap repair at its imported SP1--SP4 scope, and 02
Seifert/filling arithmetic after the degree-equation congruence correction.

FIRST BAD BRIDGE: consuming the cap on 01 without an explicit reviewed
Section-0 source-contract adapter; separately, the unreviewed node-free
branch.

EVIDENCE: frozen hashes above, exact local map reconstruction, replayed
author controls, and the independent arithmetic oracle.

REPLACEMENT ARGUMENT: add and review the source-contract adapter, then
separately review `node-free-exclusion.md`; only after both may the scoped
suffix be composed.

CONDITIONAL SUFFIX THAT SURVIVES: the exact coprime irreducible multibranch
`I=1` exclusion and `I=0` multibranch exclusion under those explicit inputs.

UNNECESSARY DEPENDENCIES: no global symmetric/alternating-image suffix is
needed; no ordinary-node assumption or finite contact bound is needed for
01; no arbitrary abstract source or determinant filling is used.

NON-CLAIMS: no unrestricted R1, no `I>=2` result, no reducible or
special-infinity coverage, no actual source counterexample, and no JC2 proof.

REOPENING CONDITION: review the named source-contract adapter and the exact
node-free branch at this frozen revision, or narrow the theorem to the
conditional multibranch `I=1`/`I=0` suffix stated above.
