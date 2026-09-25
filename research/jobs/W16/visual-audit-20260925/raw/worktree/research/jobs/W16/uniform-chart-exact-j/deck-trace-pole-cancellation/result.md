# Deck traces do not remove the retained reciprocal pole

## Theorem and scope

Use one actual-source frame from the reviewed common-normalization result:
`S=C[x,y]`, `K_s=Frac(S)`, `E=K_s(z)`, `z^L=x`, with deck group `mu_L` acting by
`z -> epsilon*z`, `y -> y`. The retained source divisor above `x=0` is
`z=0`. For a chart at actual missing prime `i`, put `r_i=L/q_i` and
`w_i=z^(r_i)`; its chart reciprocal is `u_i=1/w_i=z^(-r_i)`.

The trace over deck orbits is the character projector

```text
Tr_E/K_s(z^(-a)) = z^(-a) sum_(epsilon in mu_L) epsilon^(-a)
               = 0                         if L does not divide a,
               = L*x^(-a/L)                if L divides a.
```

Thus for `q_i>1`, `Tr(u_i)=0`, although `u_i` has valuation `-r_i` at
`z=0` and is not regular there. For `q_i=1`, `u_i=1/x` is invariant and
its trace is `L/x`, which still has a pole of order `L` at `z=0`. This
settles the trace-cancellation test: character cancellation can annihilate
the trace while preserving the individual retained pole; it cannot produce
reciprocal integrality.

## Differential principal parts

Write the two original outputs in the common source frame as `P(x,y),Q(x,y)`.
Their pullbacks are deck invariant, and

```text
dP = L*z^(L-1)*P_x dz + P_y dy,
dQ = L*z^(L-1)*Q_x dz + Q_y dy,
dP wedge dQ = L*kappa*z^(L-1) dz wedge dy.
```

The last identity is exactly the original-source equation
`P_x*Q_y-P_y*Q_x=kappa != 0`. Dividing the forms by `x=z^L` gives the
principal-part ledger

```text
dP/x = L*P_x dz/z + P_y dy/z^L,
dQ/x = L*Q_x dz/z + Q_y dy/z^L.
```

Both forms are invariant under the deck action. At `z=0`, the exact-J
identity implies `(P_y(0,y),Q_y(0,y))` is not the zero pair: if both
vanished identically, the Jacobian would vanish there. Hence at least one
dy coefficient has a pole of order `L`; the pair cannot cancel both
retained principal parts. This is the extra two-output consequence available
from exact J. It is a noncancellation statement about the coefficient
vector, not a character relation that makes either reciprocal regular.

## Closest control

The exact-J baseline `P=x, Q=y, kappa=1` gives `P(z^L,y)=z^L`,
`Q(z^L,y)=y`, `dP/x=L dz/z`, and `dQ/x=dy/z^L`. For every `L>1`,
`Tr(1/z)=0` although `1/z` has a pole at `z=0`; also
`Tr(1/x)=L/x` remains polar. This is an exact source-pair control for the
trace algebra, not an admitted missing-prime W16 source. The reviewed
q=1 arbitrary-jet family is a separate finite-prefix control with
nonconstant full Jacobian, so it cannot test or strengthen this exact-J
conclusion.

## First gap / falsifier

The proposed stronger cancellation would need a further identity beyond
`P_x Q_y-P_y Q_x=kappa` that changes the displayed character projection or
forces the polar coefficient vector to vanish. The exact-J identity instead
prevents simultaneous vanishing. No such additional identity follows from
common-frame chart membership: the reviewed all-chart intersection is the
ordinary normalization `A`, not the source ring, and it leaves `z=0` outside
the missing-prime chart opens.

A counterexample to the derivation above would have to violate one of these
explicit checks: a nontrivial character with nonzero orbit sum; a deck-invariant
form whose trace is not `L` times itself; or an exact-J pair with both
`P_y(0,y)` and `Q_y(0,y)` identically zero. Conversely, an integrality
argument from a trace must explain why the individual pole survives neither
at `z=0` nor in the source valuation; trace regularity alone is insufficient.

## Non-claims

This is a scoped trace and principal-part calculation, not a W16 contradiction.
It proves no integrality of `u_i` or `1/x`, no source-wide chart admission,
no character-sensitive cancellation beyond deck invariance and the stated
exact-J nonvanishing, and no inverse or JC2 result. It does not identify a
Kummer cover with the source field when `q_i>1`.
