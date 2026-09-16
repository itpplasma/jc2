# R15-HC2 Poisson elimination: provenance and first checkpoint

Date: 2026-09-16. This is an exact-computation packet, not a terminal JC2 claim.

## Frozen heads

- Base main: `2918f53dd669cb0c0dabb99a2375e3bd8958d2f0`.
- R14-X2: `a4a52d98d2058675f488e89827dcbbd79e2d388f`.
- R14-HC1: `90d6a6ee02a6c31e7edfdaae216076705be4d583`.
- R14-C0: `55515c490756ad1c0de3b97f4c98963570351c85`.
- R14-X1: `d0ee708e578ef963c3f1d3625a84df4c7a64df63`.
- R14-P1: `47883e8100dfb765a3f5799d71ea57018c9d0a67`.
- R14-P2: `f6176582959f98af00eb45a2a3be2e765b3fa282`.
- No R15 branch, including X1, appeared in the initial branch search.

Read only the requested X2 and HC1 source files. No H9/H10 files were opened.
X2 input Git blob IDs: native producer `58f40b14422fe13c8b84d0eb1aa8a2d76e76903c`; candidates `6d67bd74bb71a0f6cadea2d1d9d3435d248039a5`; construction checker `2222b4a26b392a78240034d6696d2a07b68b763b`. HC1 status `d2c86ef575a140b1d88aa0150e118652070a4a4c`; handoff `81cee78b7b92ea2bf7a6791e49963074f4e62f6b`.

The supplied HC1 status and handoff describe an older native-plane fixed-P calculation, not a measured Poisson support. No Poisson benchmark support is specified in the five requested files. It would be inaccurate to claim to have replayed such a measurement. This packet instead declares its own Poisson supports explicitly.

## Execution environment and transport

Python 3.13.5, SymPy 1.14.0. Local exact rational computation. Sparse bracket arithmetic is implemented independently of the symbolic differential/remainder checker. Singular, msolve, Macaulay2, Sage, Nemo/Julia and python-flint were not found by local preflight. This is not a claimed replay on the HC1 cluster. Direct container Git networking failed at DNS resolution; branch checkpoints use the connected GitHub API.

## Executed replay at this checkpoint

- 100 comparisons of a sparse normal-form bracket implementation with independently differentiated/reduced SymPy expressions, with deterministic mixed sparse inputs and n=2,4,6,8.
- 2,592 exact monomial checks of the q- and r-Hamiltonian dual formulas, for 2,692 core checks in total.
- Native defining relation, all three native Jacobian identities, all three collision coordinates, the sum-of-two-brackets control, and the three Casimir checks for each n=2,4,6,8: 44 exact assertions.
- Independent decoding and checking of all four frozen X2 candidate controls. Rational colliding controls remain nonpolynomial. The polynomialized colliding control has Jacobian -8*y*(y-1)*(y+2)^2/81. The automorphism control has Jacobian one and no displayed collision. None is a terminal candidate.

No bracket-one pair has been found at this checkpoint. Code, exact duals, bilinear generators and component recurrences are being added in subsequent checkpoints of this same execution.
