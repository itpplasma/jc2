# Source-to-cap contract adapter audit

21 September 2026. Independent bounded audit by the cap-contract worker.
This packet is review evidence only. It does not edit PLAN, the proof graph,
the route ledgers, or the author packets.

## Frozen revision and inputs

The audit is frozen at

```text
HEAD = 694ae756d04457bb92500c478fb4c35dc8f65fe1
origin/main = 694ae756d04457bb92500c478fb4c35dc8f65fe1
```

The worktree already contained unrelated changes in
`scripts/README.md`, `scripts/gate.py`,
`research/r24-common-prefix/global-prefix-verification.json`, and an
unrelated incoming Route-A review directory. None was used or modified.

The principal source blobs and SHA-256 digests are:

| input | Git blob | SHA-256 |
|---|---|---|
| C/126 branch separation | `ee7313cd1d7a4da094d91d0278128519ec0edad7` | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| C/201 actual-source interface | `6b172e8fac3217a752b022708681d8a88e5a352f` | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| C/202 interface review | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| C/287 source-core budget | `0cdd83ccdd375743d361b5ec4d14ff4182b9513d` | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |
| C/288 review | `db6f86eafde5aef79f1e3ad05f3a415339578f3e` | `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7` |
| source-extension 01 | `529ff685c31791fc422416e1b77c0643c2bcca6f` | `50f7eaac9a864824dd018b9a301e64c2cf08122ec590de9ba8529f92d1e04d0e` |
| source-extension/full composition review | `2ece5022abf3eec6fd01d6fb119874c88eedbbbe` | `4a75a08f183606c093c358a87f1317ac4f3b9a496fca775f40dc1862a80f62cf` |
| source-equality proof | `a8558e4c9406377d6f2f6934d29f9a583833ccaf` | `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52` |
| source-line theorem | `f45135d96a8eb8c921cbe779a37d6ff9f3c587cf` | `f0e220e640a72a384d3e4cd0aa27bb039020efd0be15866141af447f6768cf45` |
| source-line review | `9137717cd8ff428bff3d9de1b8a032a1e022c0e5` | `5ad0bfccf2dc5c00e7fa37e538b6e37c97e4a4c540abe749a2bec6487ca1d0cc` |
| cap Section 0 | `d0e458e2b18374ae5333b21acf825d74c21951d4` | `682b653b8dc8e793ce60ec3dcfae37f0582b6d7aa9be573c5fb49ef85058197a` |
| marked-collar repair 03 | `4f3d8b9abbc09422841352518a76fb8d767dc6fa` | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |
| marked-cap review | `85a88990c735966c2bc6f7b3afc312080229e74a` | `a8eed3eff2939112e0d6cb0346e8c066caa0a27e119e58001dcd73140689278a` |

The C/201--202 and C/126 reviews are scoped interface passes. C/287--288
is used only through its reviewed original-source ledger; it is not treated
as a compactification theorem. The source-extension review is a
`PASS-WITH-SCOPE` for the equality/contact package, while its full filling
composition was explicitly rejected for silently consuming the cap contract.

## Verdict

**REPAIR-WITH-SCOPE.** The missing source-contract adapter can be proved from
the frozen actual-source inputs, but it is not already present as a composed
lemma in those packets. The replacement lemma below supplies the required
compactification, one-ended boundary, retained-end separation, source
plumbing, and local `Q` marking. It is an author-level adapter awaiting a
fresh independent review; no upstream status is promoted by this file.

There is no fatal obstruction at the stated equality scope. The first gap in
the existing `I<=1` composition is exactly the absence of this named adapter,
not the marked-cap construction or its filling arithmetic.

## Exact source scope consumed

Assume the `I=1` multibranch branch of the reviewed source-extension package:

* the complete irreducible divisor has a finite birational normalization
  `(p(t),q(t))` with coprime monic degrees `2 <= r < s`;
* the original finite normalization `pi:Y -> A2` is smooth;
* `Y minus X` is one reduced prime `M`, its normalized residue degree over
  the divisor is one, and its generic normal index is `e >= 2`;
* the source-line theorem has removed the odd cusp exponent, so `M` is
  actually `A1` and the surviving finite cusp has exponent `v=1`;
* the actual connected complement action has the one common fixed sheet
  required by SP4.

The first four bullets are the reviewed/source-extension and source-line
outputs. Their equality identities use C/126, C/201--202 and the C/287--288
source ledger at their stated actual-source scopes. The coprime degree frame
is the SP2 input; the cap adapter does not infer it from source Euler data.

## Replacement composition lemma

### Lemma (actual one-prime cap-contract adapter)

Under the exact scope above, there is a smooth projective surface `S`, a
morphism

```text
pi_bar:S -> P2_target,
```

and an open inclusion `Y subset S` such that:

1. `pi_bar^{-1}(A2_target)=Y`, and `B=S minus Y` is a reduced SNC divisor;
2. with `Mbar` the closure of `M`, `Mbar` is `P1`, `Mbar` meets `B`
   transversely in exactly one point, and `B union Mbar=S minus X` is the
   full reduced SNC boundary of the original `X=A2`;
3. the closures of the finitely many retained pullback ends can be made
   disjoint from `Mbar` and from crossings of `B` by blowups whose centers
   lie in `S minus Y`; these blowups leave `Y`, every finite contact, and
   `pi_bar^{-1}(A2)=Y` unchanged;
4. a regular plumbing neighborhood of `B union Mbar` has boundary `S3`;
5. at the unique corner, source and target coordinates can be chosen with
   `B={u=0}`, `Mbar={w=0}` and

```text
Q = u^(-s),
P = u^(-r) ( A0(u) + u^k w^e ),
A0(0) != 0,
```

   for an integer `k`. Consequently the actual target tube and source
   missing torus have the same marked `Q` angle and normal coordinate
   `eta=u^k w^e`; the marked-collar repair 03 applies without an abstract
   slope substitution.

### Proof of the adapter

**(a) Build the compactification over the target infinity.** Let `T` be the
normalization of `P2_target` in `C(x,y)`. The affine open of `T` over the
target `A2` is the actual finite normalization `Y`, by C/201--202. Since the
source-extension package has proved `Y` smooth in this branch, resolve the
normal surface `T` only over the target line at infinity. Surface resolution
and embedded resolution are performed at boundary points, so the resulting
smooth projective `S0` is unchanged over `Y` and the induced map

```text
pi_bar:S0 -> P2_target
```

is a morphism with `pi_bar^{-1}(A2)=Y`. Resolve the reduced boundary over
infinity further until it is SNC. Every new exceptional curve maps into the
target line at infinity, so the inverse-image equality survives.

This is the needed strengthening of C/201--202. Those reviewed files give
the same finite `T`, actual `Y`, and a source-preserving smooth compactification
with full boundary. The present argument makes explicit the extra step that
turns that interface into a compactification of the smooth `Y`, rather than
silently identifying an arbitrary resolution of the source plane with `Y`.

**(b) Identify the missing component and its one end.** Put
`E=S0 minus X`. It is the full reduced SNC boundary of the original source.
C/202 gives the source-plane plumbing comparison

```text
partial N(E) ~= S3,
```

and hence the connectedness and rational `H1` hypotheses used by C/126.
The latter's infinity-support/tree argument applies to this same `S0`:
the support of the pullback of target infinity is a connected subtree of the
boundary tree. The missing prime `M` maps nontrivially to the complete target
divisor, so projection formula gives positive intersection with that subtree.
Thus its projective strict transform has exactly one edge into infinity.
All boundary components are rational, so the closure `Mbar` is `P1`, and
`Mbar` meets the complement `B0=S0 minus Y` at one transverse point. Since
`Y` is smooth and `Y minus X=M`,

```text
E = B0 union Mbar.
```

The source-line theorem supplies the affine `A1` statement used here; C/126
supplies the one-infinity-attachment conclusion. No cap or filling slope is
used in this step.

**(c) Separate retained ends without changing the affine source.** Take the
finite union of closures in `S0` of the retained pullback components and
their boundary ends. Apply ordinary embedded resolution to this union with
`B0 union Mbar`, but permit centers only on the boundary. At a center on
`Mbar cap B0`, the first exceptional component separates the strict
transforms of `Mbar`, `B0`, and any retained end; further boundary blowups
resolve tangencies. At a crossing of `B0` away from `Mbar`, the same process
separates the retained end from the SNC crossing. No finite point of `Y` is
blown up, so all finite contacts and the map on `Y` are unchanged. Every
center maps to target infinity, so the lifted map remains a morphism and its
affine inverse image remains `Y`.

Call the final surface `S`. The strict transform of `Mbar` still has one
boundary attachment: blowing up its unique attachment replaces the edge by
a chain, not by a second edge. The final `B=S minus Y` remains SNC, and the
retained ends are separated in the exact sense required by 03.

**(d) Preserve the source `S3` end.** Both `S0` and the final `S` are smooth
compactifications of the same original `X=A2`, obtained from a common
resolution by point blowups outside `X`. Retaining the full reduced boundary,
each smooth-point or crossing blowup is the standard plumbing leaf/subdivision
move and preserves the oriented outer boundary. C/202's source-plane
comparison therefore gives

```text
partial N(B union Mbar) ~= S3.
```

This is the original source end, not a determinant or abstract Seifert
filling. The same argument gives the source-boundary inclusion and
`H1=0` assumptions used by C/126.

**(e) Derive the exact `Q` corner.** Let `E0` be the unique component of `B`
meeting `Mbar`. The degree-one map `M -> C` identifies the unique point of
`Mbar` at infinity with the point `[0:1:0]` of the projective target: the
monic normalization has `q`-degree `s>r`. Choose SNC coordinates `u,w` with
`E0={u=0}` and `Mbar={w=0}`.

Because `pi_bar` is a morphism and `pi_bar^{-1}(A2)=Y`, the target affine
coordinate `Q` has pole divisor supported on `B`; locally its order along
`E0` equals its order on `Mbar`, namely `s`. A holomorphic root of the local
unit changes `u` without changing either axis, giving

```text
Q=u^(-s).
```

On `Mbar`, `p` has pole order `r`, hence
`P(u,0)=u^(-r)A0(u)` with `A0(0) != 0`.

At a generic point of `M`, the normal index is `e` and `pi` is etale away
from `M`. Therefore the meromorphic Jacobian form satisfies

```text
pi_bar^*(dP wedge dQ)=u^A w^(e-1) V(u,w) du wedge dw,
```

for an integer `A` and a holomorphic unit `V`. There are no other local
divisorial factors at the corner. Since `Q=u^(-s)`, integrating the
`w`-derivative of `P` gives

```text
P=P(u,0)+u^(A+s+1) w^e G(u,w),
```

with `G` a unit. Replacing `w` by `w G^(1/e)` preserves both boundary axes
and yields

```text
P=u^(-r)(A0(u)+u^k w^e),   k=A+r+s+1.
```

Projective regularity of `pi_bar` at the corner supplies
`k+s-r >= 0`; this is the whole-corner condition explicitly added to 03.
Thus the target tube coordinate `eta=P u^r-A0(u)` is literally
`u^k w^e`, not merely equivalent up to an unrecorded unit or twist.

**(f) Mark the torus.** The coprime pair `(r,s)` gives the finite root
separation used in 03's moving-disk construction. On the target tube,
`Q=u^(-s)` and `eta` label the individual normal disks. The passed marked-cap
review verifies that its target isotopy fixes `Q` and `eta`, while its source
logarithmic collar is pointwise fixed in the full `M` corner. Therefore the
positive target fibre and positive `eta` circle are transported to the same
source torus with no independent rewhiskering or meridian twist. The passed
cap review now applies at its SP1--SP4 scope.

This final step imports the already reviewed cap construction; it does not
claim that finite algebraic controls certify the ambient isotopy.

## Dependency conclusion

The reviewed inputs plus the displayed adapter prove the Section-0 contract
for the surviving `I=1` multibranch, irreducible, smooth-normalizer,
one-prime residue-one sector. The inputs alone did not state this composition;
the missing lemma is therefore a real integration obligation. After a fresh
review of this packet, the cap may be consumed by the corrected filling
obstruction in the same source frame.

The C/287--288 weighted source-core theorem is not a substitute for the
adapter. Its role is the original-source Euler identity used by the
source-extension equality package. C/126 supplies the one-end and branch
separation facts; C/201--202 supplies the finite normalization, source
compactification, full boundary, and `S3` comparison; the source-line theorem
supplies `M=A1`; and the marked-cap review supplies the relative torus/cap
construction once the adapter's hypotheses are explicit.

## Remaining nonclaims and reopening conditions

This packet does not prove the no-multibranch branch, the full `I<=1`
composition, higher `I`, reducible support, singular `Y`, several missing
primes, special/nonprimitive infinity, universal R1, or JC2. It does not
promote the source-extension or cap nodes. It also does not use a guessed
filling determinant in place of the marked torus.

Reopen if a reviewer rejects any of: (i) resolving the projective
normalization only over target infinity while keeping `Y` unchanged, (ii)
the C/126 one-edge conclusion on the same `S`, (iii) boundary-only embedded
resolution of retained ends, or (iv) the meromorphic Jacobian-to-`eta`
coordinate derivation. A rejection of (iv) is the first local marked-frame
gap; a rejection of (i) is the first global compactification gap.
