# R21 wave, 18 September 2026

Eight bounded workers, one per live plan item plus the two gaps found while
judging R20. Each works in its own directory, writes an exact checker with an
independent oracle, and commits nothing; the controller integrates and gates.

| Directory | Question | Item |
|---|---|---|
| `r21-faber-tension/` | Does Faber scalarity make the carry-safe condition vacuous, or are the two bases inequivalent? The retirement of the high-channel route rests on this | 0 |
| `r21-split-cluster/` | Drop (H-gen): does a split repeated cluster still sweep a forbidden graph component of `A_f`? | 1a |
| `r21-zero-root-face/` | The face `C = cX^h` with NO nonzero root, where the dicritical construction is vacuous rather than hard. Newly identified | 1b |
| `r21-coupled-ab/` | Does the coupled `L_j` system with `kappa != 0` permit `Delta = 0`, and does `p_1 = lambda C'` survive it? | 2 |
| `r21-low-digits/` | The low canonical digits `C_0..C_{r-1}` against the literal RNS rectangle | 3 |
| `r21-branches-infinity/` | Branch counts and `Q`-pole behaviour over `[1:0]` and `[0:1]`, against Chau's threshold of two | 4 |
| `r21-ggv-lowerside/` | Read GGV arXiv:1605.09430 in full: which Heitmann corners it discards, and whether it collides with the slope-one closure | 6 |
| `r21-reverse-af/` | Bounded reverse reconstruction from a candidate `A_f` at the smallest admissible shape | 5 |

Standing controls given to every worker: the identity map must stay consistent;
the rational bracket-one control has poles, so no polynomiality-blind step may
exclude it; any argument that also works at `r=1` is wrong, that being the
classically reducible case. Workers producing a clean negative were told
explicitly that a clean negative is the useful answer.

Two workers carry a warning that their task does not close what it looks like it
closes: split clusters do not close the repeated face while the zero-root case
stands, and the reverse lane is a counterexample search whose failures mean
only themselves.
