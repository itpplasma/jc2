# Luna review: INV-B-5 fibre period obstruction

20 September 2026. **PASS WITH SCOPE; packet not promoted wholesale.**

## Passed statements

For a polynomial pair with constant Jacobian `J(P,Q)=delta`, polynomial de Rham
exactness gives

    Q dP + delta*x dy = dR,

and hence `[x dy]=0` on every smooth irreducible `P`- or `Q`-fibre. The same
argument gives `X dY - delta*x dy=dS` for any polynomial constant-Jacobian map,
so the fibre class is invariant under polynomial source automorphisms up to
the scalar `delta`.

The residue exact sequence correctly separates the `n_C-1` puncture-residue
coordinates from the `2 g_C` projective-period coordinates. The displayed
quasi-homogeneous/superelliptic calculation reduces the vanishing condition to

    v' f + (1/n) v f' = f,

whose solutions are `f=c(x-x_0)^m`; squarefree degree-at-least-two controls
therefore pass at their stated scope.

## First unsupported implication

The claimed universal exclusion of genus-one/genus-two one-place fibres under
`gcd(v(x),v(y))=1` is not proved: the packet stops after the superelliptic
family calculation. The version with `gcd>1` is conditional on an
Abhyankar--Moh input, and the all-genus statement is conjectural.

## Nonclaims

These are necessary conditions for a polynomial `P` having a polynomial
Jacobian mate. A mateless elliptic curve is only a falsifier of an unrestricted
curve claim, not a Keller counterexample. Do not use this packet to close B0,
E, or JC2.

**Verdict: scoped fibre-period lemma survives; universal period exclusion remains open.**
