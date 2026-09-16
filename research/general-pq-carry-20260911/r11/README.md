# R11 provenance map — 16 September 2026

R11 was run by several frontier models from the same R9/R10-integrated `main`. Three universal workers wrote to the same source path on their own branches, so controller integration preserves them under distinct directories rather than resolving same-path files by merge order.

| main path | source branch | source head | controller status |
|---|---|---|---|
| `gordian-knot-universal-core/` | `worker/r11-gordian-knot-universal-20260916` | `fb349c93ff97c56adf141b267c0e04a0e4b58c03` | structural derivations / open research; not wholesale promoted |
| `gordian-knot-universal-fable/` | `worker/r11-gordian-knot-universal-20260916-fable` | `6064b01cdbc76e3c0d4e408299101b8777f7bb0c` | Fable synthesis; many AUTHOR-PROOF claims remain review-gated |
| `gordian-knot-universal-astra-b/` | `worker/r11-gordian-knot-universal-20260916-astra-b` | `b285e2d8a1dc1ccbc8a7c413d3966ae5041f2728` | adversarial repair/counterexample packet; use corrected valuation formula, not the naive one |
| `gordian-knot-sol/` | `worker/r11-gordian-knot-sol-20260916` | `4c16d2fc3fce1fe228c8aecbd92de74c51493d50` | independent global-eigenfunction/Kummer route; missing globalization bridge |

The resumed source-class packet is preserved at `../r10/01-h9-global-defect/` from source head `abd91fd6902215c526ef4654181727a6c41f25d1`.

Presence on `main` records research history and provenance. It does **not** promote an internal AUTHOR-PROOF claim to reviewed/frozen evidence. See `docs/r11-integration-20260916.md` and `docs/proof-graph.yaml` for the controller classification.