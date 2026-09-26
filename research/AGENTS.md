# Research-directory instructions

Follow root `AGENTS.md`. Read only the assigned capsule with
`python3 scripts/proof_context.py job JOB_ID`.

A lead owns one proof consumer; every worker under it has that same consumer.
Do not self-select another job, consumer or lane. Children and independent
reviewers return artifacts to the lead and never push. The lead may
fast-forward push only its assigned `research/jobs/LANE/PACKAGE/**` subtree.
The controller owns shared queue/proof state and promotion. Preserve provenance,
notation, concurrent work and the same mathematical source.
