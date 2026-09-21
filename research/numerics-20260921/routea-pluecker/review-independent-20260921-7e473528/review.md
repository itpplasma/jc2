# Independent Route-A nonlinear collar/Pluecker audit

## Verdict

```text
VERDICT: PASS (at the exact bounded computational scope; no source promotion)
REVIEWED SCOPE: frozen a=m=2 collar, degree bounds 1--4, collar-integral
  kernel, bracket coefficient system, linear wedge image, decomposable fibre,
  degree-four QQ Groebner unit ideal, Sage reconstruction, and mutation
  controls
FIRST BAD BRIDGE: none inside the bounded algebra/computation. The first
  unsupported bridge outside the packet is from this local finite collar
  space to the actual one-prime finite normalizer/global-etale Keller source.
EVIDENCE: independent Fraction/RREF plus direct exponent-pair oracle,
  independent degree-1--4 replay, frozen SymPy and Sage replays, direct
  Pluecker calculation, and mutation checks
REPLACEMENT ARGUMENT: none needed at the reviewed scope
CONDITIONAL SUFFIX THAT SURVIVES: the degree-four collar decomposable fibre is
  empty even though the linear bracket image contains 1; this is a valid
  bounded falsification/discovery control for the linear mechanism and a
  possible starting point for a source-faithful initial-form obstruction.
UNNECESSARY DEPENDENCIES: finite-normalizer, residue-degree passport,
  one-prime completeness, global etaleness, and extension data are not needed
  for the finite QQ calculation and must not be smuggled into its conclusion.
NON-CLAIMS: no all-degree collar theorem, no statement for arbitrary tails,
  no actual finite normalization, no trace regularity, no Keller-source
  exclusion, no inverse identities, and no JC2 result.
REOPENING CONDITION: supply a proved adapter from an actual Keller source and
  its finite normalization to this collar/degree model, or derive a
  source-uniform initial-form/Pluecker obstruction with an unbounded-degree
  coverage argument.
NEXT JUSTIFIED EXPERIMENT: freeze actual one-prime normalizer/collar data and
  test the same decomposable equations in that source-faithful model; do not
  raise the degree cutoff in the present abstract collar first.
```

## Frozen mathematical specification

The model is

```text
x=t^(-1),       y=t^2+t^3 z,       deg_xy(P),deg_xy(Q) <= 4,
V = {f in QQ[x,y] of degree <=4 : all negative t coefficients vanish}.
```

For an ambient monomial (x^i y^j), direct expansion gives

```text
x^i y^j = sum_(q=0)^j binom(j,q) t^(-i+2(j-q)+3q) z^q.
```

The independent Fraction/RREF computation finds the four negative exponent
rows ((-4,0),(-3,0),(-2,0),(-1,0)), rank four, and the 11-dimensional
kernel with basis, up to harmless signs and ordering,

```text
1, y, xy, x^2 y, x^3 y-x, y^2, xy^2, x^2 y^2, y^3, xy^3, y^4.
```

This agrees with the packet and with the Sage oracle's transported basis.  In
particular, the correction (x^3y-x) cancels the sole negative (t^{-1})
term; no finite-normalizer assertion is used in constructing (V).

## Bracket equations and decomposability

For (P,Q\in V), write (P=\sum_i p_i v_i) and
(Q=\sum_i q_i v_i).  The direct coefficient-pair implementation computes

```text
{P,Q} = P_x Q_y-P_y Q_x
       = sum_(i<j) (p_i q_j-p_j q_i) {v_i,v_j}.
```

It then equates every nonzero coefficient of ({P,Q}-1) to zero.  The
degree-four system has 22 variables and 23 exact QQ equations.  Its
Groebner basis is `[1]`, so the decomposable fibre is empty over QQ and hence
over C.  This is exactly the Pluecker test: every decomposable two-vector is
(p\wedge q), and conversely every such pair gives a decomposable vector;
the bracket equation is linear in (p\wedge q).  No projective saturation or
nonzero-wedge assumption is missing, because the target is the nonzero
polynomial 1.

The bounded controls independently reproduce the packet rows:

| degree | dim (V) | bracket rank | augmented rank | full nonlinear ideal |
|---:|---:|---:|---:|---|
| 1 | 2 | 0 | 1 | unit |
| 2 | 4 | 2 | 3 | unit |
| 3 | 7 | 9 | 10 | unit |
| 4 | 11 | 21 | 21 | unit |

The output-term count in the clean-room table is smaller than the packet's
ambient monomial count at degree four because it omits identically zero
bracket coefficients; ranks and equations agree.

## Four-space Pluecker control

In the ordered subspace ((y,H,xy,K)), where (H=x^3y-x) and (K=x^2y),
the six bracket columns are

```text
1-3x^2y,  -y,  -2xy,  -x+2x^3y,  -x^2+x^4y,  -x^2y.
```

Solving the linear target equation gives the unique wedge coordinate vector

```text
(w12,w13,w14,w23,w24,w34)=(1,0,0,0,0,-3).
```

Its Pluecker quadric is

```text
w12*w34-w13*w24+w14*w23 = -3 != 0.
```

Thus the displayed linear witness is genuinely a sum of two brackets, not a
single bracket.  The full 11-dimensional Groebner calculation rules out a
different degree-four decomposable witness.

## Coordinate transport and Sage independence

The Sage oracle uses (t=1/x) and (z=x^3y-x), so

```text
det d(t,z)/d(x,y) = -t^(-1),
{P,Q}_{x,y}=1  <=>  P_t Q_z-P_z Q_t+t=0.
```

It reconstructs the Laurent kernel as a separate dictionary computation,
converts the cancelled expressions into a Laurent/polynomial `(t,z)` ring,
and computes a libSingular Groebner basis over QQ.  It reports 58 transported
coefficient equations because `(t,z)` is a different presentation; it still
gets dimension 11, linear ranks 21/21, all basis elements integral, and unit
ideal.  The author SymPy run and Sage run reproduce the frozen payload hashes.
The source-level paths are independent: neither oracle imports the other or
the author's module.

The Sage file fixes 11 coefficient variables, which is correct for the
invoked degree-four case; it is not a generic all-degree driver.  The
degree-1--3 rows in this review come from the separate clean-room oracle.

The mutation controls cover the relevant specification-to-code failure modes:

* Dropping collar integrality admits the ambient pair `(x,y)` with bracket 1.
* Retaining only the constant bracket coefficient admits `(y,H)`, whose full
  bracket is `1-3*x^2*y`; the complete coefficient system rejects it.
* Treating the linear span as a single bracket is caught by the nonzero
  Pluecker value `-3`.

These controls do not certify arbitrary unseen implementation mutations, but
they independently exercise the Laurent constraints, nonconstant coefficient
coverage, bilinear/decomposable parameterization, and the alternate
coordinate transport that are load-bearing here.

## Source boundary

The exact conclusion is only

> In the pure first-order (a=m=2), degree-at-most-four collar-integral space,
> the linear bracket image contains (1), while the decomposable fibre over
> (1) is empty.

The collar is not shown to be the completed local ring of a finite
normalization arising from a polynomial Keller pair.  The packet does not
specify or prove the actual normalizer, one-prime completeness, residue
passport, global etaleness/no-interior-critical-divisor condition, extension
at other divisors, or a bound reducing arbitrary source polynomials to degree
four.  Therefore this result cannot be consumed as trace regularity, a source
exclusion, or a JC2 proof.  It is correctly labelled
`EXACT-COMPUTATION-SCOPED` and leaves the live
`A_20260921_SINGLE_MISSING_TRACE_REGULARITY` producer open.
