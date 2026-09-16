# R9-08 repair: retract checkpoint 05's Laguerre Hurwitz falsifier

Status: CORRECTION / RETRACTION OF A FINITE NUMERICAL CLAIM ONLY. No algebraic theorem or repository status changes.

Checkpoint `05-laguerre-hurwitz-falsifier-gpt-5-6-sol-20260915.md` claimed that, under the negative embedding, the polynomial

`B=L_s^(theta-s)`, `s=2k-2`, `theta=-sqrt(k-1/3)`

ceased to be Hurwitz stable at `k=5`. That finite claim is invalid: the numerical probe that produced those values evaluated the wrong Laguerre parameter.

A repaired probe was reconstructed directly from the explicit finite coefficient formula

`L_s^(theta-s)(x)=sum_{j=0}^s (-1)^j binom(theta,s-j) x^j/j!`.      (1)

For the negative embedding, the largest real parts of the computed roots of the CORRECT B are approximately

- `k=2`: `-3.2910`;
- `k=3`: `-4.8381`;
- `k=4`: `-5.9417`;
- `k=5`: `-6.8311`;
- `k=6`: `-7.5896`;
- `k=7`: `-8.2580`;
- `k=8`: `-8.8599`.

For the positive embedding the same repaired probe also gives negative largest real parts in these finite cases. These are FALSIFICATION/heuristic data only and are not promoted to an all-k theorem.

The earlier algebraic observation that, for `theta<0`, every coefficient of B and of `A=L_s^(theta-s-1)` is positive remains correct. What is retracted is ONLY the purported k=5 Hurwitz counterexample and the pivot justified by it.

No later exact identity depends on checkpoint 05: the unified connection, intrinsic pole factorization, and C1-W identification were derived independently from the original full equation.

## New prediction record

Before further computation, the repaired data motivate the following falsifiable conjecture:

> For every integer `k>=2` and either real embedding `theta=±sqrt(k-1/3)`, the v=0 contact polynomial
>
> `C0=[2x(3k-2)+2k-theta]B+2theta A`
>
> is Hurwitz stable; possibly B itself is Hurwitz stable as well.

This conjecture is not yet used as a proof ingredient. The next executable step is to derive an algebraic Hurwitz certificate or find a genuine counterexample using the correct coefficient recurrence. If stability is proved, combine it with the origin equation; if stability alone cannot constrain the origin polynomial, retain it only as a structural lemma and continue to the resultant recurrence.

## Persistence decision

**FOLLOW THROUGH, with repaired evidence.** The previous pivot was caused by a bad finite probe and is withdrawn. Work resumes on the one-contact Laguerre recurrence using exact coefficients and algebraic Hurwitz/Routh identities, not floating-point root plots.
