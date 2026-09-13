# Source-Euler proof checkpoint and executable handoff

13 September 2026. PROVED HERE at the stated scopes; independently audited.
JC2 is OPEN.
This file is a reader map for the mathematical checkpoint, not a new dashboard.

Read in order:

1. `full-carry-residue-pairing.md`: exact full moving-root coefficient
   Jacobian, resultant determinant and constructive inverse on actual branches.
2. `source-euler-single-mode-exclusion.md`: the residual single noncomposition
   Magnus-mode sector is impossible, with arbitrary moving D and all digits.
3. `initial-fibre-finite-source-reconstruction.md`: a finite necessary-and-
   sufficient source-polynomiality test at Taylor order L=n+m-1, followed by
   the exact marked-ideal tests for original-plane polynomial descent.

The next general task is the multimode forcing identity and its finite source
support ideal, with every Magnus parameter and zero stratum retained. Do not
interpret the single-mode result as an exclusion of all one-digit states or
as a proof of the whole problem. Do not replace the finite source Taylor
cutoff by an unjustified endpoint bracket-depth cutoff. The full primitive
system exclusion on current main is preserved. Its source-residue theorem
also forces kappa0=0 on every accepted depressed source branch.

Run both exact checkers from this directory:

```sh
python check_full_carry_residue_pairing.py
python check_initial_fibre_reconstruction.py
```

They need Python 3 and SymPy. `source-euler-replay-20260913.txt` records the
actual successful self-audit execution, including an explicit multimode
initial packet rejected by a nonzero forbidden third source-Taylor coefficient.
This does not prove all multimode initial packets empty.

Prior art: GGV arXiv:1406.0886v3 already proves canonical-system invertibility,
finiteness and homogeneous rigidity. The individual proofs state that scope
and independently derive the formulas used here. No priority claim is made.

## Integration and independent review

The delivered ZIP has SHA256
`53de315c0c557a206b8dbf015abdd8d5da1ccd304a27b97c60e2670ef9808094`;
its embedded patch matches the separate download, SHA256
`e13c03aa28a4a1d3360d0f6cf3f644e2b78d975826665fcaa478c061a9a6e5ca`.
The payload manifest was checked before integration at main
`9c1e3b7568c8f7b5816408912e79c991696b4601`.

Independent review passed the pairing and Euler proofs at their original
member hashes `29377d134e7f936a1404501309640db7bd3457e997e1f50af388817c07cfe83e`
and `65658fd1618334bdfa8a2a8216f8bf401fe96a8b1642fe61afc40ea631d8c54e`.
It checked the full-window error order, repeated-root pairing, resultant
normalization, nonzero source flux, D-adic ranks and retained multimode
forcing. No mathematical repair was needed.

A separate review passed reconstruction from member hash
`3bdab7941454f74ae2bfc63904c3c5284e0699e4762654c3732bffede4322626`.
Integration distinguishes the declared cap m=beta*q from actual degree in
the resultant denominator. It also replaces the delivered fourth mislabeled
Keller control (Jacobian 2x+1) by A=(t^2+x)^2+t, B=t^2+x, whose Jacobian
is -1. Its exact packet window, nonlinear source trajectory and recurrence
were checked independently. Both final checkers reproduce the recorded
output. The review hashes are
`4b001de1e56d4a8cd8f027561f4df9995a575c14ff001e156eb93312480dce38`
and `876190a285f55efe0d94a124bbdc3e6c96ae1b7e6340a5d59023dcfd98d5ae92`.
