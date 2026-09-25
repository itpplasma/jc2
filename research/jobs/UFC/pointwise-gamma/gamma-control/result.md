# Rational full-J control: mixed pointwise residual signs

**Disposition:** exact rational falsifier of aggregate-to-pointwise sign inference; not a Keller source and not a UFC_SIGN theorem.

## Frozen setup

Base commit: `89c38626386f21f571971dd9279c9006487d414e` (working tree HEAD).
Coefficient field is `Q`; parameters are independent indeterminates `s,t`,
with a fixed fiber value `p` when restricting to a fiber. All divisor orders
below are exact orders on `P1_s`; no numerical approximation or cutoff is
used. No repository computation script is required: the identities follow by
differentiation and factoring the displayed polynomials.

Take
\[
g(s)=s^2(s-1)^2,\qquad g'(s)=2s(s-1)(2s-1),
\]
and the birational rational chart
\[
y=s,\qquad x=tg'(s)+s^{-1},\qquad P=t,\qquad Q=t^3+g(s).
\tag{1}
\]
On the open set where the chart is birational, `t=P` and
`x_t=g'(s)`. Thus
\[
dx\wedge dy=g'(s)\,dt\wedge ds=dP\wedge dQ.
\]
Equivalently the rational functions in the original variables are
\[
P=\frac{xy-1}{y g'(y)},\qquad Q=P^3+g(y),
\]
and their Jacobian is exactly one as an identity in `Q(x,y)`.

## Fiber differential and residual ledger

Fix generic `p`. On the normalization of the rational fiber component
`A: t=p`, use parameter `s`; then `q_A=Q|_A=p^3+g(s)` and
\[
dq_A=g'(s)\,ds.
\]
The relative differential has order `+1` at each of `s=0, 1, 1/2` and
order `-5` at `s=infinity`: the first three are simple roots of `g'`, while
`g'(s)ds` has order `-3-2=-5` at infinity. Their total is
\[
1+1+1-5=-2=\deg K_{\mathbb P^1},
\]
the exact aggregate boundary identity.

Mark `D_0=(s=0)` as the finite-valued horizontal boundary: on it
`(P,Q)=(t,t^3)`, so restriction degrees are `(1,3)`. The coefficient of
`D_0` in the relative-differential divisor is `k_{D_0}=1`. Its intersection
with `A` at `s=0` is transverse, hence `I_0(D_0,A)=1`. With the reviewed
definition
\[
\Gamma_A(z)=\sum_{D\ne D_0} k_DI_z(D,A)
-\sum_E(q_E+1)I_z(E,A)+\sum_Vc_VI_z(V,A)
-\sum_{C\ne A}m_CI_z(C,A),
\]
the pointwise identity `ord_z(dq_A)=k_{D_0}I_z(D_0,A)+\Gamma_A(z)` gives:

| point on `A` | `ord(dq_A)` | `k_D0 I(D0,A)` | `Gamma_A` |
|---|---:|---:|---:|
| `s=0` | `+1` | `+1` | `0` |
| `s=1` | `+1` | `0` | `+1` |
| `s=1/2` | `+1` | `0` | `+1` |
| `s=infinity` | `-5` | `0` | `-5` |

In particular the residual has both signs, while its aggregate is
`Gamma_A^tot=1+1-5=-3=-2-k_{D_0}I(D_0,A)`. This realizes the reviewed
aggregate identity exactly and falsifies any inference from that aggregate
alone to a pointwise sign restriction.

## Exact scope and missing input

This is a rational full-J pair only. `P` has denominator `y g'(y)` and `Q`
inherits its poles; the original-variable map does not extend as a polynomial
map on all of `A2`. At the simple roots `s=1,1/2` of `g'`, the birational chart
contracts the `t`-line to the affine point `(x,y)=(1/s,s)`, so resolving the
rational map introduces exceptional/marked data there. The positive residual
terms are precisely visible at these omitted/indeterminacy centers; they
cannot be silently treated as an actual polynomial-source boundary ledger.

The absent whole-source input is a **global polynomial extension** of both
outputs across every such center and across the affine pole locus, with the
same Jacobian identity. For transfer to the reviewed actual-source profile,
one also lacks its marked companion data: a same-source distinct strongly
non-equisingular common dicritical, together with the complete source
boundary incidence/vertical coefficients. The rational chart supplies only
the marked `D_0` restriction and the fiber differential above. It therefore
refutes an aggregate-only algebraic implication, but neither realizes nor
refutes a pointwise sign theorem restricted to actual polynomial Keller
sources.

**No status promotion, graph/queue/PLAN edits, commit, or push.**
