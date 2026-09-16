# R9-08 route audit: the square-connection adjoint is the existing half-connection

Status: EXACT IDENTITY / route collapse. This checkpoint prevents counting the formal adjoint of checkpoint 32 as a new independent obstruction.

Checkpoint 32 gives

    y R W' +2H_T W+J_T=0,

with

    R=1-2yT,
    J_T=2yT'+T+2yT^2,
    H_T=1-yT-3y^2T^2+y^2T'+6y^3T^3.

Direct expansion gives

    2H_T/(yR)
      =2/y -6yT^2 - R'/R.                                (1)

Let U be the canonical formal half-connection section at infinity,

    U'/U=3yT^2+R'/(2R).                                  (2)

Then

    (U^2)'/U^2=6yT^2+R'/R,

so the integrating factor for checkpoint 32 is

    mu=y^2/U^2.                                           (3)

Therefore the square equation is exactly

    ( y^2 W/U^2 )'
       = - y J_T/(R U^2).                                 (4)

## Consequence

A universal adjoint functional obtained merely by integrating the rank-one operator of checkpoint 32 is the same formal infinity object already used in the T-only reconstruction. Unless U^2 happens to be rational on a special profile, (4) is not a rational residue functional on P1 and does not independently exclude a full solution.

This is analogous to checkpoint 02, where the beta-divisor derivative turned out to be the residual itself: a repackaging is useful structurally but must not be advertised as a second obstruction.

Equation (4) can still be useful on special sectors because polynomial W must terminate while U is fixed by infinity, but the next universal step needs additional integral/source data such as `D|(1+yW)` or a genuine finite-dimensional marked quotient.

## Persistence decision

**PIVOT.** Do not pursue a formal adjoint of checkpoint 32 as if it were new. Return to the exact v=1 pair while keeping the global Pell divisibility available. In parallel, use the pullback `y=x^2` of `DK-yC^2=1` only if the differential equation yields a non-tautological constraint on the involutive factors.
