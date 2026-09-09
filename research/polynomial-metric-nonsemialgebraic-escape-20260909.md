# Polynomial metrics need not admit semialgebraic witnesses of incompleteness

9 September 2026. Author proof; independent Sol review passed on frozen SHA-256
`a01cdc3654d1f0ff24fa993e95d3b908419d1a6637708c557192ecf3acd85317`.
Input: jc2 `e018f9e53de7a129c73c0c983f6edb1b5443e191`, clean;
empty patch SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The tested inference is the generic semialgebraic-arc reduction discussed in
`research/bigger-picture-screen-20260909/METRIC.md`, section 5.

## Exact claim and conventions

There exists a positive Hermitian metric on C² with polynomial coefficients
and determinant one that is incomplete, although EVERY escaping complex
semialgebraic arc has infinite metric length. The metric is not Kähler.
This refutes an arc-selection argument based on semialgebraicity of the
coefficients alone. It does not refute PCY2 or its Kähler-specific version.

A complex semialgebraic arc means a continuous map from a real interval into
C² whose four real coordinate functions are semialgebraic, piecewise C¹
locally, with norm tending to infinity at the endpoint under consideration.
Finite or infinite parameter endpoints are allowed; a rational reparametrization
reduces to t tending to zero. Length is invariant under the usual monotone
piecewise C¹ reparametrizations. No curve is assumed to be a geodesic.

## 1. Metric and finite-length escape

In standard complex coordinates (z,w), set

    theta1=dz+(1-z)dw,
    theta2=-(z+1)dz+z²dw,
    ds_g²=|theta1|²+|theta2|².

The coframe matrix

    B(z)=[[1,1-z],[-(z+1),z²]]

has determinant z²+(1-z)(z+1)=1. Thus g is positive everywhere, all its
coefficients are polynomials in z,w and their conjugates, and det g=1.

For the real escaping curve

    z=t, w=log(t)-1/t,  1<=t<infinity,

one has theta1(gamma')=t^-2 and theta2(gamma')=0. Its length is exactly one.
A finite-length escaping curve is Cauchy toward its endpoint and cannot
converge in C², since a positive smooth metric induces the ordinary local
topology. Hence this is an incomplete Riemannian metric.

## 2. Every finite-length escape has a logarithmic constraint

This step applies even to nonsemialgebraic, locally piecewise C¹ curves.
Let gamma be any finite-length escaping curve. Then |z| tends to infinity.

To verify this last assertion without an implicit assumption about the z
limit, fix M. On the entire vertical cylinder |z|<=M+1, the metric has a
uniform Euclidean lower bound c_M²>0: B(z)^-1 is bounded on that compact
z-disc, independently of w. Choose a tail whose total g-length is less
than c_M. If that tail visits |z|<=M, it cannot subsequently reach |z|=M+1,
because crossing the intervening annulus costs at least c_M. The remaining
tail would then stay in the cylinder and have finite Euclidean length,
hence a finite Euclidean limit. That contradicts escape. Thus eventually
|z|>M, for every M. In particular a finite z limit, or bounded oscillation
of z with w escaping, cannot occur.

On a tail with |z|>=1, the branch-independent real function

    f=Re(w)-log|z|+Re(1/z)

satisfies

    df=Re(theta2/z²).

Its total variation along the tail is bounded by the g-length, since
|z|^-2<=1 and |theta2(gamma')|<=|gamma'|_g. Therefore f has a finite limit.
As 1/z tends to zero, every finite-length escaping curve satisfies

    Re(w)=log|z|+O(1).

This argument requires neither a complex logarithm branch nor monotonicity
of z, and it retains both real and imaginary parts of arbitrary complex arcs.

## 3. No semialgebraic arc can satisfy the constraint

For completeness, the elementary algebraic-growth argument can replace an
unquoted Puiseux theorem. Every real univariate semialgebraic function is
algebraic over R(t), on a sufficiently small interval. Indeed its graph is
a finite union of basic semialgebraic sets. After splitting weak inequalities
into equality and strict-inequality cases, a nonempty piece described only
by strict inequalities would be open in R², which is impossible for a graph.
Thus each nonempty piece lies in the zero set of some nonzero polynomial;
the product of those finitely many polynomials vanishes on the graph.

Apply this to the real coordinates of a semialgebraic arc. The functions

    R(t)=|z(t)|, W(t)=Re(w(t))

belong to an algebraic extension of R(t), because R² is the sum of the
squares of the two z coordinates. Since R tends to infinity, it is
nonconstant; consequently R and W satisfy a nonzero polynomial relation
P(R,W)=0 with real coefficients. One can see this by transcendence degree:
the field they generate has transcendence degree at most one over R.

Such a relation is incompatible with R tending to infinity and
W=log R+O(1). Write

    P(R,W)=sum_{i=0}^N R^i p_i(W),  p_N nonzero.

For large R, p_N(W) is nonzero and has the leading growth of a nonzero
power of log R (including power zero). Each ratio

    R^(i-N) p_i(W)/p_N(W),  i<N,

tends to zero: any fixed power of log R is dominated by R. Dividing the
polynomial relation by R^N p_N(W) would therefore give 1+o(1)=0.
This contradiction proves infinite length for every escaping semialgebraic
arc, including every locally piecewise C¹ parametrization in the convention
above.

## 4. Exact Kähler failure and endpoint

The metric coefficient g_(w,bar w)=|1-z|²+|z|^4 has
`partial_z g_(w,bar w)=-1` at z=0, whereas
`partial_w g_(z,bar w)=0` everywhere. Thus the Kähler integrability identity
fails. Also d theta1=-dz wedge dw and d theta2=2z dz wedge dw.

The control retains standard C², positivity, polynomiality, determinant one,
and an actual finite-length escaping curve. It deliberately does not retain
Kähler integrability. Therefore a PCY2 argument reducing incomplete metrics
to semialgebraic arcs must use additional structure, such as Kähler
integrability, BEFORE invoking that reduction. Merely applying curve
selection to polynomial metric coefficients is invalid.

No universal Kähler-specific arc reduction or completeness theorem is proved.
No external literature theorem is used as a premise: the required elementary
semialgebraic algebraicity fact and the growth contradiction are proved above.
