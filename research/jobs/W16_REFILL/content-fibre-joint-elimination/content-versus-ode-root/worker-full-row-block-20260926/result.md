# Marked content root: full-row elimination block

26 September 2026. **Scoped block; no full-array verdict.** I tested whether
forcing high vanishing of the first non-top coefficient already conflicts
with its literal-membership degree budget. The reviewed ODE and endpoint
conditions leave room, so this local route does not separate the full system.

For a concrete arithmetic control, take `d=3`, `h=2`, `k=3`,
`r=(s-a)^9`, and `S=(s-a)^6`. These satisfy `p=dh=6`, `q=dk=9`,
`gcd(h,k)=1`, `deg(r)=3d`, and the reviewed content-root relation
`ord_a(S)=2 ord_a(r)/d=6`. The rational function
`Z=-(eta/4)(s-a)^(-5)` satisfies `2SZ'+S'Z=eta` for every nonzero `eta`:
`2(s-a)^6 Z' = (5eta/2)` and `6(s-a)^5 Z = -(3eta/2)`.
This is only an ODE and local-order control, not a polynomial pair or a
solution of any full coefficient system.

The reviewed Wronskian order formula then gives
`ord_a(A_1)=13` at a P-zero content root and, symmetrically,
`ord_a(B_1)=22` at a Q-zero content root. The top membership row permits a
possible cancellation of its single negative-power term, so the coarse degree
budgets are `deg(A_1)<=3(p-1)+1=16` and
`deg(B_1)<=3(q-1)+1=25` in this maximal-leading-degree profile. Thus the
forced local orders do not exceed even these coarse global bounds. Endpoint
multiplicity plus a coefficient degree count cannot close the bridge by
itself.

The first unresolved step is genuinely joint: substitute the forced marked
fibre (`P(a,t)=0`, `Q(a,t)=ct+e`, `P_s(a,t)=kappa/c`, or the symmetric
case) into the *same* finite arrays and eliminate the prescribed
`P_(p-1), Q_(q-1)` membership tails against the second common-power row and
the first coupled Jacobian row. Continue through every `R`, `J`, and literal
`H^P_j,H^Q_j` row, including the opposite endpoint, and retain polynomial
termination and `kappa!=0`. Keep the `D=1` coefficient equation separate;
the `D>=2` relation between the two first corrections does not hold there.
A contradiction, if found, must use both endpoint systems on this one pair.
No complete compatible array is exhibited here.

At `Pi_P=Pi_Q=1`, `K_P=K_Q=0`: there is no marked content endpoint and the
content-root argument supplies no restriction. This boundary must be decided
from the full `R/J/H` system independently.

## Provenance and limits

- Worktree: `/tmp/jc2-wave10-lead3-20260926`.
- Base commit: `ed9230009c89fd517192009ba057ac9b87f4ecdd`.
- Inputs: `research/jobs/W16/strict-delta-one/strict-membership/result.md`,
  `research/jobs/W16/equality-strictness/vertical-content/result.md`, and
  `research/jobs/W16_REFILL/content-fibre-joint-elimination/content-membership-rows/continuation-worker-wave8-20260926/result.md`.
- Scope is the selected strict `q_chart=1,n=3,beta=s`, delta-one carrier.
  No chart admission, universal source coverage, W16 closure, or JC2 conclusion
  follows.
