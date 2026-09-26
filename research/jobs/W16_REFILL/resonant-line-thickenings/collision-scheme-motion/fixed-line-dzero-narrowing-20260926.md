# Fixed-line collision scheme has no `D=0` points

**Disposition: exact fixed-section narrowing; the full-array `D=0` elimination remains open.** For the exact line restrictions `p,q` in `collision-full-support-control/result.md`, the full complex off-diagonal collision scheme on the `s=0` section misses `D=0` entirely. This includes every collision point on that fixed line, rather than only the displayed pair `(1,-1)`.

Let `x=t1`, `y=t2` and use

```text
p(t)=t^4+t^3-t+31/64,
q(t)=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16.
```

The diagonal-saturated collision equations on `x-y != 0` are the divided differences

```text
F=(p(x)-p(y))/(x-y),  G=(q(x)-q(y))/(x-y).
```
The motion determinant is `D=-E/(x-y)^2`, where

```text
E=p'(x)q'(y)-q'(x)p'(y).
```
An exact lexicographic Groebner-basis computation over `QQ` gives

```text
Groebner(F,G,E) = [1].
```
Thus no complex affine pair, including no off-diagonal pair, satisfies the two collision equations and `D=0`. In particular, the `D=0` subscheme of the saturated off-diagonal collision scheme is empty for this fixed line pair. The reproducible exact calculation is `verify_fixed_line_dzero.py`.

Every continuation preserving these exact `s=0` line restrictions retains this conclusion on the `s=0` fiber, regardless of its later `R/J/H` and membership rows. This is a fixed-section statement only: the finite prefix in the control is not a full source pair, and for any full continuation the collision scheme at `s != 0` can still meet `D=0`. No bound or elimination for those moving fibers follows from this Groebner basis. It also says nothing about other line restrictions or source-admissible lower jets. Consequently the requested full-array elimination on all saturated `D=0` components, with singular/nonreduced structure retained, remains blocked.

## Reproduction

Run:

```text
uv run --with sympy python research/jobs/W16_REFILL/resonant-line-thickenings/collision-scheme-motion/verify_fixed_line_dzero.py
```

The verifier asserts the unit Groebner basis over exact rational coefficients. The inference from the unit ideal to emptiness over `C` is the weak Nullstellensatz. Localization at `x-y` cannot add points, and on that open set `D=0` is equivalent to `E=0`.

## Scope

This is a line-section narrowing within the selected `q=1`, `d=6`, `h=2`, `k=3` finite control. It retains the unchanged line pair but does not use or imply source/cover transfer, polynomial termination of the transverse arrays, literal target-ring integrality, universal chart admission, or a resonant-branch exclusion.
