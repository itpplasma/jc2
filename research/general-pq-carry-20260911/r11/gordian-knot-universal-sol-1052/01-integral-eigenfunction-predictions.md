# Chunk 2 — integral negative-eigenfunction obstruction

Date: 2026-09-16
Base main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Relevant sibling pins rechecked: R12-04 `a48d2722f04e2d59cf5e8779d091c6c874b8d532`; R12-15 `4823b672328a45217266dad3b6ee08f77d852df3`.

**FOLLOW THROUGH**

## Next executable target

Prove the following theorem independently and then test it against the R12-04 algebraic/nonrational controls.

> Let `R=C[x,y]`, let `P0,Q0 in R` satisfy `J(P0,Q0)=kappa in C*`, and let
> `V=m P0 dP+n Q0 dQ`, with `m,n>0` and the Keller coordinate derivations.
> Let `E/Frac(R)` be finite algebraic, with the unique extension of `V`.
> If `0 != Y in E` is integral over `R` and `V(Y)=lambda Y` for a rational
> (indeed complex) number `lambda` whose real value is negative, then a
> contradiction follows.

The intended algebraic proof is stronger than a stable-lattice argument:

1. target-translate so that one affine source point satisfies `P0=Q0=0`;
2. show `R` has no nonzero `V`-eigenpolynomial of negative eigenvalue, using the completed local ring and the fact that `P0,Q0` are regular parameters;
3. if `Y` is integral, every conjugate is integral, so every coefficient of its monic minimal polynomial over `L=Frac(R)` is integral over `R`; normality of `R` puts those coefficients in `R`;
4. uniqueness of derivation extension and minimal-polynomial differentiation should force the coefficient of `T^(d-i)` to have eigenvalue `i*lambda`;
5. all nonleading coefficients then vanish, making the minimal polynomial `T^d`, impossible for nonzero `Y`.

## Predictions / controls

- The theorem should reject the R12-04 algebraic terminal eigenfunctions by showing their algebraic equations are necessarily nonmonic over `R`; this is expected, not a counterexample.
- The theorem must NOT claim that every algebraic eigenfunction is nonintegral for positive weight: adjoining a square root of a positive-weight polynomial is a control.
- No finite-etale or Galois hypothesis should be needed.
- No use of the Sol rational-eigenfunction theorem should be needed.
- The exact remaining H9 bridge, if the theorem is correct, becomes:

  `complete marked polynomial Keller source => normalized terminal formal eigenfunction is integral over C[x,y]`.

This is strictly weaker than rational globalization and should be compared to the finite-support/descent marks and the R12-15 resonance denominators.

## Falsifier

A finite algebraic extension `E/L` containing a nonzero **integral** negative-weight eigenvector for a positive Euler field with `P0,Q0` regular parameters would falsify the theorem. Search first in monomial extensions before consuming it downstream.
