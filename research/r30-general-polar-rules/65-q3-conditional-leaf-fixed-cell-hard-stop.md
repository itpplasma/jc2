# q=3 conditional leaves — fixed-cell completion audit and hard stop

19 September 2026. **FAIL WITH SCOPE / EXACT-COMPUTATION-SCOPED.** This is a
bounded audit of the two conditional rows in notes 56/57. It does not alter
PLAN or the proof graph and does not make a JC2 claim.

## Frozen inputs and replay

The current worktree revision was
`b4a6029d63625b9309390851aba57ba5fcbbdbe3`. The audited content hashes are:

```text
13-q3-smallest-source-polar-budget.md
  1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4
check_q3_smallest_polar_budget.py
  a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0
19-q3-smallest-polar-budget-luna-review.md
  457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9
42-q3-two-one-one-one-one-fiber-delta-closure.md
  960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a
check_q3_two-one-one-one-one_fiber_delta.py
  df50b03c5723a3849a8bede9324798283537eba3892c6c936abb116da2782d75
43-q3-two-one-one-one-one-fiber-delta-luna-review.md
  e2c3288e686fa7f9a04b51557a08fe169d088b972e5b5999e94c415a3b137079
```

Both exact replays pass:

```text
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
  PASS R27 smallest-q3 polar budget
python3 research/r30-general-polar-rules/check_q3_two-one-one-one-one_fiber_delta.py
  PASS R30 q3 [2,1,1,1,1] position-honest fiber/delta filter
```

## `[1^6]`: first bad bridge is source normalization

The squarefree leaf is exact after the packet-13 normal form is granted:

```text
lambda=b1+d0 != 0,
I_[0:1:0]=27,
I_[1:0:0]=30,
9*9-27-30=24.
```

The checker and the independent review support those literal normalized
identities. The first unsupported implication is earlier: every intended
source in the claimed passport is assumed to reach `alpha=1`, `A0(W)=W^2`,
the displayed native bands, and the leakage normalization `lambda=b1+d0` by
legal source/target operations. The reviewed note explicitly leaves that
normalization/source bridge OPEN. No finite resultant replay can discharge it,
and closing it would require the very source bridge that this audit is not
allowed to assume.

**Disposition:** no bridge-free repair is available in the fixed-cell
artifacts. The `[1^6]` row remains `CONDITIONAL`, not `INDEPENDENT-PASS`.

## `[2,1,1,1,1]`: local algebra passes; inherited geometry is the hard stop

For the position-honest face

```text
A0=(u-a)^2*product_j(u-cj),  Delta != 0,
```

the checker independently confirms `gcd(A0,A0')=u-a`, the exhaustive
`B0` contact split, both nonzero simple/double `B0(a)=0` pivots, the bidegree
`(4,6)` fiber, the corner identities, and the arithmetic bound

```text
delta_infinity=6,
away capacity <= (4-1)(6-1)+2-1-6=10,
fixed contact 24 => delta_a=floor(24/2)=12.
```

Thus there is no exact coefficient or corner mismatch to repair. At the
literal packet level, the first unsupported premises for the end-to-end
exclusion are that the intended source supplies, simultaneously, the fixed
24-unit opposite-face budget, affine submersion/reduced compactified fibers,
finite critical contacts, and the legal fiber normalization to which the
delta inequality applies. The checker retains these as hypotheses; it does not
derive them from a polynomial Keller pair or from an open source bridge.

For an arbitrary intended q=3 source, an earlier global gap remains: the
source-to-chart/passport and normalization bridge that places the source in
this packet. That bridge must be supplied before the packet-local hypotheses
above are available, and it is the same open bridge identified for the
squarefree row and notes 56/57.

The remaining geometric step is the standard reduced-bidegree normalization
inequality

```text
sum_(p != infinity) delta_p <= p_a + R - 1 - delta_infinity,
```

with `R<=2`; the existing review accepts it only at the displayed fixed
fiber scope. Proving that inequality for this fiber is not the missing source
bridge, but it also does not remove the inherited budget/submersion premises.
No exact local calculation in the current packet can promote the row without
those premises or the earlier global source bridge.

**Disposition:** bounded conditional PASS for the literal fiber/delta leaf;
no bridge-free promotion. The first packet-local resumable action is a
separately reviewed source-level proof of the fixed budget/submersion/reduced-
fiber hypotheses, not more coefficient casework. Globally, the
source-to-chart/passport and normalization bridge remains the prerequisite
that must be supplied first.

## Final audit result

There is no concrete algebraic falsifier in either conditional leaf. The
conditional statuses are not merely stale labels: globally both rows still
precede the open source-to-chart/passport and normalization bridge; after the
packet is supplied, [1^6] stops at that normalization/source bridge, while
[2,1,1,1,1] stops at inherited budget and submersion/reduced-fiber
applicability (with its local delta calculation already replayed). Closing
either row without the relevant packet and source-level input would require
new evidence outside these checkers.
