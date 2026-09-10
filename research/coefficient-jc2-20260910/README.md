# Direct JC2 coefficient programme transferred from HC4

10 September 2026. Target intake: jc2@be07d3376da5b6a487430eec128b5f303af81244. Source: hc4@a6e5159ca69d3de8ee281bf4c29314b38abfd845; formal source: hc4-formal@5abd8f555e377060d591f33a727b5b8642555f1d.

The user explicitly authorized this same-owner internal transfer. The native core-reductions.md develops the reusable two-variable argument here. Complete source bytes, including the binary CAS archive, are preserved through external/hc4-paper-source and external/hc4-formal-source as pinned Git submodules. No license is inferred from public visibility; no external code or prose is being newly imported beyond the user-owned snapshots. Existing third-party attribution and review qualifications remain in those snapshots.

## Complete source access

From the JC2 root, initialize the fixed snapshots using:

    git submodule update --init external/hc4-paper-source external/hc4-formal-source

This requires the user's existing access to both private repositories. The GitHub connector can publish the gitlinks, but this run's container cannot resolve github.com; a recursive network checkout was not executed locally. The snapshots are dependencies, not proof assumptions about their repository names.

Within external/hc4-paper-source, the directly relevant complete package is research/certificate-computation-20260910/. It includes:

- single-representative.md and its audit: full ideal identity and certificate compiler;
- wronskian-power.md and its audit: uniform top-layer power inclusion;
- full-support-jet-chart.md and audit: every actual complex Keller orbit meets the stated nonvanishing chart;
- mate-rank-gauge.md and audit: compatible mate rank with nilpotent/rank-boundary controls;
- certificates.tar.gz, its checksum, replay.py, replay-all-result.json, and producer-sources/: all 90 original universal cubic residual certificates and original generators;
- exponent-seven/: the exact index-seven representative with separate membership and nonmembership certificates;
- portable-controls/, torus-quartic/, and other checked quartic inputs: these are computations and conditional certificate lifters, not evidence that a quartic search succeeded.

The full research/crossfield-20260910/ directory contains the collision projector, projector-certificate bridge, spectral index, Fourier-lattice and completion obstructions, canonical controls, and their checkers. research/crossfield-mechanisms-followthrough-20260910.md retains capacity, tree, and Gaussian attempts. The original source paths and links remain functional inside the complete snapshot.

The snapshot also keeps source notes/literature.md and notes/provenance-audit-2026-09-09.md. The formal snapshot records actual theorem declarations separately from assumed certificates. Formalization and publication of a new terminal theorem are not claimed by transferring these files.

## Replaying the archived evidence

With Sage available and the paper submodule initialized:

    cd external/hc4-paper-source/research/certificate-computation-20260910
    sage -python replay.py --all --workers 4
    sage -python exponent-seven/replay.py

Use the archived source instructions for the other checkers; no cluster jobs are started by this transfer. Scheduler handles in historical notes are not current running-status assertions.

## Native work

core-reductions.md states the direct proof map and reconstructs its algebraic steps. Subsequent files in this directory contain new mixed-degree derivations and their exact controls. This transfer is intentionally not an H7 or unrestricted HC4 claim. Solving the all-degree representative nilpotence here would prove JC2 directly, then invert the doubled potential by an explicit formula.
