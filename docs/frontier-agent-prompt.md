# Current next-run instruction (10 September 2026, evening): use prompts/final-attack-cx.md.
# The text below is the previous frontier prompt, retained for its recorded obstructions.

# Prompt for the next frontier run

Work in `itpplasma/jc2` on the unrestricted complex plane Jacobian problem.
Produce the paper proof, not a formalization or another collection of
conditional criteria. Pull current main first; read `AGENTS.md`, `PLAN.md`,
`docs/target.md`, the terminal proof graph, and the relevant active producer.
Record the exact source commit and patch digest. Use the mathematical-frontier
workflow, with the user instructions here taking precedence.

For arbitrary P,Q in C[x,y] with P_x Q_y-P_y Q_x=kappa in C*, construct
g1,g2 in C[r,s] and prove all four identities:

    g1(P,Q)=x; g2(P,Q)=y; P(g1,g2)=r; Q(g1,g2)=s.

A genuine plane counterexample with exact constant Jacobian and rigorous
noninvertibility also settles the target. A formal inverse, rational inverse
without polynomial descent, special class, or uninstantiated hypothesis does
not settle it. Do not promise success or label an unresolved implication proved.

Read `docs/generic-fiber-mordell-weil.md` and its Section 8 first: the exact
identity rank Pic^0 = N + n_inf - nu_P - 1 is the sharpest current form of
the global gap, and the next producer must supply an N-free bound on the
genus or on the number of reducible fibers of P. Then start from the failed
producer steps in
`docs/paper-producer-obstructions.md` and the archived attempts in
`research/checkpoints/2026-09-09-resumed/`. Those reports are evidence of
attempts, not newly admitted premises. In particular:

- Canonical degree, the complete boundary lattice, positive canonical
  boundary and exactness of the two-form do not exclude boundary.
- Primitive-element presentations acquire a collision conductor on the
  retained plane; scalar winding cannot silently ignore it.
- Conductor scheme length does not count distinct retained sheets. An
  immersed A1 image need not be embedded, and formal transverse extension
  does not imply polynomial extension.
- Constant canonical graph polarizations fail in the full Jacobian-span
  sector. Arbitrary elementary matrix factors need not integrate to
  coordinate changes: dP+a dQ is closed only when da wedge dQ=0.
- Legal triangular reduction still needs a degree-lowering step. Common
  powers of the leading forms do not establish degree divisibility.
- Keller's scalar determinant identity does not imply the vector condition
  JH H=0. Commuting inverse derivations do not prove their own termination.

Choose the shortest genuinely new producer. Use parallel workers only on
independent mathematical questions, up to the actual available capacity:

1. Use the actual finite algebra of the same Keller normalization to exclude
   its remaining boundary. Do not replace it by an abstract surface, an
   intersection graph, or a numerical sheet budget.
2. Produce an integrable, strictly degree-lowering polynomial transformation,
   or an all-degree cancellation mechanism proving polynomial inverse
   termination. Do not rederive the formal inverse formula.
3. Attack a distinct missing ingredient of the strongest candidate, such as
   source-coordinate integrality or a map-level restriction on image
   collisions. Do not assign a broad literature survey or another calibration.

Each worker receives one exact implication, actual target objects, allowed
premises, known failed inferences and a falsifiable acceptance condition.
Start with Luna-high; escalate failed production through Sol-low, Astra-low,
then Astra-medium. Give each escalation the precise first gap, not a transcript
dump. Report runtime limits honestly. One controller owns integration and
promotion. A failed implication is not a reason to abandon the entire subject;
change the construction when a concrete repair is available.

Work producer-first. Do not launch intermediate review rounds, formalization,
proof-map work, new conditional consumers, broad audits or extra controls.
Check identities and hypotheses needed by the producer while deriving it.
When a complete candidate exists, check the full argument end to end against
the unrestricted target; distinguish author proof from independent review.

Record every actually used source with URL, version/commit, theorem/page,
literal hypotheses and its adapter to these objects. Do not copy unlicensed
proof prose or code. Pull current formal and library branches, including
hc6-formal and algebraic-analysis, at integration checkpoints; inspect only
changes that can shorten the paper proof and preserve exact dependency locks.

Integrate complete mathematical advances promptly, run only necessary checks,
and commit and push explicit paths with provenance. Preserve concurrent edits.
Do not create commits merely to count activity. Keep the actual first gap
visible whenever an attempt fails. Stop when the unrestricted result is
complete, or when I ask you to conclude; do not continue into broader
conjectures or formal phases afterward.
