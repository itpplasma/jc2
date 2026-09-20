# Luna review: retained peripheral orbit theorem

**Base:** `99edcce9` (20 September 2026). **PASS-WITH-SCOPE / REPAIRED.**

Let `h_i` be an irreducible target nonproper component. Delete a finite set
`B_i` containing singular, intersection and nonfinite values, and let `P_i` be
the actual tubular boundary over `h_i\B_i`. Define

    Gamma_i = im[pi_1(P_i) -> pi_1(A^2 \ S_F)].

For sheets whose radial transport limits to an actual source point, the
retained subset `R_i` is `Gamma_i`-invariant and the meridian fixes every
retained sheet. Each irreducible source component dominating `h_i` restricts
to a connected finite etale cover of the deleted target curve, so covering-space
classification gives

    c_i = #(Gamma_i-orbits in R_i).

The proof must use the actual tubular boundary in the complement after deleting
`B_i`. Enlarging `B_i` preserves orbit counts because an irreducible complex
curve remains connected after deleting finitely many points and newly added
puncture loops have trivial monodromy when the cover extends etale across them.
Infinity is included through the full punctured horizontal fundamental group.
Unramified missing sheets may also be meridian-fixed and are not counted as
retained without the radial source-label condition.

**First unsupported implication.** The theorem does not compute `Gamma_i`, the
retained labels, or their inclusion in the complement group from a coarse
passport, cycle types, or an abstract cover. The remaining C bridge is the
source-faithful Zariski--van Kampen/plumbing presentation with singular,
multi-component and infinity gluing.

**Controls.** Cyclic/common-power sectors and the marked trefoil models supply
explicit peripheral groups; abelian complements are already covered by the
fixed-meridian argument. This review does not claim a universal peripheral
adapter or a JC2 closure.
