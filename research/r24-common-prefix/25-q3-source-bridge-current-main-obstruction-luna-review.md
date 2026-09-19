# Luna Max review — q=3 source-bridge obstruction at current main

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
candidate note 24 as a bounded obstruction/repair handoff. It does not close
the source-to-chart bridge, promote a graph node, or edit `PLAN.md` or
`docs/proof-graph.yaml`; q=3 and JC2 remain open.

## Frozen packet

The reviewed untracked candidate is
`research/r24-common-prefix/24-q3-source-bridge-current-main-obstruction.md`.
The frozen base and current main are both

```text
6e83060a914edce9414c3827964a2b4dc8b04298
```

Candidate SHA-256:

```text
3d39661bd9adaeb86ba53e5c9e2f38051e194e3bc4ed028ea29f2a4de6e74404
```

The exact binary patch digest for the untracked candidate, computed with
`git diff --no-index --binary /dev/null`, is

```text
19bff2574e9239549a754c3833379416030954e4d074307f65641c6060f9384c
```

The five named bounded checkers/review scripts were tracked and byte-identical
to this base. Their current hashes are:

```text
review_20260919_sonnet_q3_normalization_bridge.py  1691c2289427c69003645fdbd9dc436990df02b7bae976a325d661fc7f579408
check_global_prefix.py                              c2ecc972cd19d0954402b45896e1b68253bdd2c89c62139e36705595c3715fda
check_terminal_newton.py                            1af2b0b57360cb3552829c94b08c0dbfbe3c5407796e7ca5f33513f0575c4320
check_terminal_self_interaction.py                  26eb63805e084a7e18fda6a68a5bcfa23e4109c5c5d30eff305de0fd277e9567
check_q3_arbitrary_depth_shadow.py                  97f6216ab2a882e8f8eeaa38628a6a34ce79ae9619cd78a2bd8d29daaedc4fd5
```

The graph was read only; its current hash is
`a1754cb5f55c58d31ad6ea1fea7cd029fd41619f42957c560a137e382f6b9ed4`.
It records `R27_Q3_SOURCE_TO_CHART_BRIDGE` and
`R27_Q3_SUBMERSION_COUPLED` as `OPEN`, while
`R27_Q3_DIAGONAL_NORMALIZATION_BRIDGE` is an `INDEPENDENT-PASS` conditional
coordinate lemma.

## Mathematical audit

The candidate has the right first unsupported implication:

```text
literal q=3, ell=0, r=2 RNS passport source
  => maximal-span face + normalized corner
     + direct nonzero m=1 row + constant common prefix.
```

Notes 01–03 assume the maximal-span squarefree face and retain
`Z=h(T)+T^Delta W`; they do not prove a maximal face for every passport,
`m=1`, a nonzero direct scalar, or `h` constant. The candidate correctly
states that a local Laurent approximate root is not a legal polynomial source
operation and that the fixed-cell synthesis cannot supply this missing
source theorem.

### Diagonal prefix law

Under the displayed face and direct-row hypotheses, the candidate's scaling is
legal. With

```text
sigma=a^2 b=alpha,
mu=(gamma^2 a^4 b^6)^(-1),
nu=(mu*a*b)^(-1),
```

the chain rule preserves `J=1`; the transformed face is
`z^(-4)(z-1)^2`, and `z=1+t^4 W` has zeroth row `A(W)=W^2`. The direct
coefficient transforms as

```text
lambda_tilde = mu*(a*b)^(-1)*lambda,
```

so nonzero leakage is preserved. For the general prefix, the exact new
prefix is

```text
h_tilde(t)=alpha^(-1) h(t/(a*b)),
h_tilde,k=h_k/(alpha*(a*b)^k),  k=1,2,3.
```

All denominators are finite and nonzero for the legal diagonal map. Therefore
`h_tilde,k=0` if and only if `h_k=0`: diagonal scaling can normalize the
constant term but cannot remove a nonconstant prefix. A `T`-dependent
recentring would use `T=(XY)^(-1)` and is generally rational, not a legal
polynomial source automorphism. This is an exact if-and-only-if obstruction,
not a new source bridge.

### Native `P_ctrl` scope

The proposed control

```text
H=y^2(x^2 y-1),
K=H+y+xy,
P_ctrl=K^2+K+x
```

has literal `[0,4] x [0,6]` support and northeast coefficient one. In the
toric chart it satisfies
`T^4 K=(Z-1)/Z^2+T^2 Z^(-1)+T^3`; the selected root has

```text
h(T)=1-T^2-T^3+O(T^4).
```

The exact checker independently verifies the support and recurrence. This is
only a P-only native support/prefix control. It has no asserted Keller mate,
so it is not a Keller counterexample and cannot refute JC2 or the full
source-to-chart bridge. Its valid conclusion is precisely that support,
corner, face shape, and approximate-root data alone do not justify deleting
the prefix.

### Free-coefficient warning for `lambda`

The packet-13 coefficient family has

```text
B0=b0+b1 u+b2 u^2,
D0=d0-b2 u,
lambda=b1+d0.
```

The rectangle/face equations leave `b1` and `d0` free. Thus the normalized
coefficient family has a `lambda=0` member when `b1=d0=0`; this is outside the
nonzero-leakage packet and is not a full Keller source. The candidate is
correct to treat `lambda != 0` as an additional hypothesis unless the passport
convention makes it definitional. In that definitional convention, a
`lambda=0` coefficient member is outside the claimed sector rather than a
counterexample; the warning still shows that support and face normalization
do not derive nonvanishing.

## Replay

All five bounded commands listed in note 24 were rerun at the frozen base and
exited zero:

```text
python3 research/r24-common-prefix/review_20260919_sonnet_q3_normalization_bridge.py
  ALL CHECKS PASS; diagonal formulas and prefix iff law
python3 research/r24-common-prefix/check_global_prefix.py
  PASS: 660/660 exact checks
python3 research/r24-common-prefix/check_terminal_newton.py
  PASS: 78/78 exact checks
python3 research/r24-common-prefix/check_terminal_self_interaction.py
  8/8 PASS
python3 research/r24-common-prefix/check_q3_arbitrary_depth_shadow.py
  status PASS, assertions 39
```

The arbitrary-depth output itself labels its result as finite corroboration
and notes that its control has affine critical points; it is not treated as a
Keller or JC2 certificate. The generated JSON receipts were removed after
replay and were not added to the frozen packet.

## Verdict and exact scope

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: the exact diagonal normalization formulas, the iff prefix
  transformation law, the native P_ctrl obstruction, and the independent
  lambda=b1+d0 free-coefficient warning for the literal q=3, ell=0, r=2
  packet-13 setting under the stated nonzero face/direct-row hypotheses.
FIRST UNSUPPORTED IMPLICATION: arbitrary literal RNS passport source =>
  maximal-span face, normalized corner, direct nonzero m=1 row, and constant
  prefix. This remains the graph's OPEN source-to-chart bridge.
SCOPED REPAIR: none. The diagonal law is a valid conditional lemma, and the
  P_ctrl/lambda controls are correctly scoped; no substantive repair was made.
CONDITIONAL SUFFIX: once those source hypotheses, lambda!=0,
  root separation, submersion/reduced fibers, and the fixed budget are
  separately supplied, the reviewed packet-13 calculations may be consumed.
NON-CLAIMS: no passport-to-chart theorem, no removal of a nonconstant prefix,
  no q=3 all-passport result, no collision/leakage-zero closure, no r>2 or
  ell=1 result, no polynomial inverse, and no unrestricted JC2 conclusion.
```

No `PLAN.md` or `docs/proof-graph.yaml` edit was made.
