# Closure: divisor connection is not derived

26 September 2026. This closes the duplicate source-curve/secant route for
`W16_SCOPE_ASSEMBLY`; it proves no source exclusion. Keep the same
hypothetical polynomial pair `F=(P,Q):X=Spec(S)->Z`, with
`S=C[x,y]`, `J(P,Q)=kappa in C*`, `R=C[P,Q] subset A subset S`,
`Y=Spec(A)`, and actual source field `L=Frac(S)`. The complete actual
boundary remains `Y\X=union_i M_i`, with every distinct prime
`p_i=I(M_i)` and every actual index retained; no prime or endpoint is
replaced. For the actual common denominator `D_b in A subset S`, write
`C=V_X(D_b)_red`. The full ordered endpoints are still `(a,b)` in
`E={(a,b) in X x X: P(a)=P(b), Q(a)=Q(b), a!=b}`.

The cited mechanism establishes, when `E` is nonempty, that its joining-line
map is dominant (finite fibers from line normalization), while the `C x X`
endpoint slice has dimension at most one. Thus a generic line in the secant
image avoids `C` at every collision endpoint and avoids every actual `M_i`;
on it, `d=D_b|ell` has positive degree and the residual conductor
`h=H(0,t)` has positive degree when a collision occurs, but
`gcd(d,h)=1`. This is exactly endpoint separation plus disjoint support.
The incidence equations and this coprimality provide no relation between
the coefficients, orders, or degrees of `d` and `h`; dominance also prevents
reusing a dimension-drop argument to obtain a line outside the secants.

Therefore the proposed next test, to connect the two divisors by a new
full-pair relation, is not a consequence of this capsule and is retired as
an unsupported continuation of the same length argument. A genuinely new
input would be an explicit identity or divisor/ideal constraint derived
from the complete same-pair equations for this same `(P,Q)` over `L`,
retaining all endpoints and all actual `p_i`, that links `D_b|ell` to
`H(0,t)` or controls exceptional omitted lines. No such relation is present
in the cited results. This note neither asserts that no relation exists nor
claims `E` empty, line injectivity, or source exclusion.
