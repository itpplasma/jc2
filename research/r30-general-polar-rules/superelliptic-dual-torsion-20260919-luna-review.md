# Independent Luna Max review — source-linked dual and torsion family

20 September 2026. This review is independent of the AUTHOR note and does not
edit or promote PLAN, the proof graph, or the frozen verification receipt.

## Verdict and frozen inputs

**PASS WITH SCOPE.** The displayed superelliptic family has a correct
all-parameter field reduction, rational-time classification, canonical dual in
the nonexact sectors, and finite-fiber annihilator/pole argument. The result is
not a source-uniform theorem.

Frozen at `main@064e0e768b0e446ca5e1280769f0b0ce65a2c5e`:

| input | SHA-256 |
|---|---|
| `superelliptic-dual-torsion-20260919.md` | `a3fbde5c8e2a427e11bf79c54bd518cd25944d296084dc9914eb5ecbd0f5a684` |
| `superelliptic_source_certificates.py` | `fd92e276095b970c7225a769f4399b1303ac773c8fb49c3cb7245a332e4ad2b7` |
| `check_superelliptic_source_certificates.py` | `eefb0f5ffe7425c77688e699c93f3cb046a01de4bf441d83cb5aafd6b16bb281` |
| `verification_superelliptic_source_certificates.json` | `9e2639bbf04b241dc347107ad6499eb097ce186e26818ff33cc1ff398e5ce3ee` |

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_superelliptic_source_certificates.py
PASS_EXACT_CONTROLS
```

Current replay used Python 3.14.6 and SymPy 1.14.0. It reports 108 exact
ODE cases, 24 dual-annihilation checks, 8 rational-time and pole-coefficient
cases, 11 prefix shears, and 5 invalid-source controls. The counts and source
hashes agree with the committed receipt; the receipt was recorded under a
different Python runtime.

## Mathematical audit

The identity

```text
L = C(p)(T)(y),
y^(rn) = T(T+rd)^(r-1)/p^(r-1)
```

is exact. Eisenstein at `T=0`, including after extending the constant field,
gives degree `rn`, geometric integrality, and constant field `C(p)` for the
time derivation. The cyclic action `y -> zeta*y` has the required character;
projecting a rational primitive to character `-b` gives

```text
T(T+rd)H' - (b/n)(T+d)H = 1/(rn).
```

The ordinary, `T=0`, and `T=-rd` pole coefficients are all nonzero. Hence a
rational solution is polynomial, its degree is `b/n`, and the recurrence is
solvable exactly when `n | b` and `r` does not divide `b/n`. In the nonexact
sectors, two-pole reduction and the moment functional give a `C[P]`-linear
dual killing every Jacobian image but taking `1` to `1`.

In the exact sectors, `H(0) != 0`, so `R=H(T)/y^b` has a genuine order-`b`
pole on `y=0`. Since `P-c=yS`, `S(x,0)=rd q'(0) != 0`, and `S` is nonconstant,
the fiber has a second disjoint component on which `R` is regular. A rational
function of `P` has the same principal part on every component of a fiber, so
the pole mismatch excludes polynomial mates. Clearing the pole gives
`U=S^b H(T)` and `J(P,U)=(P-c)^b`; the same mismatch proves the exact
annihilator of `[1]` is `((p-c)^b)`.

The exceptional strata listed in the note are covered: `q(0)=0`, vanishing
higher coefficients, degree loss and residual-factor changes do not affect the
nonzero scalar `rd q'(0)`. The exclusions `d=0`, `b=0`, and `q'(0)=0` are real
critical/non-submersion strata, not omitted generic cases.

## First unsupported bridge and nonclaims

The first unsupported implication is:

```text
arbitrary minimal/RNS source
  => the displayed superelliptic family (or an analogous trace/pole invariant).
```

The matrix interpretation additionally depends on the unreviewed native-pencil
AUTHOR theorem and target-annihilator bridge. The packet does not establish
arbitrary-RNS transport, universal source coverage, or unrestricted JC2.
