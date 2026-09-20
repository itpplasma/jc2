# Independent Luna review — smooth retained companion rigidity

20 September 2026. **PASS WITH SCOPE after one scoped hypothesis repair.**
This review does not promote PLAN, the proof graph, or frozen status.

## Frozen inputs

Base:

    756903ddcc057a64743675d62bb357f63fc30264

Final packet hashes after the repair:

    62ed725debb3c1c5507dea8ed32693a6ceb4e0dd365ea804b8e67029ffe0ac41  189-smooth-companion-rigidity.md
    e5fbd55ce85205afb628186aee74fa88c09a5f1ba3c5f3b811d282aff857bc7f  check_smooth_companion_rigidity.py
    6fd383157ed4ec628471c6120b94f3fc7a6dea63f6b0803f2eead5f58bd4fa00  smooth-companion-rigidity-receipt.json

## Replay

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/189-smooth-companion-rigidity/check_smooth_companion_rigidity.py

    PASS_EXACT_SMOOTH_COMPANION_RIGIDITY_CONTROLS
    note_sha256=62ed725debb3c1c5507dea8ed32693a6ceb4e0dd365ea804b8e67029ffe0ac41
    checker_sha256=e5fbd55ce85205afb628186aee74fa88c09a5f1ba3c5f3b811d282aff857bc7f
    receipt_sha256=6fd383157ed4ec628471c6120b94f3fc7a6dea63f6b0803f2eead5f58bd4fa00

## Audit and scoped repair

The original implication

    D_i smooth at the retained image point
      => sum_{z -> v} b_j(t_z)=0

was too strong as written. Corollary 7.5 is an aggregate inequality over
all boundary points above v. A singular selected image branch belonging to
another target component at the same v can contribute a positive right-hand
side, so smoothness of D_i alone does not force its own b_j terms to vanish.

The note now requires that, for every finite
v in pi(overline C_i cap Z), every boundary point z in pi^{-1}(v) cap Z
have a smooth selected image branch (m_z=1). This is the exact local
hypothesis needed to make the entire right-hand side of Corollary 7.5 zero.
It yields b_j(t)=0 for j -> i. Since D_i is then smooth at the relevant
points, it has no second local branch, so no cross-branch Hurwitz term for
D_i remains. The repair does not assert the original D_i-only implication.

Under this repaired hypothesis, Proposition 7.1 supplies the absence of
finite ramification for the retained closure, with infinity kept separate.
For a connected compactified normalization component of degree n_l, tame
Riemann--Hurwitz and the single-point bound at infinity give

    2 g_l - 2 <= -2 n_l + (n_l - 1) = -n_l - 1.

Since g_l >= 0, n_l >= 2 is impossible; every nonempty component has degree
one and is an affine-line isomorphism over A^1_{t_i}. The degree-zero case
mu-m_i=0 is correctly vacuous. A finite retained/missing endpoint over a
smooth point of D_i would produce b_j(t)>0 and is therefore excluded.

The quoted Suzuki/Corollary 7.5 input is used only at its stated scope. The
checker independently controls the arithmetic Hurwitz bounds, power-cover
derivatives, degree splitting, correction profiles, and the bad smooth
mutation; it does not prove the geometric hypotheses or the source adapter.

## Verdict and first unsupported bridge

**PASS WITH SCOPE after the stated repair.** The repaired note is a valid
conditional smooth-companion filter, not a source-uniform contradiction.

The first unsupported bridge that remains is:

    arbitrary Keller source
      -> complete source-labelled companion/Hurwitz record
      -> global contradiction from a singular endpoint.

No universal source coverage or JC2 conclusion follows.
