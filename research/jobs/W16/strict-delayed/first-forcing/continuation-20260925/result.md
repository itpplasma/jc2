# Delayed first-forcing continuation: exactness-passing profile remains open

25 September 2026. **Scoped no-go on the present coefficient route.** I checked
whether the existing first-forcing coupling or the exactness classification
already gives the requested residual incompatibility. It does not. For the
first exactness-passing profile, the frozen same-pair equations reduce to the
full fixed-profile system in `../strict-tail-control/result.md`; that system
has an explicit exact-power/all-membership control only at `kappa=0`.
No claim about its `kappa!=0` locus follows from that control.

## Frozen scope and inputs

The task is the current `W16/strict-delayed/first-forcing` capsule: selected
`q_chart=1,n=3,beta=s`, one unchanged finite pair `P,Q` with nonzero constant
Jacobian, full power and Jacobian identities, and every literal membership
row. The earlier sibling packet only derives a cross-order coefficient
identity, and its independent review explicitly finds that identity equivalent
to the global Kummer exactness filter.

This continuation takes the smallest strict tuple exhibited for a passing
profile in the reviewed exactness packet:

```text
d=2, R=s^3(s-1), h=2, k=3, p=4, q=6,
delta=3, w=6, D=6, N=9.
```

The global exactness primitive is explicit: for `T^2=R`,
`d(2*T/s^2)=ds/T`. Thus this profile survives the already-reviewed filter.
This is a profile selection, not a construction of `P,Q`.

For this tuple, retain the complete same-pair system as given in
`../strict-tail-control/result.md`: all coefficients of `B^2-A^3=z^6G`,
all rows `r=0..10` of both displayed differential identities, and all
`H_j(P;u), H_j(Q;u)` for `0<=j<=4` and `0<=j<=6`. The coupled relation
from the first-forcing packet is `X_9'=c_*/sqrt(R)` for nonzero `c_*`;
its primitive exists here. Therefore neither the first-forcing relation nor
profile exactness contradicts this full system.

## Disposition

No elimination certificate or hand derivation of an incompatibility for
`kappa!=0` was obtained, and no exact full-array control with `kappa!=0`
was obtained. The available explicit array in the sibling strict-tail packet
has `kappa=0`, so it is not such a control. This continuation therefore
narrows the live question to the nonzero-Jacobian locus of the stated fixed
profile but does not close even that profile.

The next decisive calculation is an exact characteristic-zero treatment of
the entire fixed-profile polynomial system, saturated by `kappa*gamma`, with
the membership rows included simultaneously. Any result would exclude or
realize only this tuple/profile unless a separate uniform argument is proved.
No finite-prefix inference, delay bound, chart admission, source integrality,
W16 conclusion, or JC2 conclusion is made.

## Freeze

The base is the checkout commit recorded in `freeze.json`; the working tree
already contains unrelated edits and untracked research. Frozen input hashes
are recorded there against the exact working-tree bytes. This note changes
only this new continuation directory.
