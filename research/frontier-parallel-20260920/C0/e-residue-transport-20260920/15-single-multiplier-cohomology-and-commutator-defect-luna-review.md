# Luna review: single-multiplier cohomology access

20 September 2026. **REPAIR REQUIRED; no promotion.**

## Passed algebra

The Ore-adjoint Green identity is correct, including the product-rule terms,
and the distinction between the annihilator left ideal and the image
`D*D_rel` is correct. Conditional on exact interpolation, the commutator
defect

\[
C_{b,u}=hD_0(b)u+bv-D_q(b)a,
\qquad
\ell_q([C_{b,u}dq])=-h(P)\Lambda(g)
\]

has the displayed form. The correction term `-D_q(b)a` is essential. This
still gives no bounded primitive or source contradiction.

## Scope repair

The newer all-fibre DI packet has now passed independently under its stronger
hypotheses, so packet15's exact MD/AK algebra is valid **conditionally** when
each used module is finite free and base-saturated over `C[P]`. The older
packet14 memo alone would provide only an `h(P)`-multiplied statement; packet15
must cite DI rather than the older memo.

The meromorphic `C_{b,u}dq` should not itself be called a class in the regular
open-curve complex; define the class using the regular representative
`hD_0(g)dq` and use (7.2) only as a meromorphic exact comparison.

The remaining source implications are finite freeness/base saturation for
`M_star` (and any other module used) and existence of a witness `g` with
`Lambda(g) != 0`. No E/C0/JC2 closure follows.

## Finite checks

Replay packet14 on a saturated module whose jet minors acquire a factor
`P-c`; verify the adjoint telescoping and specialization; correct the regular
representative; retain every residue-field trace and check the `-Lambda` sign.
