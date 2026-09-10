# Wave2 exact continuation and multi-high line pilot

Ready for controller submission; no jobs submitted by this worker.

The 36 unresolved axis indices were read directly from both remote roots.
`resume-36.json` lists16 on scluster and20 on acluster.24 have saved
projections;12 lack them. The wrapper continues saved projections and
reconstructs metadata/starts the missing stage only for the latter. It does
not replay the60 closed axes. A claimed closed input is skipped only after
source and checker hashes match; mismatch halts for review without replay.

`worker.py` uses the corrected `slice_v2` regular gcd and atomically saves
pending strata, completed strata, and the next selected minor. A hard kill
can repeat an unfinished algebra operation, but cannot claim it completed.
Saved input and algorithm hashes are checked before continuation. An
unsuccessful subprocess cannot promote a stale successful output. New
projections are validated in temporary files before atomic installation.
Each task has a1800-second hard budget; the Slurm envelope is32minutes.

`domain.py` declares195,000,000 distinct canonical complex lines, each with
at least two varying high coefficients. Direction's first nonzero entry1
fixes scale, and base value0 in that pivot fixes affine translation.
There are3900 directions,3125 bases per direction,16 configurations.
This is NOT exhaustion of C6 or a complex plane. Different lines can
intersect; do not count their intersection points as disjoint cases.

The launch pilot is only240 balanced lines: every direction e_i+e_j
(i<j), zero base, all16 sector/sign configurations. `pilot-240.json` maps
pilot indices to immutable domain IDs. Set `JC2_WAVE_PILOT=1` to use these
indices; otherwise a line-mode array index is the actual domain ID.

Controller environment for `task.sbatch`:

    JC2_PYTHON=/home/ert/jc2-runs/20260910-continuation/venv/bin/python
    JC2_WAVE_SOURCE=<absolute massive-specialized/wave2/resume directory>
    JC2_WAVE_OUTPUT=<new immutable output root>
    JC2_WAVE_MODE=resume  # or line
    JC2_OLD_LOCUS=/home/ert/jc2-runs/20260910-continuation/locus-runs

Resume arrays use the exact IDs in `resume-36.json`. The balanced new-line
arrays use0-119 and120-239 with `JC2_WAVE_MODE=line,JC2_WAVE_PILOT=1`.
Do not dispatch195million lines because that number is declared.

Local verification:7812 domain/restart checks and5 adversarial boundary
controls pass. The latter test nonzero-exit/stale-success rejection,
incomplete projection rejection, changed provenance and algorithm hashes,
and missing-projection metadata recovery. An exact axis5 resumption
recovered its known146-root linear-sy stratum. The first distinct multi-high
line hit its30-second pilot budget with a durable checkpoint; it is
unresolved, not empty and not a candidate. This supports the bounded
1800-second continuation pilot, not unlimited expansion.

Run `classify.py OUTPUT_DIRECTORY --budget 60` after tasks complete. It
applies the existing reviewed full-tail classifier only to complete lifts;
pending strata remain unresolved. Full-tail survivors still need original
Q descent, direct plane Jacobian, and noninvertibility verification. No
finite-field survivor or coefficient locus is itself a counterexample.
