# Luna review: retained-prime pullback at a missing endpoint

20 September 2026. **PASS WITH SCOPE.** Independently replayed against
`main@9e8acba1` after the checker repair.

Replay status:

```text
PASS_EXACT_RETAINED_IDEAL_PULLBACK_CONTROL_WITH_SCOPE
```

The review verifies the normalization relation under the source substitution,
the pullback

\[
U(1+4UV)=U(2W+1)^2,
\]

the retained labels \(R_U=(U,W)\), \(R_B=(2W+1)\) with orders \(1,2\),
and the missing label \(E_U=(U,W+1)\) with order one. The comaximality
identity \((2W+1)^2-4VU=1\) gives the exact one-step ideal

\[
J_1=(U(2W+1)^2,W(2W+1)^2).
\]

At \(E_U\), its residues are \((0,-1)\), so the localization is the unit
ideal; the relabelled mutation has residues \((0,0)\). The exact chart
\(x=z, y=-z^{-1}+w\) gives \(W=-1+zw\), \(V=-w+zw^2\), and the actual
and mutated central restrictions \((z,-1)\) and \((z,0)\), respectively.

The repaired `validate_record` now checks schema, source identity,
normalization, labels, ideals and orders. Appending the missing prime to the
retained list is rejected explicitly and the receipt records
`metadata_mutation_rejected: true`.

The source is deliberately non-Keller. The first unsupported bridge remains

\[
\text{literal non-Keller retained-ideal adapter}
\Longrightarrow
\text{source-uniform Keller positive-essential obstruction}.
\]

No arbitrary Keller-source or JC2 conclusion is promoted.

Hashes:

- note: `45e946ed1fcefc8b8609f649c501863402996fff7d92e5d3b075401a494d3de0`
- checker: `e8487a5c7b7a03946c4f82a25e9f00e5fb0e6b97d462322d830012578dfea203`
- record: `bcfae16bb0c36767f2b82903f3e86290cb3858799394bd4fcfc0490fb1d30049`
- receipt: `d7e9c408b04c3ec9f64c03e888a7e7360d80ab41006cb0b14b979a806a2621c0`
