# Independent Luna Max review — ramification/leakage dichotomy

## Verdict

`PASS WITH SCOPE`.

The review is frozen against `main@491156448275a192d17fb8fca05aa74622829bb8`.
The audited note is

```text
02-terminal-transverse-dichotomy.md
  e1dfdd31110482b21de01ae5b90ff6057dc5c2618ffe54e1dfd3a2c5f695dfa0
```

The independent derivation replay returned `10/10 PASS`; the related terminal
Newton checker returned `PASS: 78/78 exact checks`.

## Passed statement

Given the terminal recurrence and `A'=g a`, `B'=g b` with `gcd(a,b)=1`,
each normalized row satisfies

```text
D_(m-1) = m (A_m B' - B_m A') = 0,
```

so unique factorization in `C[W]` gives
`(A_m,B_m)=h_m(a,b)`. A polynomial tangent reparametrization changes the
primitive scalar by `g c`; therefore the row is removable exactly when
`g | h_m`. If every row through `delta-2` is removable, the endpoint relation
has a nonzero constant on the right and forces `g` to be a unit, yielding

```text
A_(delta-1) B' - B_(delta-1) A'
  = kappa / ((delta-1) alpha).
```

The audit independently checked the UFD divisibility, the functional tangent
shift (not a constant-only shift), the endpoint degree argument, and an
abstract Branch-L control. The implicit hypothesis that `A'` and `B'` are
not both identically zero is automatic in the intended `r,s >= 2` sector;
otherwise the endpoint is already impossible.

## Boundary and first unsupported bridge

The result is terminal algebra in the reduced chart. It does not prove native
RNS divisibility `g | h_m`, exclude an abstract leakage branch using original
plane polynomiality, or eliminate immersed nodal normalizations. It also does
not supply a polynomial inverse or a JC2 conclusion.
