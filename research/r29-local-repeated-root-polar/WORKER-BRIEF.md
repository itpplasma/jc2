# Worker brief: local repeated-root polar theorem at arbitrary alpha

Not instructions for this repository's gates. A task packet for a delegated
model run. Outer/controller model reads this; worker model gets the numbered
task only.

## Setup

    cd <jc2 checkout>; git pull
    python3 research/r29-local-repeated-root-polar/check_translation_scope.py

Read, in this order and nothing else first:
  PLAN.md, item R27-A only
  research/r24-common-prefix/13-q3-smallest-source-polar-budget.md
  research/r29-local-repeated-root-polar/00-local-polar-setup.md
Then, only as needed:
  research/r24-common-prefix/14-q3-sixfold-opposite-face-exclusion.md
  research/r24-common-prefix/15-q3-fivefold-plus-simple-opposite-face-exclusion.md
and their checkers.

## Hard scope rule

Do NOT translate a repeated root of `A0` to zero and keep the packet-13
coefficient relations. `check_translation_scope.py` gives the exact
obstruction: `2*alpha` in the `v^4` coefficient of `C0` and
`2*alpha*(a5+5*alpha)` in `v^3`. Notes 14-15 are `alpha = 0` statements.

You MAY use the local variable `v = u - alpha` inside the completed local
ring. All Taylor coefficients must come from the ORIGINAL packet-13 family.
`local_polar.py` already enforces this; use it rather than rebuilding Psi.

## The oracle

    import local_polar as L
    L.I_alpha(A0_expr, root_expr)                  # generic on that stratum
    L.I_alpha(A0_expr, root_expr, subs={L.c1: 0})  # on a jet stratum

Returns `dim_C C[[s,v]]/(F,G)` at `(s,u)=(0,root)`, by Singular local ordering
over a rational function field in the free parameters. Keep `lambda = b1 + d0`
nonzero: never substitute `b1 = -d0`.

## Known

Generic `I_alpha = m - 1` for `m = 2..6` (note 00, section 3). Generic totals
are therefore at most 5, far under the required 24. `I_alpha` is upper
semicontinuous, so special strata can only raise it; how far is the question.

## Task

Either

**(A)** derive a bound `I_alpha <= f(m)` or `f(m, ord_alpha B0, ord_alpha C0,
ord_alpha D0)`, uniform in `alpha` and in all packet-13 coefficients, with
equality conditions, strong enough that for every degree-six multiplicity
partition `sum I_alpha < 24`; or enough to eliminate whole multiplicity
classes;

or

**(B)** exhibit exact packet-13 coefficients with `lambda != 0` whose repeated
roots give `sum I_alpha >= 24`.

Either outcome is valuable. (B) goes straight to the R28 time-form filter.

## Method

1. Work the Newton polygon of `(F, G)` at `(0, alpha)` before any large
   elimination. The generic `m - 1` should fall out of it; get that first.
2. Classify by the first nonvanishing jets of `B0, C0, D0` at `alpha`.
3. Identify which jet conditions are needed to push `I_alpha` above `m - 1`,
   and how many coefficients each costs.
4. Only on the surviving exceptional strata, use Groebner/resultant work.
5. Every conjectured formula is tested by calling `I_alpha` on the stratum
   where it is tightest, BEFORE it is written down as a claim.
6. Actively try to break each bound you propose. Report the witness when a
   bound falls; that is a result, not a failure.
7. Never promote an `alpha = 0` computation to general `alpha`.

## Deliverables

- one note in `research/r29-local-repeated-root-polar/`, stating scope and
  what is NOT established;
- one exact checker that a reader can run, with an independent anchor;
- the exact witness refuting every intermediate conjecture that fell.

Status discipline: EXACT-COMPUTATION-SCOPED or AUTHOR-PROOF at most. Do not
edit PLAN.md, the proof graph, or any other lane's files.
