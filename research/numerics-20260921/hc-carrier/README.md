# H_C uncoupled affine-intersection countercontrol

Date: 21 September 2026.  Mode: exact DISCOVER/FALSIFY.  This packet is a
new worker packet only; it does not edit PLAN, the proof graph, the route
ledger, or the frozen `hc-cycle-joint` packet.

## Frozen target and contract

The fixed finite passport is the reviewed first hit from
`../hc-cycle-joint/receipt.json`, with SHA-256
`8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420`:

```text
mu=7, r=0, n=1, p1=(1), p2=(1,4)
A1={6}, A2={5}, leak=1>r
```

Its finite source ledger, literal same-frame commutators, joint transitivity,
retained-set accounting, and both bounded signed-incidence tests remain fixed.
No larger degree or new permutation enumeration is used here.

The one added datum is the paired affine source-intersection matrix

```text
M_kl = I_A2(Gamma_(1,k), Gamma_(2,l)) = [[1,0],[0,1]].
```

It is realized by the following explicit source-plane curves, with the same
node ordering as the passport:

```text
Gamma_(1,1): y=0       Gamma_(1,2): x=0
Gamma_(2,1): x=1       Gamma_(2,2): y=1.
```

The two affine intersections are exactly

```text
p1=(1,0) = Gamma_(1,1) intersect Gamma_(2,1),
p2=(0,1) = Gamma_(1,2) intersect Gamma_(2,2),
```

and both are transverse.  The same-family crossings `(0,0)` and `(1,1)` are
incidental intrinsic-node controls and are not used in `M`; all four carrier
curves have `A^1` normalizations.  This is one paired-intersection datum, not
a second boundary equation or a complement-word experiment.

## Result

The datum does **not** kill the passport at this scope.  Both independent
checks pass the fixed passport and the exact matrix `M=I_2`; the retained node
labels can be assigned as `p1 -> {6}` and `p2 -> {5}`, so the fixed leak remains
`1>0`.

Independent review emphasizes that this is not yet one actual carrier for the
passport: the affine arrangement and the permutation record are uncoupled.
No map from the four curve meridians or based connector words to the four
passport permutations is supplied.

The reusable obstruction is precise: the paired affine intersection matrix
constrains the source curves but supplies no map from those curve labels to the
four passport permutations or to their based complement words.  Therefore it
cannot constrain the already verified permutation shadow.  To make this datum
kill the passport, a future adapter must derive the source curve equations and
their based monodromy from one actual finite Keller normalization, rather than
assigning the two singleton source labels after the fact.

This packet is therefore an exact scoped uncoupled countercontrol to the implication
“the paired `I_2` source-intersection record alone excludes the `mu=7,r=0`
passport.”  It is not a polynomial Keller map, a degree-seven normalization,
or a JC2 counterexample.

## Exact checks and controls

`check_pairing.py` is the SymPy checker.  It reconstructs the restrictions of
the four displayed equations, the two intersection points, transverse
Jacobians, smoothness, disjointness within each family, and all frozen finite
passport conditions.  Its controls are:

* changing the second-family equations to `x=1,x=2`, which changes the matrix
  to `[[1,1],[0,0]]`;
* swapping the two retained labels, which removes the frozen leak (`0<=r`);
* the independent oracle's swapped-column matrix mutation `[[0,1],[1,0]]`.

`independent_oracle.py` is clean-room and imports neither checker nor SymPy.
It reconstructs the same affine restrictions over `fractions.Fraction`, checks
the two transverse points and the finite passport permutations, and repeats
the equation and label mutations.  Thus its agreement is behavioural rather
than a repository-state comparison.

Commands from the repository root:

```sh
uv run --with 'sympy==1.14.0' python research/numerics-20260921/hc-carrier/check_pairing.py
python3 -B research/numerics-20260921/hc-carrier/independent_oracle.py
```

Recorded environment: Python `3.14.6`, uv `0.11.25`, SymPy `1.14.0` for the
author checker; the clean-room oracle uses Python standard library only.
`requirements.txt` pins the author dependency.

Observed outputs:

```text
author: PASS scoped uncoupled affine countercontrol
  M=[[1,0],[0,1]], source points (1,0),(0,1), mu=7, r=0, leak=1
  result SHA-256 6480d17cbce5762ef224044c7bde14e9828ce3792fef70524500f8b81b46a409

independent: PASS scoped uncoupled affine countercontrol
  M=[[1,0],[0,1]], source points (1,0),(0,1), mu=7, r=0, leak=1
  result SHA-256 04ba9dbe216c2375447d6beee3d5f5ae25fd83466c34475e9d812f748b7707b6
```

No theorem promotion, source realization, independent literature claim,
repository gate, Lean run, or commit is claimed.
