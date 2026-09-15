# R9-07 sparse one-active-drop gcd-two results

Status: EXACT finite controls plus AUTHOR interpretation. These computations do not prove the all-degree statement.

Checker: `check_r9_07_gcd2_one_drop_sparse.py`.

## Method

For each sampled odd degree

    d in {5,7,9,11,13},

work exactly in

    K_d = Q[theta]/(theta^2-d/3)

and on the one-active-drop family, after the allowed nonzero-drop scaling,

    q=y^d+y^(d-2)+m.                                      (1)

The checker uses sparse `y`-polynomials and reduces every coefficient to `a+b*theta`. It replays the registered descending high-row construction directly from the corrected square, with no explicit radicals, factorization campaign, resultant, or Groebner basis.

At `m=1` it extracts

    B_d=b,
    C_d=eta=[y^2]A.

Weighted homogeneity on this one-drop family gives for general nonzero drop `u`

    b=B_d*m*u^((d-1)/2),
    eta=C_d*u^(d-1).                                      (2)

Every sampled `B_d,C_d` is nonzero in `K_d`.

The actual source fixes

    m/u^((d-1)/2) = -C_d/(3B_d).                          (3)

The checker sets `u=1`, substitutes exactly the value (3), reruns the complete high reconstruction at that `m`, verifies `eta+3b=0` exactly, and evaluates the true top residual

    S_(2d)=[y^(2d)]E.                                     (4)

## Exact finite outcome

For EVERY sampled degree `d=5,7,9,11,13`, the field element (4) is nonzero. Since the output is an element `a+b*theta` of the quadratic root algebra, this single exact computation covers both conjugate leading branches when the quadratic is nonsplit over Q; no floating-point sign test is used.

The checker prints the complete exact rational pair for each top residual. The pairs grow rapidly with `d`; no compact closed-form factor was inferred merely from those integers.

## Prediction audit

Prediction 1 — PASS: the reconstructed jets have the monomial forms (2).

Prediction 2 — PASS on the sampled degrees: `B_d` and `C_d` are nonzero.

Prediction 3 — PASS: the source equation fixes exactly (3), and a full rerun satisfies `eta+3b=0` identically.

Prediction 4 — PASS on every sampled degree: `S_(2d)` is nonzero after the actual-source substitution.

Prediction 5 — FAIL in its optimistic form: the raw exact outputs do not expose a small obvious factor in `theta`. A naive radical/factor representation had already timed out and was discarded; the sparse field representation proves the finite facts efficiently but does not itself reveal the uniform numerator.

Prediction 6 — not triggered: no sampled top residual vanished.

## Mathematical consequence and strict boundary

This gives an exact characteristic-zero exclusion of the ACTUAL source point on the one-drop family for the five listed degrees only. It is strong evidence that the top residual may uniformly exclude the one-active-drop gcd-two boundary, but finite samples cannot establish that theorem.

The appropriate all-degree target is now sharply scalar:

> derive `B_d(theta)`, `C_d(theta)`, and the coefficient of `m^2` / pure-drop term in `S_(2d)` on `q=y^d+u y^(d-2)+m`, then prove the scalar obtained after `m/u^n=-C_d/(3B_d)` is nonzero for every odd `d=2n+1>=5` and both roots.

No other residual row is needed if this scalar theorem succeeds.

## PERSISTENCE DECISION

FOLLOW THROUGH, but change from integer-pattern guessing to symbolic recurrence. Reason: the top row is a successful finite falsifier on every tested source point, while the exact coefficients have too much expression swell for interpolation from raw radicals. Next executable step: derive the one-mode high-row recursion in the scale-free variable `t=u/y^2`; obtain only the three scalar functionals `B_d,C_d,S_(2d)` instead of all coefficients, and look for a first-order recurrence in `n`/`theta`. If that recurrence does not close, retain this finite exclusion and return to the general fixed-source relation module.
