# R29 note 00 — local repeated-root polar setup at arbitrary alpha

18 September 2026. **EXACT-COMPUTATION-SCOPED.** JC2 remains OPEN. No status
is promoted. Code: `local_polar.py`, `check_translation_scope.py`.

This is a working surface for the R27-A repeated-root question, not a result.

## 1. The scope failure of notes 14-15, made exact

`14-q3-sixfold-opposite-face-exclusion.md` computes with `A0 = u^6` and
`15-...` with `A0 = u^5(u-r)`. Both put the repeated root at the origin.
Transporting their conclusions to a root at general `alpha` needs
`u -> v + alpha` to carry a packet-13 family to a packet-13 family.

It does not. `C0` is tied to `A0` by
`C0 = c0 + c1 u + c2 u^2 - 2 a4 u^3 - 2 a5 u^4 - 2 u^5`. After translation the
`a_i` become the coefficients of the translated `A0`, so the packet-13 form in
`v` requires particular `v^4` and `v^3` coefficients. The actual translated
`C0` differs from them by

    v^4:  2*alpha
    v^3:  2*alpha*(a5 + 5*alpha)

`check_translation_scope.py` proves this identically in the free parameters.
The obstruction vanishes exactly at `alpha = 0`. So notes 14-15 are
`alpha = 0` statements, and the general-`alpha` question is open.

## 2. The object

In the GLOBAL packet-13 coordinates,

    Psi(s,u) = A0 + s B0 + s^2 C0 + s^3 D0 + s^4 E0,
    F = dPsi/du,   G = 4 Psi - s dPsi/ds,   lambda = b1 + d0 != 0.

For a root `alpha` of `A0` of exact multiplicity `m`, with `v = u - alpha`,

    I_alpha = dim_C C[[s,v]] / ( F(s, alpha+v), G(s, alpha+v) ).

A critical-point-free source needs `sum over repeated alpha of I_alpha = 24`.

`local_polar.py` enforces the scope rule by construction: `alpha` stays
symbolic, and the `a_i` are DERIVED from the chosen factored `A0` and
substituted into `C0` and `E0`. There is no translation to the origin.
`I_alpha` is computed by Singular in the local ring (`ds` ordering) over a
rational function field in the free parameters, so the value returned is the
GENERIC one on the stratum the caller defines.

## 3. First measurement: the generic value is m - 1

With `alpha` and all cofactor roots and all of `b, c, d0` kept as
transcendentals:

| `m` | cofactor of `(u-alpha)^m` | generic `I_alpha` |
|---|---|---|
| 6 | 1 | 5 |
| 5 | `(u-r1)` | 4 |
| 4 | `(u-r1)(u-r2)` | 3 |
| 3 | `(u-r1)(u-r2)(u-r3)` | 2 |
| 2 | four simple roots | 1 |

So generically `I_alpha = m - 1`, and the `alpha = 0` specialization of the
`m = 6` row reproduces the same value as the symbolic-`alpha` computation.

## 4. Why this makes the budget look hard, and why that is not yet a theorem

Generic totals are far below 24. A degree-six `A0` satisfies
`sum over repeated alpha of (m_alpha - 1) <= 5`, attained only by a single
sixfold root. Reaching 24 therefore requires leaving the generic stratum
everywhere at once, by forcing jets of `B0`, `C0`, `D0` to vanish at the
repeated roots.

This is an observation about generic values, **not** a bound. `I_alpha` is
upper semicontinuous: it can only jump UP on special strata, and nothing here
limits how far. The whole question is how large `I_alpha` can get before the
required vanishing conditions collide with `lambda = b1 + d0 != 0`.

## 5. Intended use

Propose a bound `I_alpha <= f(m, jets)`, then try to refute it by calling
`I_alpha` on the stratum where it should be tight. A conjecture that survives
its own worst case is worth a proof attempt; one that does not is discarded
with the exact witness. Do not enumerate coefficient tuples blindly, and do
not promote any value computed at `alpha = 0` to general `alpha`.

## Open Questions

- needs review: whether `I_alpha = m - 1` generically admits a clean proof
  from the Newton polygon of `(F, G)` at `(0, alpha)`, which would make the
  table a lemma rather than five computations.
- needs review: the maximum of `sum I_alpha` over all degree-six multiplicity
  partitions and all jet strata compatible with `lambda != 0`; whether it is
  below 24 is exactly the open item of PLAN.md R27-A.
