# R1-TUBE: two-critical projection subattack

Date: 2026-09-21. Author: ChatGPT/Astra session. Status: DISCOVER / AUTHOR-PROOF, independent review pending.

## Ownership and scope

Unique lane: `research/frontier-prompts-20260921/R1-TUBE/session-astra-two-critical/`.
This is a narrow algebraic projection/realification subattack. The running Codex same-tube corridor owner, C/ source files, PLAN.md and authoritative graph are not edited. Parent `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION` remains OPEN.

First live main: `2657acd48a9351cdb3c1a2cc207c6fba19f4527e`.
Refreshes: `41532917e118acf92b36458a76da0586e16f6b2e`, `9bb6e5951cd4a5c24a2dcc872dfa319e6d46c697`, `1152a77be530d514fde106d032ce84d59143a93a` (immediately before this write).
The 9bb6 -> 1152 compare changes no C/264--296 proof dependency. It adds the asynchronous-cluster packet and other lane handoffs; no closed R1 producer is asserted by the refreshed PLAN.

## Exact new control

Let p=t^4+t^3+t^2 and q=t^5+t^4/2. This is a finite birational polynomial normalization with monic coprime coordinate degrees (4,5), one A6 point and exactly three ordinary nodes. At the A6 point the conductor is t^6 C[[t]], and its local ring modulo the conductor is span(1,p,p^2). Therefore the FULL canonical direction space of degree <=4 is exactly span(1,p): this is canonical R1, not a conductor-weight surrogate.

Nevertheless p'=t(4t^2+3t+2), q'=t^3(5t+2), gcd(p',q')=t, and both roots of 4t^2+3t+2 are smooth simple projection folds. Thus canonical R1 does NOT force all p-ramification into bad singularities. This refutes that geometric shortcut only; no Keller source, source-compatible action, or counterexample to existential tube generation is constructed.

The exact divided-difference resultant is t^6 D/8, where D=8t^6+24t^5+44t^4+60t^3+62t^2+42t+21. Exact gcd, subresultant, partner and transversality tests certify the three nodes and exhaustion. Paper details and the checker are the next coherent files in this lane.

## Computations already performed locally

Commands actually run:

    python /mnt/data/jc2-r1-snapshot/check_r1_smooth_folds.py
    python -m py_compile /mnt/data/jc2-r1-snapshot/check_r1_smooth_folds.py

Python 3.13.5; SymPy 1.14.0. Successful final checker SHA-256: 702c7e1d386e65559db0ed9bdadd07a92cb0c78ba451c41d9f76390bbf87d1ec.
Five mutation controls detected: changed resultant constant; falsely singular residual p-critical points; omitted conductor t^5 row; added t^3 term while retaining A6; illegal t^4 canonical direction. An initial implementation compared factored/expanded expressions structurally and failed; this was repaired to exact polynomial zero tests before the reported successful run. These tests certify this example's polynomial arithmetic, not topology or universal coverage.

## Repair being pursued, not a theorem yet

The other projection has q=t^4(t+1/2), one multiplicity-four singular fibre cluster, and just one other critical point t=-2/5, with q=8/3125. Investigate the all-degree class Q_n=t^(n-1)(t+1): realify its fixed Puiseux-characteristic coefficient strata, then prove an actual one-outside-puncture corridor. C/280 section 5 supplies a consumer only AFTER the actual marked disk/arc geometry has been proved. Do not replace it by a branch-cycle tree or a count of one remaining fold. Arbitrary winding remains a genuine obstruction to that shortcut.

Dependencies to retain: the canonical definition in C/canonical-parallel-slice-rigidity-20260921.md and C/265--266; original-source same-tube consumer C/284--285; controls C/295--296 and C/302. No red parent is promoted.

FIRST OPEN IMPLICATION: construct the required actual based corridor/transport for this repair, then extend beyond two-critical projections to every surviving canonical R1 member. Uniform R1 generation and full JC2 remain OPEN.
