# Fixed-profile nilpotence test: bounded computation, no verdict

## Claim scope

The only profile is

```text
d=2, R=s^3(s-1), h=2, k=3, p=4, q=6, delta=3, D=6,
P leading t^4 coefficient R^2, Q leading t^6 coefficient R^3.
```

The source is the frozen exact coefficient system with 296 rows in
`inputs/fixed_profile_system.sing`. The membership data and direct source
substitution check are pinned in `freeze.json`; the job's independent v2
review and the continuation review are also input-hashed. No recurrence
truncation, tangent test, or finite-field calculation is used.

The target is to prove an explicit `(gamma*kappa)^N` belongs to the original
unsaturated ideal, or to produce a rational unit certificate for its
Rabinowitsch ideal. Neither was obtained.

## Exact reductions and transfer

`build_linear_quotient.py` reads all 296 frozen source rows. It verifies the
37 homogeneous linear rows, their exact rank 16, and annihilation of every
such row by the rational RREF substitution. The resulting 59-variable,
239-generator ideal is isomorphic to the original quotient by those actual
linear source generators; it retains `gamma` and `kappa` and contains no
Rabinowitsch row.

One bounded `modStd(I,1)` run on this exact unsaturated quotient was asked to
test `(gamma*kappa)^N` for `1<=N<=8` and write a checked `lift` certificate
when any remainder vanished. The 120-second timeout occurred before any
basis or target remainder was printed. Thus none of these powers was
classified.

The second test uses the prior frozen exact reductions only as a radical
quotient. Their source rows imply

```text
b5_13^2 = b5_3^2 = b5_4^4 = b5_12^6 = 0,
```

so the ideal `N0=(b5_13,b5_3,b5_4,b5_12)` has `N0^11` contained in the
original coefficient ideal. `verify_nilpotents.py` independently checks
these exact row identities and Groebner remainders in the 59-variable
linear quotient. The exact later linear substitutions and the unit
coefficient eliminations for `gamma` and `kappa` preserve the quotient
equations; the target image is the polynomial `F` recorded in
`radical_quotient.json`.

Consequently, a certificate `F^N` in the 50-variable, 177-generator
nilpotent quotient would imply

```text
(gamma*kappa)^(11*N) belongs to the original 296-row ideal.
```

This transfer uses `F^N` in `I+N0` and `N0^11 subset I`: in the original
quotient, `(F^N)^11` is the eleventh power of an element of the nilpotent
ideal. The corresponding characteristic-zero `modStd` query for `N=1..8`
also reached its 120-second timeout with empty stdout, before any target
remainder or certificate was produced.

## Checks, blocker, and next exact step

Python compilation passed. Both quotient builders checked their pinned input
hashes and exact equation/variable counts. The nilpotence checker reports
`NILPOTENCE_CHECK=PASS`, coordinate exponents `2,2,4,6`, and ideal exponent
`11`. Both Singular runs were bounded at 120 seconds and returned exit 124;
`runs.json` records the commands and outcomes. No certificate file exists.

The obstruction is standard-basis construction on the unsaturated exact
ideals: the direct 59-variable ideal and the smaller 50-variable radical
quotient both exceeded the cap before Singular returned a basis. This is no
evidence either for or against nilpotence of `gamma*kappa`. The next useful
step is a focused source-row identity or a traceable elimination block that
proves one specific power of `F` in the 50-variable ideal; absent that, an
unbounded global basis search should not be repeated.
