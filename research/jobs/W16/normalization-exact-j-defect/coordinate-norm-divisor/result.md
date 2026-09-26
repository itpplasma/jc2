# Norm divisor of the common source coordinate

Author calculation for `coordinate-norm-divisor`; independent review pending.
It computes a componentwise signed divisor on the actual finite normalization.
It does not exclude a Keller source.

## Carrier and notation

Fix one hypothetical source with \(R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\)
and \(J(P,Q)=\kappa\in\mathbb C^*\). Put
\(K_0=\operatorname{Frac}(R)\), \(K_s=\operatorname{Frac}(S)\), and let
\(A\) be the integral closure of \(R\) in \(K_s\). Use the reviewed actual
open embedding \(X=\operatorname{Spec}(S)\subset Y=\operatorname{Spec}(A)\)
and its complete nonempty boundary \(Y\setminus X=\bigcup_i M_i\).
The finite target map is \(\pi:Y\to\operatorname{Spec}(R)\).

The common-frame coordinate \(x\in S\) has \(v_{M_i}(x)=-q_i\), \(q_i>0\),
at every actual missing prime. Define
\(\Gamma_i=\pi(M_i)\),
\(e_i=e(M_i/\Gamma_i)\), and
\(f_i=[\mathbb C(M_i):\mathbb C(\Gamma_i)]\). Here \(q_i\) is the pole
order of the source coordinate, \(e_i\) is the ramification index of the
actual finite map, and \(f_i\) is its residue-field degree. They are distinct
invariants; none is the auxiliary Kummer degree or stabilizer degree.

Let \(H\) be the closure in \(Y\) of the retained source line \(x=0\), and
write \(\Gamma_0=\pi(H)\).

The retained zero component has residue degree one. Indeed, \(H\) is an
affine curve and its normalization \(\widetilde H\) is affine. The preimage
of the source line \(H\cap X\simeq\mathbb A^1\) is a dense open
\(U\simeq\mathbb A^1\) in \(\widetilde H\), since \(H\) is smooth along
\(X\). Its function field is \(\mathbb C(y)\), so the smooth projective
completion of \(\widetilde H\) is \(\mathbb P^1\). The open \(U\) is
\(\mathbb P^1\) minus one point. The complement of the affine curve
\(\widetilde H\) in \(\mathbb P^1\) is nonempty and contained in that
one-point complement, so \(\widetilde H=U\). The normalization therefore
adds no points and \(H\simeq\widetilde H\simeq\mathbb A^1\).

The finite map \(H\to\Gamma_0\) lifts to a finite map
\(g:\mathbb A^1\to\widetilde\Gamma_0\), where \(\widetilde\Gamma_0\) is the
normalization of \(\Gamma_0\). Its composite into the target plane is
\(y\mapsto(P(0,y),Q(0,y))\). The tangent vector
\((P_y(0,y),Q_y(0,y))\) never vanishes, since that would force
\(J(P,Q)=0\). Thus \(g\) is unramified everywhere, hence finite étale.
Compactly supported Euler characteristic multiplies in a finite étale
cover of complex curves; \(\chi_c(\mathbb A^1)=1\) therefore forces
\(\deg(g)=1\). In particular
\(f_0=[\mathbb C(H):\mathbb C(\Gamma_0)]=1\).
The generic point of \(H\) lies in \(X\), \(v_H(x)=1\), and \(e_H=1\)
because the Keller map is étale on \(X\). No assumption \(A=S\) is used.

## Full divisor and discriminant

Every retained height-one prime other than \(H\) has \(v(x)=0\), since
\(\operatorname{div}_X(x)\) is exactly the reduced line \(x=0\). The common
frame gives the pole at every missing prime. Thus, as a Weil divisor on the
actual normal surface,

```text
div_Y(x) = [H] - sum_i q_i [M_i].
```

For a finite extension of normal domains, the norm valuation formula is
\(v_\Gamma(N_{K_s/K_0}(x))=\sum_{Z\mid\Gamma} f(Z/\Gamma)v_Z(x)\).
The coefficient is the actual residue degree \(f\), not \(e\). Pushing the
full divisor above therefore gives

```text
div_R Norm_{K_s/K_0}(x)
    = [Gamma_0] - sum_i q_i f_i [Gamma_i].                     (1)
```

All actual missing primes remain in the sum, including unramified ones
\(e_i=1\). If several primes have the same target image, their terms add;
\(\Gamma_0\) may also coincide with one or more \(\Gamma_i\). No distinct
image assumption is made.

Let \(\Delta_\pi\) be the codimension-one discriminant divisor of \(A/R\).
At a height-one target prime, the characteristic-zero residue extensions
are separable and the DVR extensions are tame, so the different exponent is
\(e-1\). The trace-discriminant exponent is its residue-degree-weighted sum.
The map is étale on \(X\), hence every retained prime has \(e=1\); all
divisorial ramification is on the actual missing boundary. Consequently

```text
Delta_pi = sum_i f_i (e_i - 1) [Gamma_i].                     (2)
```

This is the divisorial discriminant; codimension-two structure at quotient
points is not represented by a Weil divisor.

Since \(R\) is factorial, choose a discriminant equation
\(\delta_\pi\in R\) with \(\operatorname{div}_R(\delta_\pi)=\Delta_\pi\),
unique up to a nonzero constant.

Subtracting (1) from (2) gives the requested signed comparison:

```text
div(delta_pi / Norm_{K_s/K_0}(x))
    = sum_i f_i (q_i + e_i - 1) [Gamma_i] - [Gamma_0].        (3)
```

Equivalently, adding (1) and (2) gives retained coefficient \(+1\) and
missing-prime coefficients \(f_i(e_i-1-q_i)\). Formula (3) keeps the
positive missing-prime contribution and the negative retained zero visible.
It is componentwise data, beyond the field-degree sum or a count of
nonproper-value curves.

## Precise limit of this mechanism

Equation (3) is the divisor of a rational target function. Since
\(R=\mathbb C[P,Q]\) is factorial, every finite signed combination of target
curves is principal: if \(h_\Gamma\) defines each curve, the product of
\(h_\Gamma\) to the corresponding integer powers realizes that divisor.
Thus principality, sign, or affine divisor-class arguments alone impose no
restriction on (3). The terms also allow cancellation when \(\Gamma_0\)
meets the image of the missing boundary. The formula does not make
\(\operatorname{Norm}(x)\) a polynomial and does not bound the divisor at
target infinity.

This is a precise no-go for deriving a contradiction from the norm/discriminant
divisor ledger alone. It does not assume that derivations preserve \(A\), does
not discard a missing prime, and does not identify the source field with the
common Kummer cover. The norm is taken in \(K_s/K_0\); the Kummer cover is
used only by the reviewed common-frame input to certify \(q_i>0\) at every
actual \(M_i\).

**First missing implication:** a source-derived constraint on
\(\operatorname{Disc}_\pi/\operatorname{Norm}(x)\) beyond its being a rational
function is needed, such as a proved pole or degree bound at target infinity,
or a same-source restriction tying \(\Gamma_0\) to all \(\Gamma_i\) and their
\((q_i,e_i,f_i)\). The reviewed inputs give no further restriction on this
rational function after (3). No \(A=S\), derivative stability, source
finiteness, or W16 exclusion follows.

## Frozen inputs and nearest controls

- `W16_ALL_CHARTS_NORMALIZATION_IDENTITY`: the actual finite normalizer is
  \(A\subsetneq S\), with the complete actual boundary and \(X\subset Y\).
  Used from `research/jobs/W16/inverse-consumer/multichart-gluing-20260925/result.md`
  and `research/jobs/W16/inverse-consumer/multichart-gluing-20260925/review-independent-luna-low/review.md`.
- `W16_COMMON_SOURCE_FRAME_KUMMER_NORMALIZATION`: one common source coordinate
  has a pole at every actual \(M_i\). Used only for \(q_i>0\), from
  `research/jobs/W16/strategy-astra-max-20260925/children/shared-linear-frame/result.md`
  and `research/jobs/W16/strategy-astra-max-20260925/children/shared-linear-frame/review-independent-luna-low/review.md`.
- `derivation-boundary-lattice`: nearest exact-J ramification control. Its
  result and `research/jobs/W16/normalization-exact-j-defect/derivation-boundary-lattice/review-independent-luna-low/review.md`
  verify \(v_{M_i}(\det d\pi)=e_i-1\), without inferring derivation stability on \(A\).
- `W16_RETAINED_POLE_DERIVATION_MODULE_NOGO`: nearest pole control. Its
  `research/jobs/W16/strategy-astra-max-20260925/children/derivation-finiteness/result.md`
  and `research/jobs/W16/strategy-astra-max-20260925/children/derivation-finiteness/review-independent-luna-low/review.md`
  rule out the finite stable module containing the retained reciprocal; this is not a premise here.
- `source-open-ideal`: nearby exact-J denominator control. Its result at
  `research/jobs/W16/normalization-exact-j-defect/source-open-ideal-20260925/result.md`
  and review at `research/jobs/W16/normalization-exact-j-defect/source-open-ideal-review-20260925/review.md`
  give a common denominator identity for derivatives of boundary generators,
  but no preservation of \(A\); this calculation uses no derivative stability.

The calculation uses the actual extension \(K_s/K_0\). The common Kummer
field only certifies the all-prime pole coordinate; no Kummer norm, Kummer
residue degree, or chart degree enters (1)--(3).

## Reproduction and frozen scope

`reproduce_divisor.py` aggregates each named boundary prime by its actual
target image and prints the norm, discriminant, and both signed combinations.
Its numeric ledger is an arithmetic sanity example only; it is not asserted
to arise from a Keller source. `freeze.json` records base
`a49fa8585de6c2513b23cbd4e6d954533e34fe73`, input hashes, and the candidate
patch digest. Only this task capsule is a candidate change.
