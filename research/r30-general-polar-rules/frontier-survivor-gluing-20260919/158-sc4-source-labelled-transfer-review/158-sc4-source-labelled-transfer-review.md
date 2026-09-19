# Independent review of the SC-4 source-labelled transfer packet

20 September 2026. This is a fresh Luna Max review of Y5 packet 157. The
review covers the conditional pushforward lemma, the source/complement scope,
the repaired localized-control wording, and exact checker replay. It is not a
JC2 proof or an SC-4 closure.

## Verdict

**PASS WITH SCOPE.** The conditional source-labelled adapter is correct under
its explicitly supplied hypotheses. The packet does not derive those
hypotheses for an arbitrary Keller source.

Observed base during replay:

```text
0b9e4ce609b20cc5c39275f0c05c3e05b3d21e6c
```

## Frozen packet hashes

| input | SHA-256 |
| --- | --- |
| `157-sc4-source-labelled-transfer.md` | `6cfd5c774009855362610aa1442d2f15d47ed433b7daa45e549b7ba881346134` |
| `check_sc4_source_labelled_transfer.py` | `a2202b2460bce3da007cb0491b8d7624854ce09818ea45e976c39aec6b1e6cc4` |
| `sc4-source-labelled-transfer.json` | `72fdbad0f2b51331442c0f8c921407c22508f37a3580c58f7a4b7c8a0cdb5d7a` |
| prior `149-sc4-source-transfer-screen.md` | `32009aa595c39e7b140416a8428881518b1dba94c511fe0213dfad43c0d3b9fb` |
| prior `check_sc4_source_transfer_controls.py` | `5bcd4c7d72d92b2b5decffebf5e09cbd121c267ee51e8ea4fb7be8b59313ecdf` |
| prior `sc4-source-transfer-controls.json` | `ca5e304e4756099fe4be01e19d83655e87b6e4eaf9e4664809559baaab11a63b` |

The SG07 and prior review inputs were also frozen during the audit; no source
or graph files were changed by this review.

## Exact replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/157-sc4-source-labelled-transfer/check_sc4_source_labelled_transfer.py
```

Result:

```text
PASS_EXACT_CONDITIONAL_SOURCE_LABELLED_ADAPTER_SCREEN
```

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/149-sc4-source-transfer-screen/check_sc4_source_transfer_controls.py
```

Result:

```text
PASS_EXACT_SC4_TRANSFER_CONTROLS
```

The repaired localized-control wording is non-load-bearing. It clarifies that
properness over the chosen closed tube is not supplied or certified by this
packet; it does not claim that a sufficiently small local tube cannot be an
isomorphism. The conditional lemma, gates, receipt schema, and first missing
bridge are unchanged.

## Mathematical audit

For each supplied closed oriented lift (C_j\to\tau) of positive degree
(m_j), the fundamental-class pushforward is

\[
F_*[C_j]=m_j[\tau].
\]

Summing gives

\[
F_*[\widetilde C]=(\sum_jm_j)[\tau].
\]

If the pullback of the target class extends to a closed full-source class and

\[
\int_\tau\eta=\lambda\ne0,
\]

then

\[
\int_{\widetilde C}F^*\eta=(\sum_jm_j)\lambda\ne0.
\]

Thus the supplied full-source cycle is nonzero in homology. The contradiction
for an \(\mathbb A^2\) source uses \(H_2(\mathbb A^2;\mathbb C)=0\). The
argument is conditional on the source-labelled compactification, complete
component list, extension, and independent nonbounding certificate; a target
complement tube alone is insufficient.

The controls retain the required distinction:

- the triangular Keller automorphism transfers a complement tube but produces
  no whole-source contradiction;
- the finite-sheet control records the connected degree-two lift and sheet
  exchange, but no source obstruction;
- the localized control does not certify transfer because the packet supplies
  no proper closed-tube/source-labelled adapter;
- the abstract positive contract certifies the conditional nonzero class only
  for a nonplane source and is not a realized Keller source.

## First unsupported bridge

The first unresolved implication is

```text
arbitrary Keller source
  -> proper closed tube + complete source-labelled lifts
     + extended closed full-source cycle + nonbounding certificate.
```

SC-3 target periods and SG07 source cohomology are not yet identified for the
same actual source. Consequently the packet supplies no source-uniform SC-4
result, trace-survival theorem, or JC2 conclusion.

## Repository scope

This review added only this review artifact. It did not edit `PLAN.md`,
`docs/proof-graph.yaml`, `scripts/frozen-checks.yaml`, or any frozen registry.
No mathematical scope was promoted.
