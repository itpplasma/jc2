# R9/01 provenance correction

Status: PROCEDURAL CORRECTION; no mathematical status promotion.

Base main SHA: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-01-foundations-20260915`.

The initial checkpoint commit `1622521c0b3cb4bd616f0048c31c3b1671e1d2f3` was made immediately after branch creation, before `research/general-pq-carry-20260911/packets/preamble.md` had been fetched. Its final trailer therefore said that no Claude session URL had been supplied. The mandatory preamble subsequently establishes the repository-required trailer exactly as:

`Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD`

History is not rewritten. Every commit after this correction uses that exact trailer. The initial checkpoint's mathematical/evidence status remains OPEN and unchanged.

## PERSISTENCE DECISION

FOLLOW THROUGH. Reason: this is a provenance-format defect only; it does not affect the branch base or mathematical content. Next executable step: finish the mandatory source audit and identify the first unsupported assembly arrow.
