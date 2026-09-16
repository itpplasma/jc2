# R9-09 alpha=1 provenance freeze

Base `main`: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker: `worker/r9-09-alpha1-20260915`.

This file freezes source status before new mathematics. It does not promote any unregistered research note.

## Registered / current-main facts that may be consumed

From `AGENTS.md`, `PLAN.md`, `docs/target.md`, and the packet preamble on the base SHA:

1. The unrestricted JC2 target remains OPEN. Slice results count only with a proved/registered reduction and explicit polynomial descent.
2. The reviewed all-depth alpha=1 `r`-collapse is recorded on main as PROVED HERE: for every chart depth `b>=2` and positive admissible labels, `r=-a/(a+e)`, with nonzero denominator on the positive-label locus.
3. The reviewed alpha=1 leading-order label arithmetic/classification is recorded on main for every depth. The label family is affine in a free integer `Q`; there are finitely many label types only after fixing the depth `b`, with `p+q=bQ+2` in the recorded parameterization.
4. The reviewed all-depth alpha=1 endgame reduction identifies the remaining branch question with residual polynomial completion after the `r`-collapse. In the dashboard this is the system labelled (8.1)--(8.2). Emptiness/completion for all labels and shifts is still OPEN.
5. Fixed degree/depth/label computations are finite evidence only. Fraction-field finiteness, Laurent polynomiality, integrality, or a formal completion do not by themselves imply polynomial descent.

Exact proof/review files for items 2--4 are being read next and will be cited by path in the reconstruction packet before any theorem here uses their formulas.

## Unregistered alpha=1 leads: calibration only until reconstructed

`docs/registration-queue-20260915.md` explicitly leaves the R8 alpha=1 research notes unregistered. In particular the following mission-named notes are leads, not automatically PROVED HERE:

- `r8-alpha1-label-repair-20260914.md` and review;
- `r8-alpha1-complete-kernel-20260914.md`;
- `r8-alpha1-centralizer-rank-20260914.md`;
- `r8-alpha1-gauge-slice-20260914.md`;
- `r8-alpha1-nonlinear-contraction-20260914.md`;
- `r8-alpha1-quadratic-module-20260914.md`;
- `r8-alpha1-sourced-lifting-b8-q1-20260914.md`;
- `r8-alpha1-b8-zero-shift-20260914.md`;
- `r8-alpha1-long-prefix-control-20260914.md`;
- the associated source/residence/descent notes and checkers.

The registration queue reports a negative long-prefix lead in the `b=4, a=e=1` family: a bounded `Q`-independent source/check-row prefix is not a universal all-`Q` certificate because the first uncontrolled source migrates with `Q`. I record this only as an UNREGISTERED LEAD pending independent replay; it is not used as a theorem yet.

## Quantifier consequence already forced by registered facts

Because the admissible labels retain a free `Q` and the depth is also unbounded, a proof consisting only of a finite table at one fixed depth, or a separate finite table for each fixed depth with no uniform termination theorem, cannot discharge the mission's universal quantifiers. Likewise either `b=8` calibration alone cannot do so.

## Evidence policy for this worker

Every R8 formula used downstream will be placed in one of three classes:

- independently rederived from the registered normalized Jacobian/source equations;
- independently exact-checked in its stated finite/calibration regime, with no universal promotion; or
- retained as an explicit assumption/lead and not used to claim closure.

No source multiplier will be treated as a unit without its complete admissible zero locus being checked. No translation parameter `tau` or kernel parameter will be erased without a marked-pair-preserving argument.
