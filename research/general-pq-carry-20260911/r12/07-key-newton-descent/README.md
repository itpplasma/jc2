# R12-07: key/Newton descent packet

Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-07-key-newton-descent-20260916`.

**Universal A-DESC is OPEN.** This packet contains written proofs of an
exhaustive restricted-group descent, an impossible base case, and repairs;
it is not a universal terminal theorem. Independent mathematical review is
pending. Neither H9/H10 nor unrestricted JC2 is promoted.

Read `00-working-packet.md` for the exact mission and remaining obligation,
`01-newton-face-repair.md` for the old first-step failure and all-row repair,
`02-dynamic-centering-and-base.md` for translations and the impossible base,
`03-invariant-and-legality-audit.md` for defeated mechanisms, and
`04-low-weight-shear-descent.md` for the strongest result.

## Strongest theorem

With N=floor(n/m), the actual target group

    (P,Q) -> (P-a,Q+h(P)),   a in C, deg h<=N

preserves the full polynomial Keller equation and the displayed terminal
chart, and has EXACT affine key orbit

    K + C Q_x + sum_(k=0)^N C P^k P_x.

The general leading-key power identity forces legal strict degree pivots
precisely at ell in {n*dT} union {j*m*dT:1<=j<=N+1}. This covers non-pure
edges too. Strict descent takes at most N+2 steps; an x-independent terminal
key is impossible. A positive-degree stopping state outside that pivot set
cannot be lowered by ANY finite composition in this group. Its exclusion
or a genuinely different fully marked transformation is still missing.
Additional numerically fixed U1 endpoint/deck/moment labels require verified
transport, not an assertion that a polynomial exact-form change is harmless.

## Reproduction

Python 3.10+ and SymPy are required. From the repository root:

```sh
python3 research/general-pq-carry-20260911/r12/07-key-newton-descent/check_key_newton_descent.py
python3 research/general-pq-carry-20260911/r12/07-key-newton-descent/verify_packet.py --repo-root .
```

The recorded run uses Python 3.13.5, SymPy 1.14.0: **496 exact assertions PASS**.
The independent oracle uses standard-library Fraction-based sparse Laurent
convolution and a separate binomial decoder, compared with SymPy substitution
and differentiation. Controls include repeated roots, dual-number coefficient
components, the old checker falsifier, genuine polynomial Keller maps and
explicitly nonterminal/non-Keller controls. Every control's scope is stated.

`results.json` records the run. `manifest.json` pins all packet files and the
worker PLAN/proof-graph snapshots by SHA256 and Git blob hash. The verifier
replays the packet checker and checks the recorded assertion groups; it does
NOT run or impersonate the full repository integration/freeze gate.

The controller must independently review the new proofs, register/freeze at
the accepted scope, and run the complete repository gate before promotion.
The original R11 packets are not overwritten by this worker.
