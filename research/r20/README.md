# R20 wave, 17 September 2026

Six bounded workers launched in parallel, one per live item of `PLAN.md`, plus
two audits. Each works in its own directory and writes an exact checker with an
independent oracle; none commits. The controller integrates, gates and pushes.

| Directory | Question | Item |
|---|---|---|
| `r20-compositeness/` | The top D-adic equation with all lower terms; classify `E_{s-1}` from `J(D,E)=0`; can `delta_r(P)` be composite? | 1 |
| `r20-kaliman-transfer/` | Does irreducibility of `P`'s fibres transfer to `D`, and is Kaliman compatible with the RNS normalization? | 1, 5 |
| `r20-residue-ab/` | The `A<B` Liouville coefficient `[tau^(B-A)]X`: contradiction, relation, or nothing? | 2 |
| `r20-dicritical/` | Build the limit curve at a repeated face; is it dicritical; do its degrees meet Chau's `(m r, m s)`? | 4 |
| `r20-residue-rank/` | Rank experiment on the residue pairing `Lambda_gamma(h(P) delta Q)=0` - does the rank saturate or climb? | new |
| `r20-prior-art-residue/` | Is the slope-one residue closure new, or already published? | audit |

Every worker was given the same standing controls: the identity map must stay
consistent, the rational bracket-one control has poles and must not be excluded
by a polynomiality-blind argument, and any argument that also works at `r=1` is
wrong because that is the classically reducible case.

Outcomes are integrated into `docs/proof-graph.yaml` at the scope each packet
actually reaches. A negative result - a rank that saturates, a transfer that is
blocked, a prior-art collision - is a real outcome and is recorded as such.

## Outcomes, 18 September

| Packet | Outcome |
|---|---|
| `r20-dicritical` | **Theorem.** The repeated first mixed face is excluded whenever its branch is totally ramified. Corrected two of the controller's claims: the image degrees are `(1, deg q_0)` not `(k, deg q)`, and `r \| k` is trivial. Gap: split clusters, which demonstrably occur |
| `r20-compositeness` | **Theorem.** Carry-safe channel `r+s-1` gives `deg_y J(D,E_{s-1}) < v` for `r=2` or `v<=3`. Plus: composite implies reducible fibres, and the exact centralizer classification. Gap: `r>=3, v>=4`, and the constant case |
| `r20-residue-ab` | **Theorem.** Explicit Lagrange closed form; `Res=0` forces `Delta = p_1 C'' - p_1' C' = 0` at the edge root. A relation, not a contradiction - `p_1 = lambda C'` satisfies it identically. Gap: does the coupled system force `Delta != 0` |
| `r20-kaliman-transfer` | **Refuted.** Kaliman is unavailable inside RNS: the shear drives `s_new = 1`. Survivor: the composite-`D` question for the RNS shape directly |
| `r20-residue-rank` | **Refuted by a theorem.** The pairing matrix is identically zero for every `P`; rank never climbs. Survivor: the mate-independent scalar sequence `Lambda_gamma(P^m)` |
| `r20-prior-art-residue` | **Not found** in 22 papers and five search passes. Nearest hit Heitmann Lemma 2.1. GGV arXiv:1605.09430 must be read before any novelty claim |

Three workers ran a `git status` against instructions and each disclosed it
unprompted. No files outside their directories were touched.
