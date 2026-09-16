# R9-07 commit-trailer provenance repair

Status: workflow repair; no mathematical status claim.

The initial mandatory remote checkpoint was committed before the packets preamble had been read. Its commit message ended with `Claude-Session: https://chatgpt.com/`, which is not the exact repository-required trailer.

The subsequently read `research/general-pq-carry-20260911/packets/preamble.md` requires every delivery commit message to end exactly with:

`Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD`

The initial commit is intentionally not amended or force-updated because the worker contract forbids history rewriting. This follow-up records the defect explicitly. Every subsequent R9-07 commit will use the exact required trailer above.

Persistence: FOLLOW THROUGH. The next executable step is the evidence/source-dictionary audit; this repair changes no mathematical inference.
