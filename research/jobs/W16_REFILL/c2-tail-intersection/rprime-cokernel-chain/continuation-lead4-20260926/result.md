# The row cokernel class cannot carry a nonzero kappa forward

26 September 2026. This continuation isolates a limitation of the proposed
cokernel-propagation mechanism in the selected `[3,1]`, `delta=1`,
`c2!=0`, even-`d>=4` branch. For an actual same-pair array every ordinary
row's solvability class is zero. In the first row, the nonzero scalar `kappa`
does give a nonzero *partial* class when `r'` is nonconstant, but the other
entry cancels it in the full solvability class. Thus this class cannot be
transported as a nonzero multiple of `kappa` by a homomorphism of the row
cokernels. This is a mechanism-specific no-go, not a W16 exclusion.

## Exact scope and row system

Assume one and the same pair in the reviewed `q_chart=1,n=3,beta=s`
carrier, with the inherited exact membership `P,Q in I`,
`J_(s,t)(P,Q)=kappa!=0`, the selected `[3,1]`, `delta=1` coefficient
stratum, even `d>=4`, and `c2!=0`. Use the endpoint notation
`R=C[s]`, `r=b_0^h-a_0^k`, and the inherited `ell_n,j_n,tau_n,R_n`.
The endpoint result supplies `r'!=0`, and the first Jacobian row gives
`gcd(a_0',b_0')=1`.

For every ordinary index `n>=1` the same-array power/Jacobian equations are

```text
M_n (a_n,b_n)^T = (R_n,tau_n)^T,
M_n = [ -k*a_0^(k-1)     h*b_0^(h-1) ]
      [ -n*b_0'           n*a_0'      ],
det(M_n)=n*r'.
```
Over `R`, the row cokernel is `C_n=R/(r')` by the Smith calculation in
the parent capsule. Write `c_n=[(R_n,tau_n)]` for its presentation class.
Polynomial solvability of row `n` is exactly `c_n=0`. In particular, any
actual full pair has

```text
c_n=0 for every n,
```
including every tail row `n>w` and every row with a prescribed zero or top
coefficient. The class is a *vanishing condition*, not a nonzero marked
quantity attached to a compatible row.

## The first row cancels the apparent kappa class

At `n=1`, `(R_1,tau_1)=(g_1,kappa)`. If `r'` is nonconstant, its quotient
module retains every root and multiplicity of `r'`; the class of the scalar
vector `(0,kappa)` is nonzero in `C_1`, since no nonzero constant is divisible
by a nonconstant polynomial. But the full vector is different: an actual
first coefficient pair gives

```text
(g_1,kappa)^T=M_1(a_1,b_1)^T,
```
so `c_1=0`. Equivalently its nonzero `(0,kappa)` component is canceled in the
cokernel by the `g_1` component. If `r'` is constant, `C_1=0` and even this
partial class carries no information. No factor shared by `r` and `r'` can
change either assertion: these are statements in the full quotient `R/(r')`,
with all local factors and multiplicities retained.

For later `n`, `tau_n=-j_n` (except the defined `n=1` term), while `R_n`
and `j_n` are computed from the actual lower coefficients and `g_n`. The
quotient module identifies where each row obstruction lives, but supplies no
map taking one *vanishing* class to a nonzero scalar multiple of `kappa` at a
later row. Any proposed such map on the row cokernels sends zero to zero.
One could introduce a different defect class before solving a row, but a
propagation theorem would then have to define that class, derive its
same-array transition law, and prove its nonvanishing from all power,
Jacobian, support, and literal `H` rows. The Smith/CRT presentation does none
of these steps.

This rules out the specific inference

```text
kappa != 0 in row 1  =>  a nonzero row-cokernel class persists to a tail row
                          => contradiction,
```
when the propagated object is the actual solvability class `c_n`. It does
not rule out a distinct invariant of the complete coefficient array, nor a
contradiction obtained by eliminating the full equations together.

## Hostile falsifier and remaining global edge

The cited `d=4`, `h=2`, `k=3`, `w=6` support-cut control is a direct hostile
falsifier for the stronger claim that nonzero `kappa` forces a nonzero class
at the first tail cut. It has `kappa=1`, `r'` nonconstant, `c2=-s-3`, and
solves the same-array ordinary power/Jacobian rows through `n=w+1=7`; hence
`c_1=...=c_7=0`. It fails at the next power row and at `J[t^7]`, so it is not
a full pair and does not falsify a later full-system exclusion. Its exact
coordinates and checks are in
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/support-cut-continuation-20260925/result.md`.

The relevant global edge remains: exclude (or construct) a full polynomial
array for an actually admitted original Keller pair in this selected chart
stratum, satisfying the same-pair endpoint equations, all ordinary and
reversed power rows, every Jacobian row, the actual `deg_t(W)=w` condition,
and every literal `H` membership row, while retaining `c2!=0`. The
conditional source-carrier hypotheses above do not establish universal
source admission or transfer this chart-level statement to every W16 source.
The first missing implication for this approach is a defined nonzero defect
invariant with a same-array transition identity that survives the cited
control and all remaining rows; the ordinary row solvability classes cannot
serve that role. Therefore this result gives no full-array verdict, chart
admission, W16 conclusion, or JC2 conclusion.

**Disposition:** scoped no-go for propagation of the ordinary row
solvability classes; no new narrowed coefficient stratum. No computation was
used. The equations and control reference are inherited inputs; no independent
review of this continuation was performed.
