# Luna Max review — q=3 conditional-leaf fixed-cell hard stop

19 September 2026. **PASS WITH SCOPE.** This independent review audits note
65 as a bounded integration hard stop. It confirms that the two conditional
leaves remain conditional and that their cited fixed-cell computations are
not silently promoted. It does not promote PLAN or the proof graph and makes
no JC2 claim.

## Frozen packet and hash audit

Note 65 declares base

```text
b4a6029d63625b9309390851aba57ba5fcbbdbe3
```

The current branch later advanced to `8121cc2a`; those commits were not used
as mathematical evidence. The note 65 bytes currently hash to

```text
d5eac26c4be63c6d8a99701654cf924d4b89d874cb6e749f2c45492c91746fbb
```

Its `/dev/null` binary-patch digest is

```text
35a81d36f304d191ce18be1e2b9c832be8b40274817aee64d895b4245b02aef2
```

All six cited note/checker/review hashes in note 65 were independently
recomputed and match its table exactly:

```text
1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4  13-q3-smallest-source-polar-budget.md
a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0  check_q3_smallest_polar_budget.py
457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9  19-q3-smallest-polar-budget-luna-review.md
960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a  42-q3-two-one-one-one-one-fiber-delta-closure.md
df50b03c5723a3849a8bede9324798283537eba3892c6c936abb116da2782d75  check_q3_two-one-one-one-one_fiber_delta.py
e2c3288e686fa7f9a04b51557a08fe169d088b972e5b5999e94c415a3b137079  43-q3-two-one-one-one-one-fiber-delta-luna-review.md
```

No PLAN or proof-graph file was changed.

## `[1^6]` leaf

The cited checker replay returns the exact normalized squarefree control:

```text
PASS R27 smallest-q3 polar budget
symbolic q=3 family; lambda=b1+d0
squarefree sample: projective infinity orders 27,30; affine critical length 24
```

The cited note and review correctly support the literal conditional chain:
the normalized packet has primary order `27`, squarefree opposite order `30`,
both degree-nine polars, and hence affine length `81-27-30=24` under the
no-common-component/submersion hypotheses. The strict-transform calculation
at the opposite point uses `A0'` and `4*A0`; squarefreeness is exactly what
removes their exceptional common points.

The first missing implication is not a resultant identity. It is the source
normalization/transport assertion that every intended q=3 source reaches the
literal packet with `alpha=1`, `A0=W^2`, the displayed native bands, and
`lambda=b1+d0 != 0`. The cited review explicitly leaves this source bridge
open. Note 65 preserves `[1^6]` as **CONDITIONAL**, which is correct.

## `[2,1,1,1,1]` leaf

The position-honest checker replay returns:

```text
PASS R30 q3 [2,1,1,1,1] position-honest fiber/delta filter
gcd(A0,A0')=u-a; the four simple roots carry no origin-side contact
B0=0 gives I<=3; B0(a)!=0 gives I=1; only simple/double B0(a)=0 remain
fiber bidegree=(4,6), arithmetic genus=15, corner delta=6, away capacity=10
fixed budget forces I_a=24, giving delta=12>10
scope: literal packet-13, lambda!=0, submersion, finite contacts, fixed budget
```

The cited checker directly reconstructs
`A0=(u-a)^2*prod(u-cj)`, retains the full separation divisor, verifies
`gcd(A0,A0')=u-a`, and extracts the smooth double-root contact coefficients

```text
g1=3*p,  g2=2*J2,  g3=J3,  g4=0.
```

The `B0` split and horizontal pivots are checked without dividing by lambda,
root separation, or the simple/double derivative factors. The `(4,6)` fiber
has arithmetic genus `15`; the corner identities give delta `6` and at most
two branches, leaving the stated away-corner capacity `15+2-1-6=10`. Under
the explicitly inherited budget, only the double-root branch carries contact
and has `I_a=24`, so its parameter-Morse delta is `12`, contradicting that
capacity.

This does **not** derive the inherited hypotheses. The first unsupported
end-to-end implication is that an intended source supplies, simultaneously,
the fixed 24-unit budget, affine submersion/no common polar component,
finite contacts, reduced compactified fibers, and the legal fiber
normalization. The aggregate `R27_Q3_SUBMERSION_COUPLED` source-level node
remains open. Note 65 correctly calls this a bounded conditional leaf rather
than a promoted exclusion.

## Verdict and hard-stop status

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: note-65 hash/freeze reconciliation, both cited exact
  checker replays, the squarefree 27/30/24 conditional leaf, the
  position-honest [2,1,1,1,1] contact split and 12>10 delta contradiction,
  and the stated inherited hypotheses/boundaries.
FIRST UNSUPPORTED BRIDGES: (i) source-to-chart/normalization for [1^6];
  (ii) source-level derivation of the budget, submersion, reduced-fiber and
  finite-contact hypotheses for [2,1,1,1,1]. These are distinct and remain
  open; neither is discharged by the local replay.
SCOPED REPAIR: none. The hard-stop's `FAIL WITH SCOPE` disposition is the
  correct integration status; no stale conditional row was promoted.
CONDITIONAL SUFFIX: if the displayed packet hypotheses are supplied, the
  two bounded leaf conclusions survive exactly as stated.
NON-CLAIMS: no arbitrary-passport/source normalization, no end-to-end q=3
  theorem, no submersion-coupled closure, no collision/leakage-zero or
  immersed-endpoint result, and no unrestricted JC2 conclusion.
```
