# Boundary component of the common-root obstruction

**Scoped control only; no W16 profile verdict.** This tests the nonreduced
principal-part class from the capsule with one global first correction and a
nonzero boundary component. The exact control is in `verify.py`.

Take `d=3`, `(h,k)=(2,3)`, `r=s^6`, and in the unchanged source frame set

```text
H=s^6*t^3+t^2,
E=s^2*t*(s^3*t+s)^3,
P=H^2+E,
Q=H^3+(3/2)H*E.
```

These formulas specify the complete finite arrays, not a prefix. Both
polynomials are in the literal intersection `I=C[t,st,s^2*t,c]`,
`c=s^3*t+s`: `H=(s^2*t)^3+t^2` and
`E=(s^2*t)c^3`. Their full `t`-degrees are 6 and 9, with leading
coefficients `s^12=r^2` and `s^18=r^3`. The finite leading divisor has a
root `s=0` of multiplicity 6; since `3d=9`, the boundary root has
multiplicity `m_inf=3`.

The first-face locus is imposed by the same polynomial `U=1` for the pair:
`A1=2s^6=2rU` and `B1=3s^12=3r^2U`. In the other chart its transformed
coefficient is the single polynomial
`U_inf=u^6-3u^2`, so the face is also compatible with the boundary chart.
There is no independent choice of constants at the roots.

The complete P-array gives `A2=1+s^11`, hence the common second-root
coefficient is

```text
V=(A2-U^2)/(2r)=s^5/2,
V_inf=u^(3d-6)*V(1/u)=1/(2u^2).
```

There is no finite principal part at `s=0`, while the boundary component is
the nonzero pole of order 2 at `u=0`, exactly the allowed bound
`m_inf-1=2`. The ambient principal-part space for this divisor has dimension
`(6-1)+(3-1)=7`. Thus the boundary summand cannot be dropped when testing the
class, even in this small example. This is an explicit class computation
from the shared common-root lift, not a rootwise jet assignment.

The complete pair is only a discriminator control and fails the full source
system in three visible places. Its full power residual has degree 14,
whereas the required defect degree is
`w=3*(2*3-2-3)+2=5`: the leading shifted rows `R0` through `R3` vanish,
but the actual missing row `R4` has coefficient
`[t^14](Q^2-P^3)=-3s^34/4`. The exact Jacobian is nonzero but
nonconstant; `verify.py` expands and checks every term. The literal low-endpoint
determinant `a0'*b1-a1*b0'` is zero rather than a nonzero constant. These
failures prevent this control from being called a Keller source or a
full-array survivor.

The result narrows the obstruction test: any proof that the full same-pair
system forces the class to vanish must control its boundary principal part,
as well as finite-root residues. This calculation does not show whether an
actual Keller pair can realize a nonzero class, and does not show that the
full system forces vanishing. It establishes no polynomial termination,
source admission, or literal-ring integrality. No primes beyond the actual
`R4` failure have been inferred.

Reproduction: `python3 verify.py` prints `PASS`. It checks the full chart
polynomials, full `t`-degrees, exact first-face coefficients, both divisor
components, the full residual and missing `R4`, exact nonzero Jacobian, and
the failed endpoint. This is symbolic bookkeeping for the stated control,
not a test of the general theorem.
