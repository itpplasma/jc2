# Luna Max review 156: Y4 Hurwitz transport and rank control

19 September 2026. **PASS WITH SCOPE.** Clean-room independent review of the
synthetic PD-5/PD-6 packet and its SG06 inputs. This review does not edit
`PLAN.md`, the proof graph, or the frozen registry.

## Frozen inputs

```text
Y4 note:    ca15fae8dcb706271ac0ef900c122788c74753b239e5c879530e55342aaf5720
Y4 checker: 9516920281b1797aea95bfea415a4c2e06cad2620bfe710196323c49bb4e0966
Y4 receipt: 4f27b28f31ab5320ffab79d780046ad0b0262f3fa490c7f760dddf24cd16fc8a
SG06 note:  c6fb6cd4c8062e3664cd89318ee24913b8bae5985015b329229b6ff9060f7631
SG06 review:41a4ed9db70234eafa64d61f0fd157c9c75f2e24a68956407f14ee03ef4ebbf8
review base: 15a44ffeafc34793bec6b034eb6fe3ecab99ff94
```

The packet is explicitly synthetic: its base tuple is
`((1,2),(2,3),(1,2),(2,3),(1,2))` with `N=3,d=5`. It is not an actual
boundary parametrization or a source-faithful `Y_a` braid record.

## Independent checks

The clean-room replay reconstructed the record without importing the packet
checker:

* the base root matrix has rank `2`, so its rational kernel has dimension
  `d-N+1=3`;
* all four recorded pairings agree with the current oriented roots;
* every Hurwitz block is exactly
  `[[0,1],[1,-c]]`, every sign matrix is diagonal with one `-1`, and all
  local and total transport matrices have determinant `+/-1`;
* the transposition conjugations and oriented-root updates reproduce all four
  frozen final tuples and all four displayed total transport matrices;
* each orientation-sensitive local relation is `e_i-e_j` for equal roots or
  `e_i+e_j` for opposite roots;
* `Q r_j=0` holds for all four transported rows;
* the transported relation rank is exactly `3`, and the explicit witness
  `r_1+r_2+r_3-r_4=0` is exact;
* the receipt's note/checker hashes and the SG06 convention agree with the
  frozen files.

The repository checker also replays with
`PASS_EXACT_SYNTHETIC_HURWITZ_DEPENDENCE_CONTROL`, and its stdout matches the
receipt byte-for-byte.

## Verdict and first remaining bridge

There is no unsupported algebraic implication inside the bounded synthetic
record. **PASS WITH SCOPE** is appropriate for the exact transport/rank
control only.

The first unsupported bridge remains

\[
\text{actual source labels and polynomial filling}
\Longrightarrow
\text{a rank/dependence restriction beyond }Qr=0.
\]

In particular, the record does not establish that actual `Y_a` tangency
relations have these paths, does not provide retained-label data, and does
not show that the displayed dependence is or is not geometrically realizable
by a Keller source. It therefore cannot promote PD-6, prove transport
independence, or imply a JC2 contradiction.

## Surviving conditional use and reopening

The packet is a valid negative control for any argument that counts
`d-N+2` transported relations and silently assumes independence. A future
source-faithful record may reuse the exact matrix convention and checker
pattern. Reopen the stronger PD-6 claim only with an actual boundary braid
record plus retained source labels, or with a proved source-level invariant
that acts on the dependence relation.
