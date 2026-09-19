# Independent review: all-degree reconstruction screen

19 September 2026. This reviews
`frontier-cross-domain-20260919/03-all-degree-reconstruction-screen.md` on
current `main`. The bounded 118/119 result is retained as provenance; this
review does not replace or widen its rank certificate.

## Verdict and frozen inputs

VERDICT: **PASS (scoped)**

REVIEWED SCOPE: Theorem A for every polynomial mate degree, including its
`F=0` branch; Theorem B for an integral affine enlargement; the literal
`Y_a` pullback and boundary for every `a != 0`, including `a=1`; and the
claimed exclusion of affine-in-one-source-coordinate first components. The
review was made at `HEAD=18ff90d63d3931336fb23a1eba8b5cb582051fb1`.

The reviewed packet and relevant provenance inputs have these SHA-256
digests:

~~~text
e790cfcfde27e9ae5ceac3f5b8001360b58ec58abdf540f29ac6f6c592fbbf13  frontier-cross-domain-20260919/03-all-degree-reconstruction-screen.md
882dee79c0339621a1a794be242c284f938540c5074b26ccbe43de31fca140ed  118-reconstruction-lane/README.md
dfa7a35554e0170e0d17ad9f825140045e593ab903d343e2d0ad936d7b945959  118-reconstruction-lane/reconstruct_y1_boundary.py
c4234d6aa1835aea0a36a91ecf880d2cf1082cb6bf65cf8b144e648caf1512d5  119-reconstruction-review/119-reconstruction-review.md
8cd6b36d00cd0401b7d520f3661cac2bd99966912e0a0fc9bfc98796b3ee3faa  frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md
~~~

No `PLAN.md`, graph, route ledger, frozen registry, or prior packet was
edited. The existing 118 replay still returns generic degree `3`, rejects
the nonconstant-Jacobian candidate, and reports the rank pair `(9,10)`.

## Theorem A: arbitrary mate degree

Let

~~~text
P = x F(y) + G(y),       Q = sum_(i=0)^n q_i(y) x^i,
~~~

with `F != 0` and `n=deg_x(Q)>0`. Since the top coefficient of `Q` has no
`q_(n+1)` term, direct expansion of
`J(P,Q)=P_x Q_y-P_y Q_x` gives

~~~text
[x^n]J(P,Q) = F q_n' - n F' q_n
             = F^(n+1) (q_n/F^n)'.
~~~

The equality is in the characteristic-zero field `C(y)`. The coefficient
of `x^n` in the constant `kappa` is zero, so `q_n/F^n` has zero derivative
and is a constant `c in C`; hence `q_n=cF^n`. Subtracting `cP^n` preserves
the Jacobian and cancels the top `x` coefficient. It strictly lowers
`deg_x(Q)`, because `F != 0`. Induction terminates at a polynomial
`q_0(y)`, where

~~~text
F q_0' = kappa.
~~~

Units in `C[y]` are constants. Thus `F` is a nonzero constant and
`q_0=(kappa/F)y+d`. Reversing the subtractions gives

~~~text
Q = (kappa/F)y + H(P),       H in C[T].
~~~

This proves the stated conclusion without a bound on `deg(Q)` or on the
coefficient degrees. It also proves that `P` is a polynomial coordinate:
`P/F=x+G(y)/F` and `y` are coordinates.

For `F=0`, the equation is instead

~~~text
-G'(y) Q_x = kappa.
~~~

Again both factors are polynomials whose product is a nonzero constant, so
`G'=g in C*` and `Q_x=-kappa/g`. Since `G=gy+d` is a coordinate, integration
gives the explicit triangular form

~~~text
Q = -(kappa/g)x + H(G),       H in C[T].
~~~

The packet's phrase “analogous triangular formula” is therefore correct. No
division by a polynomial is being used in the polynomial ring: the only
division occurs in `C(y)` to identify a constant ratio, after which the
identity `q_n=cF^n` is polynomial.

As an independent exact regression, SymPy 1.14.0 (Python 3.14.6) expanded the
top-row identity for generic `F,G` and `n=1,2,3,4`, checked
`J(P,cP^n)=0`, checked the displayed `F=0` triangular formula, and returned
`PASS` in each case. This finite check is only a replay of the displayed
identity; the induction above is the all-degree argument.

## Theorem B: proper affine enlargement

Identify the restriction map with an inclusion `S subset B`, where
`Y=Spec(S)` is integral affine and `X=Spec(B)=A2` is its open copy. If the
restriction `P|X` is a coordinate, choose `v in B` with

~~~text
B = C[P,v],       c = J(P,v) in C*.
~~~

The chain rule in the coordinates `(P,v)` gives

~~~text
J(P,Q) = c * partial_v(Q).
~~~

For `J(P,Q)=kappa != 0`, polynomial integration in `v` gives

~~~text
Q = (kappa/c)v + H(P),       H in C[T].
~~~

Indeed, after subtracting `(kappa/c)v`, the remaining polynomial in
`C[P,v]` has zero `v`-derivative; characteristic zero forces all positive
`v` coefficients to vanish. Since `P,Q in S`, this identity gives

~~~text
v = (c/kappa)(Q-H(P)) in S.
~~~

Consequently `B=C[P,v] subset S subset B`, hence `S=B`; the open copy is all
of `Y`. No finiteness of `Y` over the target is needed. Thus the theorem
correctly contradicts a nonempty boundary of a proper affine enlargement.

## Literal `Y_a` source and all boundary parameters

For `a != 0`, use

~~~text
q=x,  w=1+xy,  r=y(1+xy),  s=y(y(1+xy)-a).
~~~

The three defining equations

~~~text
qr=w(w-1),       qs=(w-1)(r-a),       ws=r(r-a)
~~~

vanish identically under this pullback. On `q=w=0`, the second equation
forces `r=a`, while the third imposes no condition on `s`; hence the missing
locus is exactly

~~~text
E = {q=w=0, r=a},       s arbitrary.
~~~

The identity

~~~text
a = qs - wr + wa + r
~~~

modulo the second defining equation shows that `D(q),D(w),D(r)` cover
`Y_a` when `a != 0`. On `D(q)` and `D(w)` one recovers the source
`x,y`; on `D(r)`, the only points not in the source image are the displayed
`w=0, r=a` line. Together with the supplied smooth/integral surface argument,
this establishes a proper integral affine enlargement containing the plane.
The existing exact surface control also returns a unit singular-locus ideal
for `a=1,2,3,-1`.

The boundary is not a formal artifact for any nonzero `a`. For an arbitrary
boundary parameter `t`, set

~~~text
y=T,       x=-T^(-1)+aT^(-2)+tT^(-3).
~~~

Then, exactly,

~~~text
(q,w,r,s)=(-T^(-1)+aT^(-2)+tT^(-3),
           aT^(-1)+tT^(-2),
           a+tT^(-1),
           t),
~~~

so the limit is `(0,0,a,t)` and `s=t` identically. At `a=1` this is exactly
the 118 path and gives the line `q=w=0,r=1`. Thus `a=1` has no hidden
exception in the all-degree argument; `a=0` is correctly outside scope.

## Application to affine-linear and `x`-degree-at-most-one components

For

~~~text
P = alpha q + beta w + gamma r + delta s + epsilon,
~~~

the literal pullback is

~~~text
P = x(alpha+beta*y+gamma*y^2+delta*y^3)
    + delta*y^2 + (gamma-a*delta)y + beta + epsilon.
~~~

This is exactly `xF(y)+G(y)`. If a regular `Q in S` made its restriction a
constant nonzero-Jacobian pair, Theorem A would make `P|X` a coordinate, and
Theorem B would force `Y_a=X`, contradicting `E != empty`. This covers every
coefficient choice, every degree-drop specialization, every mate degree, and
all `a != 0`; it contains the `a=1`, `P=q` bounded experiment as a special
case without overwriting it.

The same implication applies to any (possibly nonlinear) `P in S` whose
pullback happens to have `deg_x(P)<=1`: write that pullback as `xF(y)+G(y)`
and repeat Theorems A and B. This extension is valid only after the stated
polynomial pullback and source-coordinate convention have been checked.

For a direct check at the fixed 118 component `P=q=x`, Theorem A gives
`Q=kappa*y+H(x)`. On `D(r)`,

~~~text
x=w(w-1)/r,       y=r/w.
~~~

At the generic point of `E`, `r=a` is a unit and `w` is a transverse local
parameter, so the `kappa*r/w` term has a nonzero simple pole while `H(x)` is
regular. For `a=1`, the exact path above gives the same divergence. This is
consistent with, and does not replace, the bounded rank-9/rank-10 obstruction
in 118/119.

## First bad bridge and surviving suffix

FIRST BAD BRIDGE: any attempted extension from the screened class to a first
component with `deg_x(P)>=2` (or an arbitrary hypothetical normalization) is
unsupported. The packet supplies no coefficient-elimination lemma making
such a `P` a coordinate, no polynomial source automorphism reducing it to
`deg_x<=1`, and no boundary-pole argument for its possible mate. The phrase
“exchange `x,y` or use a certified source coordinate change” is a conditional
future route, not such a reduction. Raising the mate-degree cap does not
repair this missing source-component step.

CONDITIONAL SUFFIX THAT SURVIVES: all-degree exclusion on `Y_a` for every
regular Keller mate whose first component pulls back with `deg_x<=1`, including
all affine-linear combinations of `q,w,r,s` and the complete 118/119 fixed
`P=q` bounded provenance. The degree-`>=2` lane remains the precise next
reconstruction obligation.

REPLACEMENT ARGUMENT: none required inside the reviewed scope.

UNNECESSARY DEPENDENCIES: the proof uses neither generic-fiber degree,
finite-target normalization, canonical-divisor calculations, cusp excess, nor
any guessed mate-degree cap. The 118/119 rank calculation is historical
bounded evidence, not an input to Theorems A or B.

NON-CLAIMS: this is not a Keller counterexample, a noninvertibility
certificate, a classification of all finite normalizations, or an unrestricted
JC2 result. It does not exclude a genuinely higher-`x`-degree `P`, a
coordinate after an unproved source change, another boundary coordinate, or
another surface. It makes no assertion for `a=0`.

REOPENING CONDITION: provide a source-faithful polynomial-coordinate reduction
for a genuine `deg_x(P)>=2` component, or analyze such a component directly
with its submersion and boundary-realization hypotheses. Only then can the
all-degree screen be extended beyond its present class.
