# Luna review: canonical normalization-filled end

Status: `INDEPENDENT-PASS-WITH-SCOPE` after the two proof-text repairs.
Review base: `e1d6eac8`.

## Passed components

- Zariski--Main supplies the open immersion of the actual source into the
  finite normalization.
- For a dense affine open in a normal separated variety, the complement is
  exactly its codimension-one part; codimension-two isolated omissions are
  excluded by Hartogs extension.
- Pulling target resolutions to a smooth SNC model and marking the full
  inverse image of the closed missing set correctly retains/misses every
  exceptional component, including mixed retained/missing crossings.
- The plumbing controls distinguish deleting versus restoring the exceptional
  curve, and common resolutions show boundary independence when full total
  transforms are tracked.

## Required repairs applied

The source-end paragraph now states that the birational map is a composition
of blowdowns (equivalently obtained from `P2` by point blowups). It also
justifies the key open immersion: the relevant inclusion is proper over
`A2_source` because its graph is closed in the fiber product of a proper
source over the base with a separated target. A proper open immersion is
closed, and density gives equality.

## First unsupported implication

The candidate proves the canonical source-end adapter, but not the universal
cover obstruction. The first unsupported implication is

```text
Z_can is S3 for every actual source
    => Z_can is not S3 for every nontrivial admissible marked cover.
```

The checker validates identities, mixed-crossing marking, localized controls,
and 64 random blowup sequences (544 exact blowups across all five label
types). It does not prove algebraization, the source-end theorem, or the
universal C contradiction. No arbitrary Dehn filling or homology-sphere
shortcut is licensed.
