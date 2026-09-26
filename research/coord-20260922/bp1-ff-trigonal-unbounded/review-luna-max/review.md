# Independent proof audit: unbounded trigonal full-complement adapter

Date: 2026-09-24.  This is a fresh audit of the packet in `proof.md`; no
author proof, graph status, PLAN entry, commit, or push was changed.

## Verdict and frozen input

**VERDICT: PASS, with the scope below.** The marked full-complement identity
and the all-action inequality (FF) follow from the already independently
reviewed C/244--245 and C/258--260 inputs.  At the complete-divisor scope the
Keller suffix duplicates the already reviewed
`C_20260921_COMPLEX_TWO_CUSP_TRIGONAL_EXCLUSION`; composed with the reviewed
frame-free saturated ledger it also has a legitimate, narrower active-support
extension allowing arbitrary inactive decorations.  That extension requires
the exact contract recorded below.

Frozen input:

* HEAD: `db4744d35a2e2987325f633e423914ca200da924`.
* Uncommitted packet directory digest: `ad72c42f0909758f50fc6340cda2335958c48e2714e6d6cf72a8d5d81a6675c8`.
  This is the SHA-256 of a sorted filename/content-hash manifest of every
  file recursively present in the packet before this review directory was
  created.
* `proof.md` SHA-256:
  `ac93716b8d44ecff3460fc53840610dcd145667e2c771618c4153ca52c1d57bf`.

The packet was untracked at the frozen HEAD; there was no tracked worktree
patch to hash.  Direct source/review hashes used here are:

```text
C/244  14a7f31002af45c8984655d15d608c81e321aab8459ba7abec0b2500152113b7
C/245  0ca1b04e4caf323e4d662b304a5c0718fc910aee3de43bad5996aad6facf27c9
C/258  36167982f0e95ce1c919928a2a5fc79970edba465252871853dbf0ffa45ae3a1
C/259  10c562936f7f4398c167b833f79177e106a656f15a486f2adcaf4740e78b8ef5
C/260  5d56c5becdfd14141cfa4c3015b2fa8224d3d54ae1d91b6aca9c4523bdb772df
C/201  1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
C/202  ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
C/31   426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0
C/126  6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
C3P    b0a9e547fc6162e4561d7e6b2b490e357c3e1eea4606f0e98042a4ead902b8df
C3P-R  f65c6670c2e992ba3986abd21c03ad2899306d9675e3d5d8906f0bd5bbbd747d
FF     07c2a10bea912464160c9b7132cb4fe079c92cc2a7428d9ccce58234bc3e6507
FF-R   7476ff13635cc3593813d8cb809b760db72f60f9a42334aec4cb2467fe91b693
```

The graph records C/244--245, C/258--260, C/201--202, C/126, C3P, and the
frame-free E1/E2 review as `INDEPENDENT-PASS-WITH-SCOPE`.  C/259 reviews the
deformation §§1--3; C/260 reviews its §4 composition.  They are separate
scopes, not author self-review of the new packet.

## Reviewed scope

I checked the parameter rescaling, the complex-to-real marked deformation,
the real corridor through arbitrary ordinary nodes, full affine
Zariski--van Kampen generation, the finite-set support inequality, the
saturated source identity, the all-degree/asymmetric-germ quantifiers, and
the qn1 raw-frame warning.  The concrete balanced and adjacent families were
also compared with the independently reviewed all-
`k`/all-`m` geometry nodes C/214--217 and C/228--231.

## First bad bridge

**None in the new full-complement implication.** Put
`z=-3t/2`; then `p_0(z)=z^3/3-z^2/2=-9p(t)/8`, so this is a lawful affine
parameter/target change.  The exact two-cusp jet locus and its saturated
projective incidence open are the scope of C/258--259.  The labelled relative
resolution includes the infinity line and supplies a marked pair isotopy.
C/244--245 then gives, in one real based frame,

```text
K0=<D,B>,  K1=<B,C0>,  <K0,K1>=G.
```

Pulling this frame back through the labelled pair isotopy gives the same
statement for the original complex curve.  No holomorphic Keller map is
transported to the real member.

For any transitive finite `rho` with `M=rho(B)` nontrivial, set
`A_i=supp rho(K_i)` and `W=supp(M)`.  Since `B` lies in both endpoint
groups, `W` is contained in both `A_i`; since the two groups generate `G`,
transitivity and `mu>1` imply `A_0 union A_1=Omega`.  Therefore

```text
mu <= |A0|+|A1|-|W| = |W|+delta0+delta1,
D_FF = (mu-|W|)-delta0-delta1 <= 0.
```

This is a genuine action-level corollary.  It does not use node disjointness,
an index scan, or a neighbourhood group.

## Source-side contract and exact limitation

The source suffix is sound when read literally through the reviewed
`C_20260923_FRAME_FREE_DEFECT_REDUCTION` E1/E2 interface, not as a fresh
claim about arbitrary retained subsets.  The required contract is:

1. `C` is the complete irreducible **active** support, all normal-index
   greater-than-one missing primes for the source; the complete divisor may
   have arbitrary inactive components.
2. The original finite normalizer and its marked plane are retained.  Fill
   index-one primes in the same normalizer, use `U=Et(pi)`, and let `u` be
   their number.  The reviewed saturation gives `chi_c(U)=1+u`.
3. The generic active meridian action factors through
   `pi_1(C^2\C)` and is transitive, with `M` nonidentity.  `d=mu-|supp(M)|`
   is the saturated `U` fixed-sheet count; it must not be silently replaced
   by the count of points in the original plane `X`.
4. At every ordinary node, the actual source branch-factor/OB rule gives
   disjoint moved supports.  The two smooth node factors have zero defect.
   Arbitrary singular `Y`, residue degrees, infinity type, and inactive
   decorations are allowed exactly as in the reviewed frame-free source
   packet.

Under these hypotheses the reviewed ledger is

```text
w + sum_p delta_p = mu - 1 - u,
d = mu-w,
```

so the two endpoint defects obey `D_FF=d-delta_0-delta_1=1+u>0`.
This contradicts the action-level (FF).  C3P is needed for the original
retained-test transport in C/244--245; it is not the independent reason for
the saturated numerical identity.  The packet's phrase “reviewed saturated
source contract” should be understood with the four points above.

With no inactive decoration, the resulting source conclusion is exactly the
graph node `C_20260921_COMPLEX_TWO_CUSP_TRIGONAL_EXCLUSION`: every coprime
`(3,s)` curve with these two finite unibranch A-even germs and otherwise
nodes is already excluded as a complete irreducible nonproper divisor.  The
new packet's `p=t^3+t^2`, `q'=h p'` carrier is a coordinate-normalized
subclass there, so that part must not be promoted as a duplicate new Keller
exclusion.  If the source is instead allowed arbitrary inactive components,
the composition with the independently reviewed frame-free E1/E2 ledger
does add the active-support extension; it still covers only one irreducible
active component and does not cover multiple active supports.  The genuinely
new group-level deliverable is the all-transitive-action full-group
inequality (FF), with this inactive-decoration extension as its reviewed
source consumer.

## Degree, germ, and family coverage

C/258--260 has no degree cutoff: coprimality gives finite birationality,
the two simple critical parameters give the exact A_(2a), A_(2b) germs for
arbitrary `a,b>=1`, and the residual singularities are required to be
ordinary nodes.  The relative infinity pair has fixed orders `(s-3,s)` and
contact `s`; the infinity marking is included in C/259's reviewed scope.
Thus every degree and germ covered by `proof.md` is covered by the imported
geometry.  The balanced and adjacent iterated-cubic normal forms also have
separate all-index geometry reviews; `check.py` only replays endpoint jets
and does not certify their node classification.

## qn1 raw-frame warning

The warning is accurate in the intended **bare-generator** sense.  A direct
GAP read of `qn1.g` gives the first/last cusp event lists

```text
first: [f3, f3^-1*f2^-1*f1*f2*f3]
last:  [f1, f2]
```

so the two raw endpoint lists have no common *bare* generic-fibre generator.
The conjugated first word of course contains `f1` and `f2` as symbols; the
wording should not be read as saying their symbol supports are disjoint.
The full-complement replay `timeout 110 gap -q rawframe_check.g` exited 0:
qn1--qn5 had no raw-frame transitivity failure through index 7.  The separate
`scan_qn.g` replay also exited 0; qn1 had 29 transitive low-index actions,
zero local-relation failures, zero positive-defect actions, and one displayed
`(*)` action `[mu,d,S]=[4,2,2]`.  These finite scans are controls only.  They
neither refute the syntactic bare-generator warning nor prove an all-index
raw-frame theorem.  Replay output is retained in the packet's existing
`rawframe_check.log`, `scan_qn.log`, and `check.log`; independent captures
were `/tmp/ff-qn1-rawframe-replay.log`, `/tmp/ff-qn-scan-replay.log`, and
`/tmp/ff-check-replay.log`.

## Conditional suffix that survives

The full-group statement (F) and (FF) survive for the exact coprime
two-endpoint/A-even-plus-nodes carrier, at every finite action index.  Under
the four-point saturated active-source contract above, the source contradiction
survives: its complete-divisor instance is inherited from C/260, while its
arbitrary-inactive-decoration instance is the active-support extension just
described.  The concrete balanced/adjacent all-degree families survive at
their separate geometry scopes.

## Unnecessary dependencies and non-claims

For (F)/(FF), C31, C126, C201--202, C3P, and the saturated source packets are
unnecessary; only the marked curve deformation and real full-complement frame
are used.  The GAP and Python files are sanity checks, not proof of the
unbounded theorem.

No claim is made for extra nonordinary finite points, extra endpoint
preimages, noncoprime infinity, reducible/multiple active support, arbitrary
R7 admission, or JC2.  The qn scans do not establish raw-frame failure or
success at all indices.

## Reopening condition

Reopen if C/258 is changed to an unsaturated affine discriminant argument or
drops the labelled relative resolution at infinity; if C/244 is interpreted
as requiring an actual Keller map on the real member; or if an application
uses original-plane retained counts in place of the saturated `U` count or
drops the complete active-support/ordinary-node OB contract.  Tighten the
qn1 sentence if “generic-fibre letter” is intended to mean symbol occurrence
rather than a common bare generator.

## Stable published-source provenance addendum

The earlier recursive packet digest `ad72c42f0909758f50fc6340cda2335958c48e2714e6d6cf72a8d5d81a6675c8`
included ephemeral `*.log` files and `__pycache__/check.cpython-314.pyc`; it
is not the published-source digest.  The exact stable set below was frozen,
with filenames sorted lexicographically, immediately before this addendum:

```text
d11767152d049bf3921432c5ae18a170c86c4182819361038616288bd279d210  check-results.json
beb65eda59505e3aa769b64a32c92ba152175a04c38454653f1305104d1e9c03  check.py
ac93716b8d44ecff3460fc53840610dcd145667e2c771618c4153ca52c1d57bf  proof.md
3884f8000ef296ed771971adb0df4a64cdd37462ae9a24a8e85c903a33942a25  qn1.g
36012714b213a9f899ba20cb6d9529f502ad722e9c47731a85564745055a16e8  qn2.g
2b4cd80629db1827f5fe879ccc7a5c24397453be3f4445b4d8def2ff15e6a6ac  qn3.g
6756b2b1259cea8eced8b11c0776619428c5172550f4bc206102e6536f8b5e9a  qn4.g
db1e864b329d4f5ec023c5fc8c2218c8ec867c65945cfc40e92334b9f9a06967  qn5.g
ab9232fb47f85a58a8b1b7d3e495bfbe910f2d50eec8bf8e122712a60a17c350  rawframe_check.g
928c52dd31e3ec3f15cdec408e8cb3e55ceb6a73f9d1e4c9c0b03445afa0b03b  review-luna-max/review.md
699b946ba3723bd034482fe73bce9f68c7b2434e435ebc0e299274b6ccadb875  scan_qn.g
```

SHA-256 of that sorted manifest: `bdcbe2e8f3866403ed18067afc4189e96030da2d0a1b4a147296744d66377a6f`.
The listed review hash is its pre-addendum hash; the append-only addendum
necessarily changes the review file hash.  The ten author files above are the
published source/results set; the final review hash can be recomputed after
this addendum without changing those author-file hashes.
