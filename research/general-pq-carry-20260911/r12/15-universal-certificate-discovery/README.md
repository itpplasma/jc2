# R12-15 universal certificate discovery

Read `REPORT.md` for proofs, exact hypotheses, countercontrols and downstream
interfaces. Author proofs await independent mathematical review; H9/H10 remain
open. These are canonical-source RESPONSE certificates, not yet a separator
of the complete raw H10 matrix.

## Reproduce

Tested with Python 3.13.5 and SymPy 1.14.0. From this directory:

```sh
python3 check.py --json results.json
```

Expected result: `PASS: 719 exact assertion groups; no float arithmetic`.
The all-degree/all-depth claims are proved in the report, not extrapolated
from these finite regression ranges.

`certificates.py` produces the Toeplitz diagonalization, cyclic-cokernel
separator, unit cofactor certificate, exact contact recursion and resonance
list. `check.py` uses independent polynomial-division, finite-binomial,
cofactor and rational-identity oracles. `results.json` records the executed
checks. `integration.json` is a scoped controller handoff, not a promotion.

Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-15-universal-certificate-discovery-20260916`.
The frozen pre-computation packet is `00-working-packet.md`, committed in
`5afdd815ed353f902cc516b345f649f46acd67e5`.

The full repository gate was not run in this connected-file workspace.
