# Shared rules for JC2 worker agents and external frontier-model workers

(Repository copy of the controller's preamble, 14 September 2026. Packets in this directory are claimed in PLAN.md by a Status line before a worker starts.)


Repository: itpplasma/jc2 (you work on a branch off `chris`, in a worktree or a clone; commit there; NEVER push to `main` or `max`; push your own branch only if you cannot hand the commit over otherwise). Read the Status lines of PLAN.md on `origin/main` first: an item with a running worker is not started twice. Read AGENTS.md first: evidence classes, hostile controls, working method, gates. Then docs/target.md and PLAN.md sections 1 to 3.

Notes live in research/general-pq-carry-20260911/ (called NOTES below). Read only the notes named in your packet plus what they cite and you need; do not read the history folders.

Evidence discipline (binding):
- finite computation != universal proof; a SymPy check at fixed (m,n) is a regression, never the proof;
- name the FIRST unsupported inference exactly when a step fails; stop there; do not paper over it;
- state every exact prediction BEFORE running a computation and report the actual result even when it contradicts the prediction;
- no status promotion: your note's header says AUTHOR PROOF (complete argument, unreviewed), CONDITIONAL (on named hypotheses), or OPEN (first gap named). Never PROVED HERE.
- hostile controls of AGENTS.md must be run through any claimed mechanism; add the Abhyankar weight-(1,0) control: C = x^2 y (y+1)^3, D = x y (y+1) satisfy dC ^ dD = C dx ^ dy and C is not a monomial in new variables (Abhyankar 1994, Lemma 3.5 Remark 1). Any argument that "a leading coefficient is forced to be a perfect power" without visibly using J = -kappa w, the top forms and gcd(m,n)=1 is refuted by this control.
- FORBIDDEN: Groebner bases over Q, any computer-algebra run over 60 seconds, msolve except as a mod-p probe under 60 s on inputs under 1 MB; SymPy checks must run under one minute (a second, optional, full tier may take up to ten minutes and is run once, by you, before you commit).

Deliverables (exactly these, one commit, message ends with the line
`Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD`):
1. NOTES/<slug>-<model>-20260914.md: working packet at the top (TERMINAL CLAIM, ESTABLISHED, FIRST GAP, FALSIFIER, FORBIDDEN INFERENCES, CHECK), then the mathematics, written for a hostile referee: every step either cites an audited note with section, or is proved in full. Under 400 lines. End with a section "First gap" (empty only if the argument is complete) and "Controls" (what each hostile control does to the argument).
2. NOTES/check_<slug>.py: SymPy checker (independent oracle where a proof is claimed: it must compute the objects from the definitions, not from the formulas of the note), predictions in the file header, prints PASS/FAIL per check, under one minute.
3. Do NOT edit PLAN.md, docs/proof-graph.yaml, AGENTS.md, or any existing note or checker. The controller integrates.
4. Final report to the controller, under 40 lines: worktree branch name, commit hash, status of the terminal claim (AUTHOR PROOF / CONDITIONAL on ... / OPEN, first gap = ...), the one most useful thing you learned, and every place where a result differed from a prediction.

Time box: about 90 minutes of work. If you run out, commit what exists with the first gap named; a named gap is a good result.
