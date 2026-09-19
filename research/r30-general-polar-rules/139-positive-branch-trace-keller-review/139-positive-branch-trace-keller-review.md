# Bounded attack 139: TR-Keller at a smooth missing divisor

19 September 2026. This is a fresh attack on the exact open bridge isolated
in review 138:

~~~
J(P,Q)=1  =>  Tr(x^j), Tr(y^j) are regular for 1 <= j <= N-1,
~~~

where N=[C(x,y):C(P,Q)], and hence on the stronger requested range through
the pole degree nu(P). The result below is a rigorous obstruction to the
available Jacobian/residue identities, not a Keller counterexample and not an
unrestricted JC2 claim. No PLAN, graph, or route-ledger file was edited.

## Frontier and frozen inputs

The terminal setup is a genuine polynomial Keller pair

~~~
F=(P,Q): A2_C -> A2_C,       J(P,Q)=1,
A=C[P,Q], K=Frac(A),         L=C(x,y), N=[L:K].
~~~

Assume for the test that the nonfinite locus has a generic smooth target
divisor h=0. The positive branch would need to show that no coordinate power
trace has a pole at A_(h). The first open implication is therefore

~~~
J(P,Q)=1 plus B=C[x,y]
  => Tr(x^j), Tr(y^j) belong to A_(h), all j < N.
~~~

The current worktree was frozen at
HEAD=cc962bd99dba8a4028a5ce6ab85ed733103a1188. An unrelated uncommitted
controller edit to PLAN.md was present and was not changed. Relevant input
digests are:

| input | SHA-256 |
|---|---|
| PLAN.md (current read-only input) | 1f03df4085f289eec615150f9397551703a5c4af7706215a5679bbd54d84223e |
| 138-positive-branch-trace-review/138-positive-branch-trace-review.md | 9dad7e4c3bb3071656b4bf25833b51cbd8dd5355e9118505f2f0fd5cc9fac06d |
| frontier-cross-domain-20260919/02-trace-image-point-defect-and-node-moments.md | 5d4f00b02fcb1cffeb587749a3794b7ee86203574923c8345d4d9841abe49c49 |
| 122-trace-defect-review/trace-image-point-defect-review.md | 064eaffdbc14803ec376430bacbbd0da3ffb40a1a90946612ee0f0e47bfa17db |
| frontier-native-fiber-trace-20260919/01-fiber-kernels-and-retained-sheet-traces.md | 14ac61a22016e80dce504897ca422004b383462d9d4b573b5d07a98a881f56a5 |
| frontier-native-fiber-trace-20260919/check_fiber_trace.py | f8c4da08a622c66cb9fc7f8f85b3c81a1198841c59ed660ffa0294aa978cc996 |
| 112-positive-trace-lane/sharp-coordinate-trace-cutoff.md | 4f01ca971fa226950f6eb976938d98facf1544b66d6ce88016c5f3d547b839e3 |

## What the constant Jacobian actually supplies

Put

~~~
D_U = Q_y partial_x - Q_x partial_y,
D_V = -P_y partial_x + P_x partial_y.
~~~

The constant Jacobian gives

~~~
D_U(P)=1, D_U(Q)=0, D_V(P)=0, D_V(Q)=1,
[D_U,D_V]=0.
~~~

Field trace commutes with these lifted target derivations wherever the
generically finite extension is considered:

~~~
partial_U Tr(b) = Tr(D_U b),
partial_V Tr(b) = Tr(D_V b).
~~~

There is also a precise top-form identity. For b in B, choose a polynomial
one-form beta with

~~~
d beta = b dx wedge dy.
~~~

Since dP,dQ are a polynomial basis of one-forms when J(P,Q)=1, write

~~~
beta = a dP + c dQ,       a,c in B.
~~~

Using dx wedge dy=dP wedge dQ and taking the field trace gives

~~~
Tr(b) dU wedge dV
  = d( Tr(a) dU + Tr(c) dV ).                    (1)
~~~

This is the strongest relevant residue identity supplied by the reviewed
constant-Jacobian argument. It is valid for every source polynomial b, but
its primitive coefficients lie in the trace module T_F=Tr(B), not
automatically in A.

## Smooth-divisor obstruction: pure poles are invisible

At a smooth point of h=0, choose completed target coordinates (u,v) with
u=h and write

~~~
dU wedge dV = J(u,v) du wedge dv,
~~~

where J(u,v) is a formal unit. The local pole ring is the one-axis
localization

~~~
R_smooth = C[[u,v]][1/u].
~~~

For every integer k >= 1, direct differentiation gives

~~~
u^(-k) du wedge dv = d( -v*u^(-k) du ).             (2)
~~~

Indeed, d(v*u^(-k)) wedge du = -u^(-k) du wedge dv.
The unit factor does not repair the obstruction: for any Laurent coefficient
tau in R_smooth, integrate tau*J coefficientwise in v; if H_v=tau*J, then

~~~
tau J du wedge dv = d( -H du ).                     (3)
~~~

Thus the local top de Rham group of the smooth one-axis localization is zero.
In particular, a simple endpoint pole is compatible with the exact identity
(1). For tau=-r/u, the explicit primitive is

~~~
tau du wedge dv = d( r*v/u du ).
~~~

This is a genuine codimension-one obstruction to the proposed inference:
the volume-form identity and all of its local exactness consequences cannot
turn a pure u^(-r) trace pole into a contradiction. The valuation equality

~~~
ord_E(dx wedge dy) = ord_E(dP wedge dQ)
~~~

at a boundary divisor E is the same source two-form equality. It records one
order of a volume form after a boundary model is supplied; it does not control
the sum of leading coefficients in Tr(x^j) or Tr(y^j) at the target DVR.

There is a real distinction at a node. In
C[[u,v]][1/(uv)], mixed terms u^(-a)v^(-b) du wedge dv need not be exact;
the reviewed node argument kills those mixed-negative coefficients using all
target multipliers. A generic smooth point of a nonproper divisor has only the
one-axis ring above, and the F_m endpoint is exactly a pure pole. The node
identity therefore does not imply TR-Keller.

The codimension-one fullness statement in the trace review makes the same
boundary explicit: at a component of the nonfinite divisor,

~~~
(T_F)_(h) = (A[1/d])_(h) = K.
~~~

This does not say that every element of K is the trace of one fixed
coordinate power. It does show why local derivative stability alone cannot
force T_F to equal A_(h): the available module identity is already full at
the generic divisor. A source-ring or global-boundary restriction is still
needed to select the coordinate moments.

## Mandatory exact controls

### Quasi-finite non-Keller family

For

~~~
F_m(x,y)=(u,v)=(x, x*y^m+y),       m >= 2,
~~~

the map is surjective and quasi-finite, of geometric degree m. In
K=C(u,v), multiplication by y has characteristic polynomial

~~~
T^m + (1/u)T - v/u.
~~~

Consequently

~~~
Tr(y^j)=0                  for 1 <= j <= m-2,
Tr(y^(m-1))=-(m-1)/u,
Tr(x^j)=m*u^j              for every j >= 1.
~~~

The divisor u=0 has one retained sheet y=v and m-1 escaping sheets. The
first pole is the pure endpoint pole -(m-1)/u, and it is locally exact by
(2):

~~~
-(m-1)/u du wedge dv
  = d((m-1)*v/u du).
~~~

The Jacobian is 1+m*x*y^(m-1), so this is not a Keller counterexample. It is
the mandatory stress test showing that quasi-finiteness, a retained affine
sheet, lower-moment cancellation, and the available smooth-divisor residue
identity do not control the endpoint.

The independent replay

~~~
python3 research/r30-general-polar-rules/frontier-native-fiber-trace-20260919/check_fiber_trace.py
~~~

returned PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW, with 12 sharp non-Keller
families and 18 Newton controls. The separate root-of-unity control also
returned sharp coordinate-trace cutoff: PASS; N=2,...,8. These are exact
controls only; neither supplies a Keller pair.

### Degree-one Keller automorphism

As a positive sanity control, take the triangular automorphism

~~~
P=x,       Q=y+x^2,       J(P,Q)=1,
x=P,       y=Q-P^2.
~~~

Here N=1, the map is finite etale, and the field trace is the identity:

~~~
Tr(x^j)=P^j,
Tr(y^j)=(Q-P^2)^j.
~~~

An exact SymPy replay checked J=1, both inverse identities, and the pure-pole
primitive above; it returned

~~~
PASS: degree-one Keller automorphism J=1, inverse identities, and pure-pole primitive
~~~

This control validates the signs and inverse-coordinate convention but has no
missing divisor and therefore cannot address the N>1 bridge.

## Verdict and first unsupported implication

**VERDICT: OPEN / RIGOROUS LOCAL OBSTRUCTION.** The constant-Jacobian
identities do yield the traced exact-form relation (1), and they kill
mixed-negative moments at an ordinary node. At a smooth target divisor, every
pure pole is locally exact, so these identities do not rule out the first
endpoint pole seen in F_m.

The first unsupported implication is exactly

~~~
J(P,Q)=1 and B=C[x,y]
  => every coordinate trace has nonnegative valuation at every smooth
     missing target divisor.
~~~

The surviving conditional suffix is unchanged:

~~~
TR-Keller
  => finite coordinate-trace detector
  => F finite etale
  => N=1 and nu(P)=1.
~~~

No Keller counterexample was constructed. The obstruction only retires the
current smooth-divisor residue/volume-form mechanism as a proof of TR-Keller.
A successful repair must use genuinely source-specific information beyond
quasi-finiteness, lower moment cancellation, and local exactness: for example,
the multiplicative coupling of source products in the actual trace image, or a
global compactification constraint on all polar branches.
