# Fresh Luna review of the multiboundary positive-essential control

20 September 2026. **PASS WITH SCOPE.**

Review is frozen at `main@96256c37c01e6df8c4595fb2229d4ce1ffa002a7`.
The reviewed note is
`07-astra-multiboundary-positive-control.md`, SHA-256
`87765dfc52d7519a3d66578cbeac4e98bad0214108b8aa968a92c4169c895d28`.
The branch advanced during review to `31cf7618`; this audit remains pinned
to the earlier source note. No repository files were edited by the reviewer.

## Replayed mathematics

- For `P=x^3y-x` and `Q=y^4P-y`, the exact Jacobian is
  `(1-3x^2y)(1-4y^3P)`, and the tower has generic degree `4*3=12`.
  Degree-drop fibres remain finite.
- The finite-boundary valuation classification gives the three displayed
  types `(-1,2)`, `(3,-1)`, and `(1,-2)`. The charts `E_A,E_B,E_C` have
  indices `2,3,6`, and the local sheet lengths account for
  `1+2+3+6=12`.
- The retained curve and the simultaneous source-polynomial polar
  cancellation by `R0=2xy` replay. The companion identity is only a
  principal-part statement, as claimed; `R0` has negative value at `E_C`,
  which is allowed through the diagonal `dS` quotient and is not regular
  section membership.
- The wedge identity
  `d(Q dP+x dy)=(1-J) dx wedge dy` and the degree-five ODE obstruction on
  the `Q=0` fibre check. The `E_C` square-root parameter is formal; the
  actual source valuation is the `t=x` chart, as the note now states.

## Scope and first gap

The control is a polynomial-plane, finite-boundary, non-Keller example
showing that positive essential jets, a retained/missing endpoint and one
global polar primitive do not by themselves force contraction. It does not
provide a polynomial Keller counterexample, a complete finite-cycle/SG04
record, a target-infinity classification, or a universal specialization
theorem. The mandatory non-Keller/localized/cusp controls are used only at
their stated scopes.

The exact first unsupported implication remains:

> `J(P,Q)=1` on the same actual source forces
> `rho_{0,E}(C[P,Q])=C` for at least one missing divisor.

Finite Luna follow-ups are replay of the three chart embeddings and special
node separation, independent verification of the local lengths and degree
accounting, computation of any actual specialization algebra for a Keller
candidate, and preservation of the formal-versus-actual `E_C` valuation
distinction.

This review certifies the displayed equations and their control scope only;
it does not promote the author note in the canonical proof graph or close
JC2.
