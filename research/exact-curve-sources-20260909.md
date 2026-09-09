# Exact plane curves with constant units: bounded primary-source search

**Status: no primary theorem or counterexample found matching all hypotheses.**

The target is the implication

\[
 C\subset \mathbb A^2_k\text{ smooth and closed},\qquad
 \mathcal O(C)^*=k^*,\qquad y\,dx=dB\text{ for some }B\in\mathcal O(C)
 \quad\Longrightarrow\quad g(\overline C)=0,
\]

with the intended generic field `k = C(P)`.  The search was restricted to
primary work on exact algebraic Lagrangians, one-place affine curves, and the
one-dimensional algebraic-Lagrangian case.  No source located proves this
implication or gives a checked positive-genus *smooth plane embedding* with the
constant-unit condition over `k = C(P)`.

## Closest positive result, but with a missing hypothesis

Christopher Dodd, *The p-cycle of Holonomic D-modules and Quantization of
Exact Algebraic Lagrangians*, arXiv:1510.05734v4 (2024),
[Theorem 1.7 and the one-dimensional discussion](https://arxiv.org/abs/1510.05734),
works with smooth exact algebraic Lagrangians `L \subset T^*X`.  Its main
one-dimensional conclusion assumes `H^1_dR(L) = 0`, together with a
finite-monodromy condition.  The paper explicitly notes that, for a smooth
affine curve, the relevant vanishing forces the curve to be \(\mathbb A^1\).
This is a nearby genus-zero statement, but it cannot be applied here: exactness
of `y dx` does not imply `H^1_dR(C) = 0`, and
`O(C)^* = k^*` does not imply it either.

For a concrete unit check, over an algebraically closed characteristic-zero
field take
\[
 C=\{v^2=u^3-u\}\subset\mathbb A^2.
\]
Its smooth projective completion is an elliptic curve with one point at
infinity.  A unit has divisor supported at that single point and degree zero,
so it is constant; nevertheless `H^1_dR(C)` is nonzero.  This
illustrates why Dodd's vanishing hypothesis cannot be silently replaced by the
unit hypothesis.  It is not an exactness counterexample and is not being used as
one.

## Nearby construction that does not meet the target

Sung Ho Wang, *Willmore Legendrian surfaces in pseudoconformal 5-sphere*,
arXiv:0707.0366 (2007), [Theorem 4.2 and Corollary 4.3](https://arxiv.org/abs/0707.0366),
constructs exact algebraic Lagrangian **immersions** associated with every
compact Riemann surface.  In the proof, the meromorphic projection to
\(\mathbb C^2\) is only asserted to be “generally one to one”; the resulting
map is an immersion and need not be a closed embedding of the punctured curve
as a smooth affine plane curve.  The source also does not impose
\(\mathcal O(C)^*=k^*\), and its exactness is stated in the (real)
Lagrangian sense.  Therefore it cannot refute the target implication.

Masakazu Suzuki, *Affine plane curves with one place at infinity*, Ann. Inst.
Fourier 49 (1999), 375--404, [definition and Theorems 4--5](https://aif.centre-mersenne.org/articles/10.5802/aif.1678/),
studies the classification and inverse realization problem for affine plane
curves with one place at infinity.  Positive-genus one-place examples already
exist (for instance the elliptic curve displayed above), so “one point at
infinity” alone does not imply genus zero; the paper contains no assertion
that `y dx` is exact.  Moreover the actual JC2 generic-fiber condition is over
`k = C(P)`; replacing it by geometric constant units or by a chosen
one-point compactification would change the problem.

## Consequence for the JC2 proof action

The search supplies no literature step that closes the constant-unit exactness
obstruction.  Dodd identifies a genuinely stronger route—prove de Rham
`H^1`-vanishing (and the associated extension condition)—but the current
generic-fiber assumptions do not provide that vanishing.  Wang and Suzuki give
nearby constructions/classifications with explicit hypothesis gaps, not a
counterexample.  Keep the obstruction open; do not cite any of these papers as
proving genus zero for the `k = C(P)` generic fiber.
