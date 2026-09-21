# Route A: source-forcing continuation, not another trace detector

21 September 2026. Author: GPT-6 Astra Pro. User-authorized continuation.
Initial main: 958d25f2a53f0c6ab55e01cba46c9690a8b662f7.
Final dependency refresh: bfdf7a23d5760869451fbc32074902e398d6b0ab.

Status: substantive author checkpoint published; fresh independent review pending. Unrestricted JC2, universal first-trace regularity and the one-prime/simple-pole exclusion remain OPEN. This is not a proof-completion claim.

## Owned scope and authority

Own only SF-958d25f2-astra. Preserve AP, AG, C, R1, H_B, union, BP22 and T123 authors. No shared working tree is visible in this connector session. PLAN.md remains the authoritative queue; handoff.md contains proposed integration entries rather than replacing it. No authoritative theorem status was promoted.

The latest comparison from the frozen handoff commit a1ab055ecec25486dc0d6a7fd125ed644d063b48 to bfdf7a23 changes PLAN, graph/ledger and an unrelated R1 straight-arm review. It changes no SF file or directly used AP/AG/A0 proof input.

## Results now available

1. `01-collar-coefficients-and-trace-kernel.md`: under the actual unique-missing/simple-pole hypotheses, the centered low power has class

       [x^r-Tr(x^r)/mu]=kappa*f*c_(r+1)*eta_D,
       0<=r<=a-1.

   The first nonzero collar coefficient yields a specific nonzero A0 class despite regularity of that low-power scalar trace. This identifies rather than annihilates the obstruction. The exponent is not a total source-degree bound.

2. `02-source-translation-and-target-descent.md`: for delta=partial_x in the AP-normalized source, delta(S) subset S iff m=a. When it holds, the LND has no slice in S. Descent to the TARGET ring R would force inversion by the classical equivariant consumer, but is not proved. Explicit finite non-Keller controls distinguish normalization preservation from target descent and show that trace-averaging an LND need not preserve local nilpotence.

3. `03-cyclic-chart-source-guard.md`: the new normal-form packet's x=w^q base change is ramified on the retained w=0 line for q>1, so its asserted GLOBAL etale/free cover is not valid as written. Punctured/local chart calculations may survive. This does not prove q=1 and is not a blanket rejection of the chart programme.

4. `04-puiseux-resonance-coefficient.md`: if the original pair is polynomial Keller and its displayed Puiseux-chart pullback is also polynomial, the coefficient b_a of beta is zero for EVERY q,a>=1. This is a source-forced all-index restriction for the existing chart worker, independent of the invalid global-etale premise. Remaining coefficients and universal chart applicability are still open.

## Exact remaining source implication

The reviewed AP/AG theorem constructs an actual source coordinate W whose total first trace has poles on all nonproper components of any hypothetical nonproper Keller source. No source-global argument in this packet forces Tr(W) regular or contradicts its leading moment. Neither the new kernel-class formula, normalizer LND, nor b_a=0 may be relabelled as that missing theorem.

In the restricted simple-pole sector one must annihilate the explicit nonzero class by a genuinely independent source mechanism, force target-ring descent, or prove the remaining detecting trace regular. Outside it, no universal simple-pole coordinate or one-prime reduction is supplied. The old separated all-k trace tests remain saturated and are not reopened.

## Evidence and publication

`handoff.md` freezes exact proof/checker blobs, the independent-review request, source applicability guards, and the integration proposal. It also corrects the incoming chart handoff's degree scope: the substitution has degree q*mu, specializing to 2*a*q only under the separate R1 equality mu=2*a. Smoothness of Y is another stated chart hypothesis, not automatic for arbitrary one-prime inputs.

The standalone checker `check_sf.py` was run twice successfully with byte-identical output, and byte compilation passed. It has 2,810 exact assertions; Python 3.13.5 and SymPy 1.14.0. Its local Git blob equals remotely fetched c2057a7f2e107491137183bbe6af0a0e0559a9fd. These are author finite regression checks, not a proof of source applicability or a fresh independent mathematical audit.

Actual remote-main checkpoints before this final status update:

- a8456ff6: task and ownership;
- 4e63e465: collar/kernel formula;
- d25b395b: source translation / target descent;
- 50a346ae: cyclic retained-source guard;
- c4e852eb: all-index chart resonance vanishing;
- 758bede5: executed checker;
- 1aecdeeb: exponent-versus-degree wording correction;
- a1ab055e: frozen handoff, checks and review request.

All writes used authenticated Contents-API commits to main, without force or deletion. One genuine concurrent-head conflict was reconciled by refreshing and retrying the new-file write. Incoming work was preserved. A raw-source download attempt failed DNS; no full checkout, scripts/gate.py, Lean build, local-shell git push or independent reviewer invocation is claimed.
