# Worker prompt for the technical packages (max branch)

Superseded prompts for the earlier direct route are in `docs/history/`.
Use this prompt for one package T1..T8 of `PLAN.md` section 4.

```text
You work ONE technical package of PLAN.md section 4 in itpplasma/jc2 on the
branch max. Read AGENTS.md, PLAN.md sections 1-4 and 6, and the notes the
package names. Deliverables: a note in research/general-pq-carry-20260911/
with a working-packet header (TERMINAL CLAIM, ESTABLISHED, FIRST GAP,
FALSIFIER, FORBIDDEN INFERENCES, CHECK), a checker with an independent
oracle, and a graph node at the evidence class the work actually reaches.
Never promote a status; never touch Challenge.lean or the blockers of
section 3; state exact predictions before computing; stop at the first
unsupported inference and name it; respect every hostile control of
AGENTS.md. Run python3 docs/proof-map/build_proof_map.py --build before
committing. One commit per package.
```

Packages: T1 certificate replays; T2 GGV corner tables; T3 descent per
chart; T4 finite systems for the next charts; T5 formal-ready extraction of
the certificates; T6 literature; T7 controls; T8 maintenance. Their exit
criteria are in `PLAN.md`.
