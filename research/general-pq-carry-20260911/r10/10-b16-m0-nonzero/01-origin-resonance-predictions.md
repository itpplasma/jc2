# R10-10 origin resonance: frozen predictions

Decision: INVENT NEW PATH alongside the source quotient audit.
Status: predictions before computation, not a proved exclusion.
Base main: 2eee20e8262c66033c8242ba76061f175d71436d.

## Exact source equation being tested

Use m0=q(0), b=A'(0), c=[y^2]A. The actual-source corrected scalar equation, reconstructed from the reviewed family dictionary and R9-07 note 24, is E=0, where

    E=6(A-q^2/4+m0*q/4-b*y/6)^2 -4*y*A*A'
      -6(m0*q/4-b*y/6)^2 +b*y*q^2
      -3*m0*b*y^2*q -6*b^2*y^3.

The marked jets are q=m0+O(y^2), A=-m0^2/4+b*y-3*b*y^2+O(y^3). The parameters m0,b are nonzero. We do not replace the full polynomial identity by these jets.

## Predictions (freeze before symbolic expansion)

1. At the marked constant solution the linear coefficient of [y^n]A in the nth E-row is m0^2*(n-3). The cubic row is consequently resonant.
2. The quadratic row forces c=-3b when the other source values mu1=m0*b, mu0=-b^2 are used. Thus this jet is not an independent free coefficient in the actual source system.
3. The cubic row may yield an additional denominator-free constraint on b,m0 and [y^2]q. If it instead vanishes identically, record that fact, not an obstruction, and exploit the resulting free coefficient and nonresonant recurrence.
4. Any use of the resulting formal series for polynomial nonexistence must prove termination impossible; existence of a recurrence alone does not do so. No division except by m0,b or explicit nonzero rational integers is permitted.

## Algebraic verification plan

Expand E coefficientwise using independent jets, compare with an independently expanded factor identity

    3*(4*A-q^2)*(4*A-q^2+2*m0*q-4*b*y)
      =8*y*(4*A*(A'-b)+3*b*y*(m0*q+2*b*y)).

Retain coefficient-zero and repeated-root strata. Symbolic calculations are algebra only; every GitHub read/write remains through the connector. No full repository gate has yet run.
