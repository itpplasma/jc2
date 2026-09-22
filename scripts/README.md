# Push gate

`python3 scripts/gate.py` reruns only what changed since the last frozen
run, validates changed YAML/JSON, and rebuilds the proof map. Nonzero exit
on any FAIL, TIMEOUT, validation error or map error.
Output is compact by default; use `--verbose` for full per-node output.

Within one gate invocation, repeated SHA-256 checks of the same unchanged
file reuse a stat-validated digest; the post-run `--freeze` path rehashes its
files so checker-written artifacts cannot leave stale recorded digests. This
reduces the bookkeeping cost without changing which entries are rerun.

Three tiers: default reruns an entry only if its recorded files hash
differently or its recorded result was not PASS (else `FROZEN <id>`).
`--fast` runs only entries frozen under 60s, printing `SKIPPED-SLOW` for
the rest. `--all` reruns everything regardless of digests. Also: `--only
id1,id2`, `--list` (table only, nothing run), `--jobs N` (default 8),
`--cap SECONDS` (default 300, overridden by an entry's own `cap_seconds`).

The default output (`--summary`) prints counts by state instead of per-node frozen listings and
the full table. Failed or timed-out checker names and gate errors remain
visible. Evidence warning category counts are printed; full
evidence diagnostics go to `scripts/gate-logs/evidence-consistency.log`.
Failed evidence checks print the first five errors and the full log path.
`--list --summary`
shows counts and the names of entries that would run, without running checks.
`--verbose` restores the detailed output. Output selection does not change
exit statuses.

To add an entry: give the node id in `scripts/frozen-checks.yaml` a
`command` list (run from `research/general-pq-carry-20260911` unless
`cwd` is set), an `expect` regex if exit 0 alone isn't proof enough, and
`cap_seconds` if a real run needs more than 300s. Leave
`files`/`result`/`seconds`/`date`/`provenance` for `--freeze` to fill in.

`--freeze` records, for every entry that just ran and PASSed, sha256
digests of the graph node's own files plus the entry's `extra_files`
(oracle drivers, saved systems the checker reads but the graph node does
not list), the run time, today's date and `provenance: gate-run`. A
frozen entry reruns automatically the next time any of those files
changes, even if nothing else about the entry was touched.
Only changed registry entries are rewritten; unrelated entries and comments
between entries retain their original bytes. Ambiguous layouts or YAML
anchors/aliases fail explicitly instead of reserializing the whole registry.

If a checker loads another file at runtime that the graph node does not
declare in its own `files:` -- typically `importlib.util.spec_from_file_
location(...)` pulling in a sibling checker's `SAGE_WORKER` string, as the
q3 `[2,2,1,1]` g5-projection/generic-saturation/g7-fingerprint/g567 filter
checkers do with `check_q3_two-two-one-one_g5_interpolation.py` -- list
that file under the entry's `extra_files:` before freezing. Otherwise a
later edit to the shared file leaves the derived entries FROZEN with a
stale PASS (this was tracked as review finding R2). `scripts/
test_frozen_invalidation.py` is a standing regression test for exactly
this: it calls gate.py's own `digests_match()` on a copy of the registry
whose recorded digest for the shared file has been corrupted, and asserts
every dependent entry is reported as needing a rerun. Run it whenever a
new checker gains an importlib/exec dependency on another checker's
source.

## Evidence consistency check

`python3 scripts/check_evidence_consistency.py` is a deterministic,
offline cross-check with bounded output by default (`--verbose` shows all
diagnostics) between `docs/proof-graph.yaml` and `scripts/
frozen-checks.yaml`: (a) ERROR if an INDEPENDENT-PASS node's `review:`
field is not an existing file; (b) WARNING for every INDEPENDENT-PASS or
EXACT-COMPUTATION-SCOPED node that has a `checker:` field or a `.py` in
`files:` but no `scripts/frozen-checks.yaml` entry recording `result:
PASS`. WARNINGs are split into three printed classes: `active` (in the
`depends_on` closure of `R27_Q3_SUBMERSION_COUPLED`, the current terminal
q=3 consumer), `demoted` (`execution:` contains `DEMOTED`/`OBSOLETE`), and
`exploratory` (everything else). `--strict` turns ERRORs and `active`
WARNINGs into a nonzero exit; `demoted`/`exploratory` WARNINGs never fail
`--strict` -- they are visible in the printed output, never a silent
exemption. An id's default classification can be overridden with a
top-level `evidence_class_overrides: {active: [...], demoted: [...],
exploratory: [...]}` map in `scripts/frozen-checks.yaml`; every override
actually used is printed by the check, so a reclassification is always
visible in the diff and in the run output, never silent.

`scripts/gate.py` runs this check (non-strict) as part of every push gate:
its ERRORs fail the gate exactly like a FAIL/TIMEOUT/validation error, and
its WARNINGs are printed but do not fail the gate. Run `python3 scripts/
check_evidence_consistency.py --strict` by hand before a release or before
promoting a node to INDEPENDENT-PASS, to also catch active-class gaps.

## Compact proof context

Agents should query the canonical graph instead of loading the complete YAML by
default:

    python3 scripts/proof_context.py --frontier --deps 1
    python3 scripts/proof_context.py --node NODE_ID --deps 2
    python3 scripts/proof_context.py --node NODE_ID --list-files

An implicit `--tree` uses depth zero; request an explicit depth to expand
dependencies. Diagnostic output is bounded by default; use `--verbose` for
full diagnostics.

The drift check also keeps root AGENTS.md within a small size budget, requires
task routing/progressive disclosure, and checks the active instruction/dashboard
surface for deprecated repository metaphors. Historical research files,
identifiers, and precise mathematical terminology are not rewritten by that
style check.
