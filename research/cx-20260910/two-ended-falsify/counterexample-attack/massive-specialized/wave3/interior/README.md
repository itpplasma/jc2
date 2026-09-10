# One interior coefficient and a fixed tail minor

This bounded experiment restores `xi*x^i*y^j` to an exact saved polynomial pencil. It preserves the strict original P rectangle, polynomial descent, and necessary signed-strip inequality; it does **not** solve the deformed preliminary equations, full Magnus equations, or polynomial descent for Q. The saved parameter and sy relation specify only its undeformed base algebra.

Run from the repository root:

```sh
research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave3/interior/deform.py research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/proof-miner/compact/line-axis5.json --factor 0 --x-power 1 --y-power 2 --seconds 1800 --output /tmp/interior.json
```

Requires python-flint and the existing relative `exceptional-locus/full_tail_locus.py`. No network or cluster operations. Each command is bounded by an alarm; timeout or nonunit pivots give UNRESOLVED. Input must be a completed saved linear sy locus. Raw inputs may have a different factor index; use a nonzero completed linear factor, not a highzero component.

The centered chart here has kappa=0. At z=1, x=1 and t=y, so the perturbation adds xi to coefficient index `n-j`. Different legal x exponents with identical j give the same experiment at this slice. No independent coverage is obtained by counting those copies. The CLI checks strict interior, excludes the depressed next-to-leading coefficient, and checks `j-i <= 6(beta-alpha)`. It allows modifying an already occupied interior coefficient; the pilot xy² is a new support point in the root/pencil family.

All 13 columns are retained: h=1,2,4,5,6,7,8,10,11,12,13,14,0. The fixed rows are 1,...,7,beta,beta+2,2beta,3beta,4beta,5beta. This is a test of this previously mined minor, not optimization for a replacement minor.

For row l and column h, the power-series coefficient index is K=beta(9-h)+l. Each xi insertion costs J=n-j, so that entry has xi degree at most floor(K/J), with negative indices zero. Every nonzero determinant product has the same sum of K. Consequently

`deg_xi Delta <= floor((24 beta + sum(rows))/(n-j))`.

This gives degree bound 7 in the pilot. We interpolate from D+1 distinct good-prime values, replay two further values, and independently recompute an entire 13-by-13 determinant using the division-free Leibniz subset recurrence. Gaussian pivot signs are retained. A corrupted constant coefficient is rejected by off-grid replay. The implementation skips samples whose Gaussian pivots cannot be inverted; it never infers a zero determinant from those failures.

All rational input denominators, leading parameter degree, linear sy denominator invertibility, primality, and recurrence denominator invertibility are checked. The reduced parameter polynomial must be squarefree. This supplies a finite free algebra over the p-integral rationals containing the determinant coefficients. A nonzero positive coefficient modulo p is then nonnilpotent. If its characteristic-zero lift were nilpotent, torsion freeness would force the same nilpotency modulo p. Therefore the polynomial determinant is not a unit over the characteristic-zero parameter algebra. When its constant coefficient is a unit, some complex parameter component has a determinant root at nonzero xi. This argument does not assert that any particular modular root lifts.

The pilot finds nonzero determinant coefficients in degrees 0 through 4, with unit constant coefficient. More importantly, the preliminary 8-column minor on rows 1 through 8 is zero at xi=0 and **nonzero** at xi=1. Thus the old algebraic sy relation cannot be carried along as though it solves the deformed preliminary system. We record this necessary residual explicitly; we do not solve all preliminary equations in the new variable.

The result refutes unrestricted persistence of this particular unit minor under restored interior coefficients. It does not refute full-tail exclusion on the newly solved locus, prove existence of a Keller candidate, or prevent another minor from being a unit. Under the full Magnus equations every such augmented minor must vanish; a unit there would establish emptiness. That stronger calculation remains open.
