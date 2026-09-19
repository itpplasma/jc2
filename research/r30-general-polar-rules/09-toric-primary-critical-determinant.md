# R30 note 09 — sparse toric primary formula and critical determinant

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The
degree-uniform R30 programme and JC2 remain **OPEN**. Companion checker:
`check_toric_primary_critical_determinant.py`.

This note proves two exact statements for the positive-integer sparse seed in
R30 note 00, and separates them from the still-open source-to-normal-form
bridge. It does not assert the candidate formula for arbitrary native
coefficient spaces.

## Frontier packet

**FULL-SCOPE GOAL:** prove unrestricted two-dimensional complex JC or produce
a genuine characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED INPUT:** for positive integers `a,b,k` and `r>=2`, put

```text
H=y^k*(x^a*y^b-1),
P_*=H^r+lambda*x,
M=a*r,  N=(k+b)*r,  D=M+N=r*(a+k+b),  lambda!=0.
```

R30 note 00 uses the normalized primary chart

```text
Phi(X,s)=(X^a-s^(a+b))^r+X*s^(D-1),
F=Phi_X,
G=D*Phi-s*Phi_s-X*Phi_X.
```

**FIRST GAP:** proving that every intended original sparse/native
selected-infinity branch is represented by this normalized chart, with no
omitted toric or coefficient-zero strata. The theorem below is exact once
the displayed chart is the object being measured.

**FAILURE CRITERION:** an extra source term changing the Newton polygon, a
missing branch at `X=infinity`, or a zero residual scalar changes the
valuation calculation. Such a case is outside the theorem, not silently
absorbed into it.

## 1. Exact primary resultant formula on the normalized chart

Write `L=a+b` and `U=X^a-s^L`. Direct differentiation gives

```text
F = a*r*X^(a-1)*U^(r-1) + s^(D-1),
G = r*U^(r-1)*((k+b)*X^a-k*s^L).                  (1)
```

Equivalently, the second factor of `G` is
`N*X^a-r*k*s^L`. Since `F` has degree `M-1` in `X` and leading coefficient
`M`, there is no `X=infinity` branch in this affine resultant chart.

The factor `U` is monic of degree `a`; reducing `F` modulo `U` gives
`s^(D-1)`. Therefore

```text
ord_s Res_X(F,U) = a*(D-1).                         (2)
```

Put `J=(k+b)*X^a-k*s^L`. At every Puiseux root of `J`,

```text
X^a = k/(k+b)*s^L,
U = -b/(k+b)*s^L.
```

The two summands of `F` there have orders

```text
L*(r-1)+L*(a-1)/a  and  D-1,                       (3)
```

whose difference is `r*k+b/a>0`. Hence no cancellation occurs, and the
product over the `a` roots of `J` gives

```text
ord_s Res_X(F,J) = L*(a*r-1) = (a+b)*(M-1).         (4)
```

Using multiplicativity of the resultant in (1),

```text
ord_s Res_X(F,G)
 = a*(r-1)*(D-1)+(a+b)*(M-1)
 = M*(D-k-1)-b.                                     (5)
```

Thus the candidate

```text
I_primary = M*(D-k-1)-b
```

is **PROVED HERE for this normalized sparse chart**. The proof includes all
`M-1` roots of `F` in the chart and divides by no parameter or residual
coefficient; positivity of `a,b,k` and `r>=2` supplies the strict valuation
gap in (3).

## 2. Exact affine critical count as a lattice determinant

For the original sparse seed, direct differentiation gives

```text
P_x = lambda + M*x^(a-1)*y^(k+b)*H^(r-1),
P_y = r*y^(k-1)*H^(r-1)*((k+b)*x^a*y^b-k).          (6)
```

There is no affine critical point on a coordinate axis: at `y=0`, `P_x` is
`lambda`; at `x=0,y!=0`, the second expression in (6) is nonzero; and at
`(0,0)`, `P_x=lambda`. Also `H=0` cannot occur at a critical point because
then `P_x=lambda`. Every critical point is therefore in the torus and obeys

```text
(k+b)*x^a*y^b = k,
x^(a-1)*y^(k*r+b)
  = -lambda/(M*(-b/(k+b))^(r-1)).                   (7)
```

The exponent matrix of these two binomials is

```text
E = [[a, b], [a-1, k*r+b]],
det(E) = a*(k*r+b)-b*(a-1) = a*k*r+b.                (8)
```

On the first binomial locus, the second equation can equivalently be
divided by the first monomial (a torus operation, not an affine division),
giving `y^(k*r)/x=constant`. The row-equivalent lattice matrix is therefore
`[[a,b],[-1,k*r]]`, with the same determinant `a*k*r+b`.

The torus homomorphism with exponent matrix `E` has degree `|det(E)|`.
Equivalently, the two Newton polytopes are lattice segments and their
normalized Bernstein mixed volume is `|det(E)|`. Since the constants in (7)
are nonzero and `det(E)!=0`, all these torus solutions are simple. Therefore

```text
N_crit(P_*) = a*k*r+b.                                (9)
```

This is an exact Bernstein/lattice-determinant statement, not a generic
dimension count. In particular the sparse seed has affine critical points;
it is not a Keller source.

## 3. Conditional polar-budget conservation identity

The same opposite chart used in R30 note 00 is

```text
Psi(s,y)=y^(k*r)*(y^b-s^a)^r+s^(M-1).
```

With `Q=y^b-s^a`, direct differentiation gives

```text
Psi_y = r*y^(k*r-1)*Q^(r-1)*((k+b)*y^b-k*s^a),
M*Psi-s*Psi_s = M*y^(k*r+b)*Q^(r-1)+s^(M-1).       (10)
```

For the resultant valuation, the first factor of `Psi_y` has a root at
`y=0` of multiplicity `k*r-1`, the `Q` factor supplies `b*(r-1)` roots,
and `W=(k+b)*y^b-k*s^a` supplies `b` roots. At the first two root sets the
first term of the second expression in (10) vanishes, so its order is
`M-1`. At a `W` root its first term has order `a*N/b`, strictly larger than
`M-1`, so the same order remains. Hence

```text
ord_s Res_y(Psi_y,M*Psi-s*Psi_s)
 = (k*r-1+b*(r-1)+b)*(M-1)
 = (M-1)*(N-1).                                      (11)
```

For the normalized projective bookkeeping in note 00, the remaining
coordinate-boundary term is `N*(N-1)`. Combining (5), (9), and (11) gives the
exact arithmetic identity

```text
(D-1)^2
 - I_primary
 - N*(N-1)
 - (M-1)*(N-1)
 = a*k*r+b = N_crit.                                 (12)
```

For `(a,b,k,r)=(2,1,2,2)`, this reads
`81-27-30-15=9`. It explains the observed affine critical residual as a
lattice-determinant conservation term after the displayed boundary terms.
The geometric assertion that these are all boundary contributions for an
arbitrary native deformation is a separate chart-completeness obligation;
(12) alone is not a global polar theorem.

## Scope, controls, and nonclaims

The exact theorem covers the displayed sparse seed and normalized primary /
opposite charts for positive `a,b,k`, `r>=2`, `lambda!=0`. It covers no
general lower-coefficient deformation, no arbitrary Newton polygon, and no
unrestricted coefficient stratum. The q=3 genus/delta closure in R29 notes
36--37 is a fixed packet-13 argument conditional on its reviewed 24-unit
budget; it is a control, not a source-to-chart bridge for (5).

No finite-field inference, generic-dimension argument, Keller conclusion,
JC2 conclusion, or historical-novelty claim is made. Reopening the broader
formula requires a literal native reconstruction proving the displayed
`Phi` chart and all companion charts, including zero residual and branch-at-
infinity strata.

## Verification

```text
python3 research/r30-general-polar-rules/check_toric_primary_critical_determinant.py
```

The checker verifies the factorizations, exact resultant valuations on a
bounded set of positive integer parameters, the binomial determinant, direct
small resultant counts, and the conservation identity.
