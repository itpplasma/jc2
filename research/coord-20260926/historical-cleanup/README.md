# Historical evidence preserved at the final strategy checkpoint

**21 October 2026:** the archive branch `archive/main-before-text-only-20260926`
(archived main b775757ade3146f55419d91afece47b21883e3cf) was deleted, then
restored the same day without its payloads at tip
90a90ecc6b61d19e34c011b9fe86f10e1bb9d038. The deleted branch also carried the
pre-26-September history that `docs/proof-graph.yaml` uses as its archive
(c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7 and ancestors, unchanged SHAs). Only
`research/coord-20260926/historical-payloads/` was dropped: its 139 compressed
payloads are no longer retrievable and `restore.py` no longer works for them.
They were raw outputs of the September bounded `massive-specialized`
counterexample search (finite-scope evidence; no current claim depends on
them). Their receipts, status lines and SHA-256 hashes remain on main in
`payload-manifest.json` and the per-run `*.receipt.json` files.

The cleanup preserves original evidence; it does not promote any mathematical
claim. Current mathematical status and executable work remain in the proof
graph and lane queue.

- 877 compact historical files were committed at their original paths.
- 139 larger payloads were stored losslessly in `../historical-payloads/` on
  archived main `b775757ade3146f55419d91afece47b21883e3cf`; the clean main
  contains their manifests, without the bulk data.
  `payload-manifest.json` records original paths, byte counts and SHA-256 hashes,
  together with the hashes of their gzip snapshots. The snapshots preserve
  1,969,719,616 original bytes in 915,597,569 compressed bytes.
- 91 regenerable or duplicate inputs were removed from the checkout into
  `/Users/ert/proj/jc2-history-quarantine-20260926`. Their 8,875,850,286 original
  bytes remain recoverable locally. `quarantine-receipt.json` records every move;
  `cx-audit.json` records archived generators, exact indices, hashes, canonical
  evidence and regeneration limits. They were not irreversibly deleted.

To restore one compressed payload, use its exact original path from the manifest:

```sh
python3 research/coord-20260926/historical-cleanup/restore.py \
  --path research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/planes/runs/line-control.json \
  --destination /tmp/jc2-historical-replay
```

The helper retrieves only the explicitly requested archived payload into a
temporary directory. It verifies compressed and restored hashes, refuses overwrites, and
requires a replay directory outside the shared checkout. It does not execute
historical scripts or contact a host. Some computational replays also need the
complete source package at archive commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

The 91 quarantined files are not downloadable from this Git snapshot. Their
small receipts and canonical evidence are preserved; the audit gives explicit
regeneration instructions. Runtime timings and stopped checkpoints are not
promised to reproduce byte-for-byte, which is why recovery copies were retained.
