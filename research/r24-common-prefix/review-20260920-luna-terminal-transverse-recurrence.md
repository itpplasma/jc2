# Independent Luna Max review — terminal transverse recurrence

## Verdict

`PASS WITH SCOPE`.

The review is frozen against `main@b7abac94057e487bc637e9b34490060bad6fdb36`.
The audited note and checker are:

```text
02-terminal-transverse-dichotomy.md
  e1dfdd31110482b21de01ae5b90ff6057dc5c2618ffe54e1dfd3a2c5f695dfa0
check_terminal_newton.py
  1af2b0b57360cb3552829c94b08c0dbfbe3c5407796e7ca5f33513f0575c4320
```

The exact replay returned:

```text
PASS: 78/78 exact checks
```

## Passed statement

For `x=t z`, `y=t^(-2)/z`, and
`z=z_*(t)+t^Delta W`, direct differentiation gives

```text
det d(x,y)/d(t,W) = t^(Delta-2)/z.
```

The `z_t` terms cancel. Therefore a constant Jacobian `kappa` gives
`J_(t,W)(P,Q)=kappa*t^(Delta-2)/z`, so the transformed coefficient rows
obey `D_k=0` for `k<Delta-2` and `D_(Delta-2)=kappa/alpha`. Direct Leibniz
expansion gives, without an index shift,

```text
D_k = sum_(i+j=k+1) i (A_i B_j' - B_i A_j').
```

The audit independently checked the determinant, the recurrence, the
endpoint coefficient, Faber identities, and hostile native controls. No
repair was needed.

## Boundary and first unsupported bridge

The recurrence is an exact reduced-jet identity, with the row split conditional
on the inherited global Keller hypothesis. It does not establish that an
arbitrary global polynomial source realizes this terminal jet, nor does it
derive native support or residual-class exclusion. No unrestricted JC2
conclusion follows.
