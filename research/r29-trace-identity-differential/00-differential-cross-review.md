# R29 note 00 — differential cross-review of the R27 trace identity

18 September 2026. **EXACT-COMPUTATION-SCOPED.** JC2 remains OPEN. No status
is promoted. Companion code: `differential.py`, `run_cases.py`,
`systematic.py`.

## 1. Why this target

PLAN.md item R27-A carries

    Tr(f)(c,d) = - sum_gamma Res_gamma( f dQ/(Q-d) )

as AUTHOR-PROOF from two independent derivations
(`../r27-trace-residue/00-identity-and-crux.md`, master, Groebner reference
checker; `../r27-trace-residue/01-trace-residue-bridge.md`, lane B), and says
of them: "Both AUTHOR-PROOF; cross-review later."

A search cannot prove the identity. It can refute it with one object, and
that is the shape of every load-bearing negative result this project already
owns. So the loop is pointed at falsifying a standing claim, not at
optimizing a score.

`check_trace_identity_controls.py` implements both sides independently --
`trace_oracle` from a lex shape basis, using no parametrization, and
`residue_side` from residues along a supplied parametrization -- but
exercises them on four hand-picked controls with four functions.

## 2. Method

Both implementations are run against each other on new inputs. Every input is
mechanically validated first: the proposed parametrization must satisfy
`P(x(t),y(t)) = c` identically, so a bad parametrization is rejected rather
than counted as a disagreement.

Anchor: all 16 banked control/function pairs reproduce through this driver.

Inputs came from two sources. `systematic.py` builds cases
parametrization-first (`P = x + x^k y` with `param = (t, (c-t)/t^k)`), so
validity holds by construction and the escape order `k` can be pushed past
the banked maximum of 2. A Claude Sonnet run proposed 24 further cases aimed
at the hypotheses.

## 3. Result: no disagreement

292 valid cases agree exactly. Zero disagreements.

- systematic sweep: 395 cases, 275 agree, 120 not evaluable
- proposed cases: 24 cases, 17 agree, 7 not evaluable

This is evidence toward the cross-review PLAN.md asks for. It is not a proof
and does not promote the node.

## 4. Result: an undocumented scope hole in the Groebner side

The cases that are not evaluable are the informative ones. They split in two.

**(a) Functionally dependent pairs.** 13 distinct `(P,Q)` with
`J(P,Q) = 0`. The lex basis of `(P-c, Q-d)` over `Q(c,d)` collapses to `[1]`:
the fibre is empty for generic `(c,d)` and `Tr(f)(c,d)` is not defined.
The oracle asserts instead of returning a value, which is correct behaviour.

**(b) Non-degenerate pairs the Groebner side cannot reach.** 5 distinct
`(P,Q)` with `J(P,Q) != 0` fail on `assert lin.degree() == 1, "not in shape
position"`:

    P = x + y^2, Q = x        P = x + y^2, Q = y^2
    P = x + y^3, Q = x        P = x + y^4, Q = x
    P = x + y^4, Q = y^2

These are ordinary pairs with rational fibres. For `P = x + y^2, Q = x` the
fibre `y^2 = c - x` meets `Q = d` in the two points `x = d`,
`y = ±sqrt(c-d)`, so directly

    Tr(y) = 0,  Tr(x) = 2d,  Tr(y^2) = 2(c-d),  Tr(xy) = 0,

and `residue_side` returns exactly these. The identity is fine here. What
fails is `trace_oracle`, which requires the fibre ideal to be in shape
position, i.e. `y` a rational function of `x` on the fibre.

So note 00's reference checker carries an unstated hypothesis: it verifies
the identity only where the fibre ideal is in shape position. Every banked
control satisfies that, so the restriction was invisible. The regime where
`y` has degree >= 2 over `C(x)` on the fibre is exactly where the two
derivations are *not* being cross-checked against each other, and is
therefore where an error in either would survive undetected.

## 5. What this does and does not establish

Does: 292 exact agreements across escape orders 1-5, several puncture
configurations, `f` up to degree 3, and reducible fibres; plus a precise,
reproducible statement of where the reference checker stops applying.

Does not: prove the identity; refute it; promote any node; or show that the
shape-position regime is the only untested one.

## 6. Next step

Extend `trace_oracle`, or add a second reference implementation, to compute
`Tr(f)` without shape position -- the symmetric-function route through the
resultant `Res_y(P-c, Q-d)` is the obvious candidate -- and rerun this
differential over the five pairs above and their neighbourhood. Until then
the cross-review of the two derivations is incomplete in a named way.

## Open Questions

- needs review: whether `trace_oracle`'s shape-position requirement is a
  limitation of the implementation only, or is also assumed anywhere in the
  proof of `../r27-trace-residue/00-identity-and-crux.md`.
- needs review: the 13 functionally dependent pairs are excluded here as
  having empty generic fibres; confirm that the identity's intended scope
  states this explicitly.
