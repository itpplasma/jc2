# Push gate

`python3 scripts/gate.py` reruns only what changed since the last frozen
run, validates changed YAML/JSON, and rebuilds the proof map. Nonzero exit
on any FAIL, TIMEOUT, validation error or map error.

Three tiers: default reruns an entry only if its recorded files hash
differently or its recorded result was not PASS (else `FROZEN <id>`).
`--fast` runs only entries frozen under 60s, printing `SKIPPED-SLOW` for
the rest. `--all` reruns everything regardless of digests. Also: `--only
id1,id2`, `--list` (table only, nothing run), `--jobs N` (default 8),
`--cap SECONDS` (default 300, overridden by an entry's own `cap_seconds`).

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

## Compact proof context

Agents should query the canonical graph instead of loading the complete YAML by
default:

    python3 scripts/proof_context.py --frontier --deps 1
    python3 scripts/proof_context.py --node NODE_ID --deps 2
    python3 scripts/proof_context.py --node NODE_ID --list-files

The drift check also keeps root AGENTS.md within a small size budget, requires
task routing/progressive disclosure, and checks the active instruction/dashboard
surface for deprecated repository metaphors. Historical research files,
identifiers, and precise mathematical terminology are not rewritten by that
style check.
