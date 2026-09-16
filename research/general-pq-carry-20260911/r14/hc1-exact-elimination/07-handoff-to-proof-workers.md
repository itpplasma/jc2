# HC1 handoff

## To P1

Use the fixed-P syzygies as a reviewed finite-sector lemma only:

    J(x + lambda*x^16*y^56 + mu*x^8*y^20, Q)=1,
    supp(Q) subset [0,24]x[0,84]
    => lambda=mu=0 over C.

The proof is literal coefficient-ideal membership, with no parameter
inversion. It is useful as a template for searching for a universal
dominant-slope recurrence, but the current packet does not prove that
recurrence for arbitrary native P or complete H6 labels.

The fixed-A identity `J(A,Q)=A_Y Q_T` is a separate symbolic obstruction
for the X2 polynomialization route. It cannot be widened to moving A without
an additional argument.

## To X1 and C0

The raw compiler counts and the remote replay confirm that the reduced
fixed-P system has 27 variables before collision and 73 nonzero residual
equations, while the un-reduced corner rectangle has 3,101 variables and
5,603 equations. The R12-10 block elimination was intentionally not applied:
there is no complete H6/contact generator list in this packet. Any future
complete-sector compiler must supply those labels and preserve every zero,
rank, endpoint and source-mark stratum before invoking the cap transport.

The exact result roots, manifests and checksum files are under
`results/remote-scluster/`. Reproduce the local audit with

    python3 research/general-pq-carry-20260911/r14/hc1-exact-elimination/scripts/check_hc1_results.py

The sCluster jobs were `2791476` (exact controls) and `2791477` (modular
discovery). Their scheduler metadata and route are recorded in
`03-modular-runs.md`.

## To X2/P2

The rational three-sheet collision remains a rational control, not a JC2
counterexample. The known polynomialization fails by the displayed
nonconstant Jacobian, and every polynomial mate with its first component
fixed is excluded by the nonunit `A_Y`. The remaining problem is precisely
to classify simultaneous polynomial corrections `(A+Delta A,B+Delta B)` that
retain collision and constant Jacobian; no finite failed ansatz is promoted
as a universal obstruction.

## HC1 terminal status

HC1 produced exact scoped certificates and reproducible cluster evidence,
but neither an unrestricted JC2 proof nor a genuine polynomial Keller
counterexample. The R14_HC1 graph node therefore remains `OPEN`.
