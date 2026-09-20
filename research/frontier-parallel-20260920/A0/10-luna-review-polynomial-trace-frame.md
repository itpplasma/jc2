# Luna review: A0-09 polynomial trace frame

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`09-polynomial-trace-frame-and-ramification-class.md` at current main. This
receipt reviews the stated algebra only; it does not certify upstream A0-05
saturation or holonomicity assumptions.

## Reviewed claim

For a polynomial Keller pair with `A=C[P,Q]`, finite normalizer `Cbar`,
actual open source `B=C[x,y]`, and the stated differential hull, the finite
normalizer is finite locally free over `A`. A trace-dual frame gives

`Tr(sum h_i dg_i) = (1/2)d log(det Tr(g_i g_j))`.

Under the reviewed open-source/codifferent adapter, the associated derivative
class lies in the height-one-saturated hull and has trace zero. At a tame
factor `h=t^e`, the normal component is

`((e-1)/(2e)) dh/h`,

and the first-derivative pairing has rank `sum f_i(e_i-1)`, equal to the
discriminant order. The antidiagonal local Gram blocks and nonvanishing
residue argument are correct under those hypotheses.

## Scope and controls

- Finite local freeness follows from normality/Cohen--Macaulayness and
  miracle flatness (or reflexivity on the regular target surface).
- The trace-frame identities and tame local computations are consistent;
  unramified missing factors contribute zero to this class.
- The localized Jacobian-one, non-Keller, and automorphism controls are used
  at their stated scopes and do not falsify the conditional calculations.
- Differentiating once more does not force pole cancellation: the
  `Tr(a D^2 b)` term can cancel the apparent simple pole.

## First unsupported implication

The load-bearing bridge remains the upstream assertion that the global
codifferent lies in the polynomial source and is height-one saturated, plus
the still-unproved restricted-primitive/annihilation statement. Even granting
those inputs, the note proves a nonzero class in the hull's de Rham complex,
not that the class survives the required global source quotient or contradicts
`J(P,Q)=1`.

Thus A0 remains open; this is a reviewed source-global candidate, not trace
regularity and not a JC2 proof.
