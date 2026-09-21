# Independent Luna audit — retained boundary, paired covers, and smooth-prime cap

Date: 2026-09-21. Reviewer: fresh Luna proof audit.

## Frozen input and source passport

The audit was run in the shared checkout at `HEAD=
6c92250295efb273e0835e2060bc9c941543ec83`, which includes the requested
`79b4c117` plan checkpoint and the incoming remote merge. The packet files were
unchanged at that head. The packet's own declared parent synchronization is
`f08caaf84a996abe37684d92c5462ccab5109f7c`, with dependency blobs recorded in
its `dependencies.json`; current parent blobs were rehashed directly.

Packet SHA-256 hashes:

* `retained-cover.md`: `26b1530ee4702df36d6b5280886db41a1ff04e829d14018d556b22fab0a33011`.
* `boundary-reduction.md`: `235674564314048f8457c206d34aa9717eae7455c2f0f08e3227aa41a7e7dd5e`.
* `degree-six-pairing.md`: `34e358f45529f77244427daeb8fb688b73e1de2f656f673eb77e40d5cb9a7dcf`.
* `odd-index-pairing.md`: `cfd616aa1c3bc1a086ee43f4621f58552de2e90140f853788c653f720918be47`.
* `check_boundary_retained.py`: `3d887cfa706d3a50b00651bd3c45e489ab12a0cf1fad1aa745309bb9a2a75caa`.
* `one-smooth-prime-cap.md`: `682b653b8dc8e793ce60ec3dcfae37f0582b6d7aa9be573c5fb49ef85058197a`.

Relevant parent/dependency hashes read directly:

* `proof.md`: blob `a8558e4c9406377d6f2f6934d29f9a583833ccaf`, SHA-256
  `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52`.
* `local-normalizer.md`: blob `cd9bb273768f1a657691c8fcca858b40a0bf8102`, SHA-256
  `3e0c56e5fe563281174f782cae1d661588ec4e3d21b22236d8e35ecdf0ac2ced`.
* reviewed source-index review: blob `72afc79a8156e14bacf812cb9314b1f71faa94a1`, SHA-256
  `0418272bd6c603598b177519b265059812ad60e49dba023f7a03cd5d669216a1`.
* reviewed global-line review: blob `9137717cd8ff428bff3d9de1b8a032a1e022c0e5`, SHA-256
  `5ad0bfccf2dc5c00e7fa37e538b6e37c97e4a4c540abe749a2bec6487ca1d0cc`.
* `global-control.md`: blob `3aad35f9563cb763d0f2ee2487cd8b13ca688ac8`, SHA-256
  `d5e446916d148946b4ba63d59304f8b06c939623443e12210bc58c40bbac5acc`.

The existing reviewed actual-source interface C/201--202 and the C/284--285
same-tube consumer were also read. Their scope is retained: they provide
actual-source boundary prerequisites and a conditional common-fixed-sheet
consumer, not this packet's cap slope or generation producer.

## Verdict summary

| theorem | verdict | exact scope |
| --- | --- | --- |
| retained pullback `E` and degree-`e` branch census | `PASS-WITH-SCOPE` | conditional on the parent equality/local-normalizer actual germs and on the reviewed C/126/C31/C201--202 interfaces |
| `H_e` cusp factorization, cusp points, RH/Euler ledger | `PASS-WITH-SCOPE` | exact algebra after the stated parent local germ; it is not a source realization or global contradiction |
| Orevkov boundary reduction and `v=1` | `PASS-WITH-SCOPE` | actual polynomial source with the parent smooth-normalizer/equality hypotheses; the degree-four endpoint is classical-imported |
| smooth-prime source/cap claim `SC` | `FAIL WITH SCOPE` | source-faithful construction is plausible and its local algebra is correct, but the relative collar/marked-fibre identification and cap surgery need an explicit lemma before using the slope as a producer |
| degree-six opposite-node pairing | `PASS-WITH-SCOPE` | conditional on the actual local-node adapter and retained-cover theorem; finite parity is exact, but the checker receipt is not reproducible |
| odd-index opposite `A_e` classes | `PASS-WITH-SCOPE` | conditional on the same actual connector adapter; no inverse-pair conclusion for `e>=5` |

The packet does not close H_A or JC2. The first global implication after the
scoped reductions remains a source-faithful obstruction or same-frame
generation/embedding argument for the surviving `v=1` retained curve.

## 1. Actual retained pullback in the same `Y`

The divisor calculation

```text
div_Y(h(P,Q)) = e M + E
```

is valid at the stated parent scope: the target curve is reduced and etale
base change preserves reducedness away from the displayed ramification; the
actual finite map, not an abstract permutation cover, supplies `Y`, `M`, and
the closure `E` of `F^{-1}(C)` in that same surface. Every component of `E`
dominates `C` because `pi` is finite and the divisor is the pullback of a
component of the target divisor.

At one ordinary node, the parent local-normalizer model supplies two actual
points with germs

```text
(a,z) -> (a,z^e),       (a,z) -> (z^e,a),
```

and `E` maps with degree `e` to each of the two branch-normalization
parameters. If `E^nu` had two dominating components, the one containing
either index-`e` point would already have total degree at least `e`; the
total generic degree is `e`, so there is only one component. This proves
connectedness and irreducibility of `E^nu`, hence of `E` and of the reduced
polynomial `h(P,Q)`.

Finiteness of the normalization map follows from the finite map to
`C^nu=A1` and finiteness of normalization for curves. The two node branches
each contribute one totally ramified point of index `e`; the cusp residual
factor contributes `e-1` unramified points and the separate identity germ
contributes the retained point. No finite branch value is introduced in the
displayed local models. The argument is source-native, but these node/cusp
germs and the parent equality `mu=2e`, residue-one `M`, and smooth `Y` are
not re-proved by this packet; applications must keep them conditional.

## 2. Cusp factorization and exact ledger

For

```text
H_e(X,z) = c_e^{-1} sum_j binom(e-1,j)(-X)^(e-1-j) z^(2j+1)/(2j+1),
```

the derivative and branch identities are direct. Setting `k(s)=H_e(1,s)`
gives an odd polynomial with `k'(s)=(s^2-1)^(e-1)/c_e`. Thus `k^2-1` has
exact multiplicity `e` at `s=1,-1`; every other root is simple, nonzero and
not `+-1`. Evenness pairs those roots, and weighted homogeneity gives the
stated factorization with `e-1` distinct nonzero, nonunit `lambda_j`.

At `z^2=lambda_j u^v`, odd `v` gives one unibranch normalization
`u=s^2,z=alpha_j s^v`; its map to `C^nu` is `t=+-s`, so it is unramified.
The separate identity germ supplies one retained point above the cusp. The
branch census therefore has exactly the claimed finite ramification: `2N`
index-`e` node points and none elsewhere.

Riemann--Hurwitz gives

```text
2g+b = 2N(e-1)-e+2,
g >= (N-1)(e-1),  b == e (mod 2).
```

Removing the `2N` node points, the `e-1` missing cusp points, and the `b`
points at infinity gives `chi(R)=1-2Ne`. The retained cusp is unibranch, so
normalization does not change its topological Euler characteristic. These
equalities are a ledger, not a contradiction. The exact computation was
replayed by a separate oracle; it does not verify the source adapter.

## 3. Boundary reduction and the `v=1` consequence

The primary Orevkov paper was checked at Lemma 2.1. It indeed states, for
the resolved rational extension of a locally invertible polynomial map, that
each connected component of the finite-boundary part has a linear chain of
constant components ending in one nonconstant component meeting the target
infinity boundary once. The statement is not limited to degree three, even
though the paper's terminal theorem is.

For the actual source, the Stein factorization of the resolved projective
map is

```text
S^o -> Y -> A2_target,
```

with `Y` the same finite normalization. Under the parent hypothesis that
`Y` is smooth, a constant chain is contracted to one point and its
nonconstant endpoint maps birationally to the missing prime. The endpoint
contraction lemma is correct: reversing point blowups, an endpoint curve
meeting a linear exceptional chain transversely remains smooth and locally
one-to-one. The tangent-curve counterexample in the packet correctly marks
the needed transversality.

Therefore the actual missing prime is smooth and its affine part is `A1`,
so the parent germ `z^2=u^v` forces `v=1`. The one-dicritical degree-four
claim is an imported classical result: Domrina--Orevkov Theorem 0.2 says
there is no four-sheeted locally invertible polynomial plane map with one
dicritical component. Its exact one-dicritical hypothesis matches this
chain-to-normalization application; no all-degree four-sheet theorem is
inferred.

This section is a valid alternative `v=1` route at the stated source scope,
but it is not independent of the parent equality/local-normalizer packet.

## 4. Smooth-prime cap audit

### What passes

The exterior argument has the right source carrier. The `(r,s)` end is the
actual link of the original polynomially parametrized divisor, and the
target torus-knot regular fibre is central in its knot-group. Inclusion of a
sufficiently large link exterior into the affine complement is the standard
surjection; after this surjection, the image of the regular fibre is central
in the actual permutation image. Under SP4 the permutation image has trivial
center, so the fibre monodromy is trivial. The boundary torus action is then
generated by the actual meridian: one `e`-cycle and `d` fixed sheets, giving
one `e`-fold missing torus and `d` degree-one retained tori.

The local form calculation is also correct. With `Mbar^2=-b`,

```text
omega = u^A w^(e-1) unit du^dw,
A = e b - 2,
P = u^(-r)(A0(u)+u^k w^e),
k = e b + r + s - 1.
```

The regular-fibre lift and the normal-bundle transition give

```text
h = (k/e) h0 - d0,
lambda = d0 - b h0
       = ((r+s-1)/e) m_M - h.
```

The blowup covariance check and primitiveness (`gcd(a,1)=1`) are correct.
The full source boundary is an `S3` because it is obtained from the original
source-line-at-infinity plumbing by blowups outside `X`, retaining the full
reduced boundary. This does not use an abstract filling determinant.

### First unsupported bridge

`SC` is not yet a PASS as written. The first load-bearing gap is the claimed
relative identification between the target Seifert fibre used in Section 1
and the exact local target coordinate `eta=u^k w^e` used in Sections 4--5.
The packet says that the collar can be chosen relative to marked ends and
that the exact `Q` coordinate fixes the angular framing, but it does not
construct an ambient isotopy or a local fibration comparison proving that
the transported regular fibre has precisely the slope
`(k/e)h0-d0` on the actual missing torus. The A0(u) isotopy controls the
embedded end, but preserving the marked normal/fibre framing through the
isotopy is the missing sentence/lemma. A second presentation of the cap as a
normal disk bundle is not enough unless it is explicitly glued to that
marked target torus.

A second, related bridge is compressed in the sentence “this is one solid-
torus cap, and the resulting boundary is the S3.” It needs an explicit
relative plumbing/collar lemma: after removing the actual `C` tubes, the
normal disk bundle of `Mbar` minus its infinity disk must meet the chosen
target cross-section in the claimed torus, with all finite `E\cap M`
intersections staying in the interior. The source S3 of the full boundary
plumbing alone does not identify an arbitrary torus filling slope.

These are exact repairs, not evidence that the slope formula is false. A
repair should state a marked-collar lemma with the local coordinates and an
ambient isotopy fixed on the `Q` angular coordinate, then apply the normal
disk-bundle boundary calculation. Until that is written and independently
checked, the cap cannot be consumed by the one-smooth-prime exclusion.

### Applicability boundary

`SC` remains conditional on SP1--SP4, the parent equality/local-normalizer
hypotheses, a single coprime birational `(r,s)` frame, and a smooth one-prime
actual `Y`. It does not cover singular `Y`, multiple missing primes, several
components, nonprimitive/special infinity, or arbitrary R1. It also does not
prove the companion transfer/determinant consumer.

## 5. Degree-six and odd-index pairing

The finite parity calculation is correct. If `a,b` are disjoint triple
cycles and an actual `g` exchanges their supports, then

```text
sign(g) = - eps*delta,
```

where `gag^-1=b^eps` and `gbg^-1=a^delta`. Hence even actual `g` gives
opposite exponents. The odd-index block calculation is the same statement
for disjoint odd `e`-cycles, and the inverse-cycle class changes by
`(-1)^((e-1)/2)`; therefore genus-zero odd `e` requires `e == 3 (mod 4)`.

For `e=3`, the retained cover has cyclic monodromy, so paired node
exponents are inverse and infinity is unramified. The function-field model
`w^3=prod_j(t-a_j)/(t-b_j)` follows from the cyclic cover divisor and is
consistent with the genus formula. The supplied positive and negative cover
models correctly show that the new cover restrictions are not themselves a
Keller-source contradiction.

### Connector scope and first remaining implication

The pairing is valid only conditional on the actual-node adapter in the
parent local germs. The local coordinate calculation does identify a
normalization loop on one branch with the meridian of the other branch, but
the proof must retain the two actual paths to one common basepoint. The
displayed `g` is then an actual global loop and is even because all global
component meridians are `e`-cycles. No independent rewhiskering is allowed.
The packet states this correctly; the parity oracle cannot verify it.

The exact next open implication is therefore the source embedding problem:
can a single actual affine curve `E subset Y`, with `X=A2` inside the same
smooth finite normalization and with all marked infinity data, realize the
degree-`e` cover/paired monodromy constraints? At `e=3`, this is the paired
cyclic cover plus its actual surface embedding; for general odd `e`, opposite
`A_e` classes are the only conclusion. No source degree, genus ledger, or
abstract cover passport may be substituted for that embedding.

## 6. Checker and clean-room oracle

The frozen author checker does **not** replay. Under Python 3.14.6 and
SymPy 1.14.0,

```text
python3 check_boundary_retained.py --output /tmp/...json
```

fails at line 175 with

```text
TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'
```

because `require(...)` and `reject_mutation(...)` return `None` but are joined
by `+`. The checked-in `checks.json` and `execution.md` report a Python
3.13.5 PASS, but this frozen script contains the same defect; that receipt
cannot be used as current replay evidence. This is an evidence defect, not a
mathematical refutation. `py_compile` succeeds.

I wrote and ran the clean-room finite oracle
`review-luna-79b4c117/independent_oracle.py`. It does not import the author
checker and passed 477 exact checks (SymPy 1.14.0):

```text
{
  "cusp": 49,
  "six_letter_parity": 36,
  "odd_index": 20,
  "ledger": 369,
  "cap_algebra": 3
}
```

It checks only finite polynomial/parity/ledger/cap algebra. It deliberately
does not certify actual source geometry, the relative collar, cap surgery,
or connector identification.

## 7. First gap, surviving suffix, and reopening

For the retained-cover, cusp, boundary-reduction, degree-six, and odd-index
statements, no bad algebraic bridge was found after carrying the parent
hypotheses explicitly. Their status is `PASS-WITH-SCOPE`, not unrestricted
green: the parent equality/local-normalizer and actual node-germ adapters
remain dependencies.

For the smooth-prime cap, the first unresolved bridge is the marked relative
collar/fibre-slope adapter followed by the explicit relative cap lemma. The
local divisor/adjunction algebra survives conditionally, but `SC` should be
held at `FAIL WITH SCOPE` until that geometric bridge is supplied. The route
can be reopened as `REPAIR` once the replacement lemma is actually proved and
checked; the present audit does not silently supply it.

Nothing here proves a universal producer, same-tube generation, trace
regularity, coverage, original degree one, or any of the four inverse
identities. Reopen if the cap packet adds the marked-collar lemma, if the
parent local-normalizer source hypotheses change, or if a consumer drops the
actual source/action/carrier conditions.
