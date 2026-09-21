# Independent audit: H_C cycle conjunction exact search

Date: 2026-09-21.  Review mode: `REVIEW` / clean-room numerical audit.
The packet was frozen against `main` at

```text
293d91bc84f6cf8a10592d9e493cdcf877dadc5e
```

The packet is an uncommitted worktree addition.  Its SHA-256 manifest at the
review freeze (excluding the generated `__pycache__` directory) is:

```text
README.md             cb4f9a503acfc87fd38990c0bd40f844ac743dc8081245a599e179f294c787a4
check_controls.py     0b8cc4c9f861619ab2b3432c41d4157ac56b6cd4dba606e23ba6b8bec618e157
independent_oracle.py 0fc2884c00f36848ec6b6b20cc61f42b42d1212cc605938958b3ca47f67c802d
receipt.json           8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420
run.sh                26fd191751b72e36d31f9e4d38b8f425afcb217c83dd87b778aae223507872fc
search.py             5ed344243424287891011985ec202dad1f0235d8c94abbfffbb9dd562002ee13
```

The independent oracle in this directory is new review evidence; it imports
none of the packet's Python modules.  The pre-existing unrelated worktree
changes were not touched.

## Verdict

**PASS WITH SCOPE for the finite-data countercontrol.**  The reported
`mu=7,r=0` passport satisfies all five encoded finite conditions, including
the order-one signed-incidence contribution, and has `leak=1>r`.  The
cycle-rank inequality is a valid necessary graph-count inequality and is
saturated by the hit.

This is **not** an actual curve-complement, finite-normalization, or Keller
source counterexample.  No conclusion about the source-faithful H_C producer
is promoted.  The first unsupported extension would be finite passport
data to one actual carrier with the required based paths, full complement
relations, and source boundary data; the packet explicitly disclaims that
extension.

## Clean-room replay

The review oracle was run with:

```text
python3 -B research/numerics-20260921/hc-cycle-joint/review-independent-20260921-293d91bc/independent_oracle.py
```

Environment: Python 3.14.6.  The oracle uses only the standard library; no
Homebrew package or `uv` environment was needed.  It independently rebuilds
integer partitions, block allocations, permutations, cycle shapes,
commutators, orbit transitivity, the source ledger, retained-set complements,
bounded signed sums, the first-hit enumeration, and the mutation controls.
It returned:

```text
PASS clean-room replay: counts, hit, shapes, carrier-free conditions, rank saturation, mutations
stats: ledger_rows=63, incidence_rows=27, tested_allocations=12881, generated_rows=1
hit: mu=7, r=0, n=1, p1=(1,), p2=(1,4), A1=(6,), A2=(5,), leak=1
```

The independent replay also verifies the complete cycle types of all four
permutations, rather than only checking that their entries are permutations.

## The finite conjunction

### Source ledger and overlap

The hit has

```text
e1 = sum(p1) = 1,   e2 = sum(p2) = 5,   r = 0,
e1 + e2 + r = 6 = mu - 1,
n = 1 + r = 1.
```

The first frame is `E1={0}`, `E2={1,2,3,4,5}`, so its retained set is
`A1={6}`.  The second frame is `E1'={2}`, `E2'={0,1,3,4,6}`, so
`A2={5}`.  Both sets have size `n`, their intersection is empty, and hence

```text
leak = n - |A1 intersect A2| = 1 > 0 = r.
```

The oracle reconstructs these complements from the four displayed `E` sets;
it does not trust the stored `A` or `leak` fields.

### Literal based node relations and joint transitivity

The four permutations have the exact cycle types prescribed by the two
partitions, after adding the fixed points outside each support:

```text
a1: p1=(1,)       (identity on 7 sheets)
b1: p2=(1,4)      (4-cycle on {2,3,4,5})
a2: p1=(1,)       (identity on 7 sheets)
b2: p2=(1,4)      (4-cycle on {0,1,4,6})
```

Thus `[a1,b1]=1` and `[a2,b2]=1` literally in the same permutation frame.
The union of the two nontrivial 4-cycle supports is connected, so the orbit
of the same four generators is all seven sheets.  The oracle checks the
commutators by direct composition and the orbit by a fresh traversal.

The order-one branch is not silently discarded: the part `1` in `p1` is
retained in the shape and in the signed sum.  Its permutation action is
trivial, as an unramified/order-one meridian may be in a finite permutation
shadow; this is a finite-passport fact, not a claim that every actual
carrier admits such a branch.

### Signed-incidence conditions

For the first frame, `B_1` contains `1` because the order-one weight `1` is
present in `p1=(1,)`.  For the second frame, `B_2` contains `1` because
`1 = 1 + 0*4` with coefficients in `{-1,0,1}`.  The clean-room oracle
checks both conditions.  Removing the order-one weight leaves the empty
first set, whose bounded signed sum cannot contain `n=1`; the mutation
therefore fails as intended.

### Cycle-rank inequality

If a ramification partition is `p=(a_1,...,a_s)`, its cycles can connect at
most

```text
rank(p) = sum_j (a_j-1) = e-s
```

independent edges in an orbit graph.  Since `p1` and `p2` each occur at two
nodes, joint transitivity on `mu` sheets requires

```text
2((e1-s1)+(e2-s2)) >= mu-1.
```

Substitution of `e1+e2=mu-1-r` gives the necessary condition

```text
mu-1 >= 2(r+s1+s2).
```

This is a graph-count necessity, not a source theorem.  For the hit,
`s1=1`, `s2=2`, `rank(p1)=0`, and `rank(p2)=3`, so

```text
2(rank(p1)+rank(p2)) = 6 = mu-1,
mu-1 = 6 = 2(r+s1+s2).
```

The bound is exactly saturated.  The fact that the two 4-cycles actually
join all seven sheets confirms sufficiency for this one finite passport, but
does not turn the inequality into an overlap bound.

## Enumeration and controls

The clean-room replay reproduces the current script/receipt counts exactly:

```text
ledger rows                 63
rows surviving both B tests 27
post-leak block allocations  12881
jointly transitive hits      1 (first hit, stop order)
```

There is a documentation mismatch in the author README: it says “64 ledger
rows, 28 rows surviving both signed-incidence tests, and 878 literal block
allocations.”  Those numbers are not produced by the frozen `search.py` and
`receipt.json`; the reproducible counts are the four numbers above.  This is
a bookkeeping error, not a failure of the displayed hit.  The phrase “first
hit” is valid only for the script's declared enumeration order: it does not
claim minimality over arbitrary cycle orientations or arbitrary geometric
presentations.

The replayed controls are:

* increasing `r` by one breaks the source ledger while leaving the permutation
  tuple transitive;
* retaining only the first node breaks joint generation;
* replacing the second retained set by the first removes the leak;
* deleting the order-one signed weight breaks the first incidence test; and
* a direct three-letter permutation mutation breaks a literal commutator.

The last mutation is a relation-check calibration, not a mutation of the hit
itself.  In the hit `a2` is the identity, so a naive swap of `b2` alone would
not be a useful noncommutation test; the clean-room calibration avoids that
false negative.

## Actual-carrier data absent

The finite passport does not encode or prove any of the following:

1. a finite normalization `Y` of an actual polynomial map from the original
   source `X=A^2`, with `mu=7` as its field degree;
2. algebraic components `Gamma_alpha`, their normalization degrees and
   residue degrees, or a complete source Euler/defect ledger beyond the one
   scalar equality imposed here;
3. a curve whose two nodes carry the displayed branch meridians in one actual
   based complement, with literal connector paths and all pure-braid effects;
4. a full van Kampen presentation, boundary-at-infinity word, or the actual
   action kernel through which the four permutations factor;
5. the paired intersection matrix, local intersection multiplicities,
   infinity/tied-branch data, source boundary tree, and complete divisor
   incidence records; or
6. a source-faithful argument that the same frame simultaneously realizes the
   retained sets, the local groups, and the Euler budget.

Consequently the hit refutes only the proposed implication using the five
listed finite conditions.  It does not refute a theorem that adds any of the
actual-carrier data above, and it does not produce an H_C same-action
quotient or a Keller counterexample.

## Handoff

The useful result is a sharp finite control: the five numerical/permutation
conditions alone cannot force `min epsilon_i <= r`, already at `mu=7,r=0`,
and the first hit lies at exact cycle-rank saturation.  The next numerical
test should add one global carrier invariant—e.g. the paired intersection
matrix/volume equations or an exact complete-complement word—and retain the
same source ledger and based frame.  Raising `mu` without that adapter is
unlikely to address the first missing implication.

No authoritative PLAN, proof graph, route ledger, or status was edited by this
review.
