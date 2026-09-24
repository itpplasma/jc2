# Independent review: UFC generic-fiber ramification budget

**VERDICT: PASS WITH SCOPE.** The aggregate generic-fiber degree, complete
Q-pole accounting, Riemann–Hurwitz rearrangement, and rational full-J control
are correct at their stated scopes. The budget does not exclude positive
gradient order or establish an additional actual-source restriction beyond
the displayed identity.

## Freeze and provenance

The packet is frozen at base/source commit
`1bf19dc05989d338dc28c557f72a7259b8966e86`, which exists in the object
database. The current checkout at review time was
`10ae014d99c57b35daf6bb5419780499d8106dfe`. The candidate result hash matches
the manifest:

```text
result.md  bf442708159bfd1c0ad9621390d9a438c27dfa4299aca23b67fb3ddaf94fc8e8
```

All five listed input hashes were recomputed and match:

```text
research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/result.md
  22be379e76a0c4d072625cd0c62411e20a535507aceb36812cb585a09db97e07
research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/review-luna/review.md
  a437201328efd12a67962f198e42b39e9ca39d88cc1adf671d248e1640102274
research/coord-20260924/strategy-execution/G09-generic-projection-sign/audit/result.md
  1ffaef33e9e7208ad8b84e2654f41304bc73282baa2a7a25e8cf03f6c22a8f31
research/coord-20260924/UFC-cross-component-gluing/result.md
  8be9ed7c8ff011fa5de210cb64da6cd89152f04ee9d5721a1c72b1a71dce3eb1
research/coord-20260924/UFC-cross-component-gluing/review-luna-low/review.md
  bb8f975830660c2c492719b981f803addde3ae547418bd4a0aef48517e76cb14
```

## Exact scope and reconstruction

Assume one actual polynomial Keller pair `F=(P,Q)` on the whole affine plane,
with `J(P,Q)=1`. Resolve the rational pencil of `P` by a smooth projective
surface that remains isomorphic over the original `A^2`. Its geometric generic
fiber is a disjoint union of smooth projective curves `C_i`, of genera `g_i`.
The rational function `Q` restricts to a morphism `q_i:C_i -> P^1_Q`. It is
nonconstant on each component: a constant restriction would make `dQ` vanish
on its dense affine part, contrary to `dP wedge dQ=dx wedge dy`.

The aggregate degree of `q=disjoint-union q_i` is `mu`, since a generic
`(P,Q)` fiber has `mu=[C(x,y):C(P,Q)]` points. Because `Q` is polynomial, it
has no poles on the affine source. A boundary component on which `P` is
constant is missed by the geometric generic fiber. Thus every Q-pole on that
fiber lies on a boundary divisor `E` where `P|E` is nonconstant and
`q_E=-v_E(Q)>0`, exactly the complete set `H_P` in the packet. For generic
`P`, `E` contributes `d_E=deg(P|E)` distinct points, each a Q-pole of order
`q_E`. Consequently

```text
sum_E q_E d_E = mu,
r_infinity = number of distinct q-poles = sum_E d_E.
```

This classification uses the full boundary of the resolved original source;
it does not drop a pole because it lies on an exceptional or completion
component. At each pole, the ramification index of `q_i` is `q_E`, so total
ramification over Q-infinity is
`sum_E (q_E-1)d_E = mu-r_infinity`.

On the affine source, `dP` and `dQ` are independent, so `q_i` is unramified
there. All remaining ramification is at the finite-valued boundary points
`B_fin`. Componentwise Riemann–Hurwitz gives total ramification
`sum_i (2g_i-2+2 deg(q_i)) = 2mu+2 sum_i(g_i-1)`. Subtracting the infinity
contribution yields exactly

```text
sum_(b in B_fin) (e_b-1) = mu + r_infinity + 2 sum_i(g_i-1).
```

The formula is a same-source aggregate identity. It does not identify
completion divisors with actual height-one primes of the finite normalizer.

## Rational full-J control

For
`P=-(y-x)^4/(2x^2)`, `Q=x^3/(3(y-x)^3)` on the open set
`x(y-x) != 0`, direct differentiation gives `dP wedge dQ=dx wedge dy`.
Put `w=(y-x)/x`; then
`P=-x^2 w^4/2` and `Q=1/(3w^3)`. For generic `P=a != 0`, the fiber splits
into the two components `xw^2=+c_0` and `xw^2=-c_0`, where `c_0^2=-2a`.
Each is `G_m`, with projective completion `P^1_w`; `q_i` has degree three.
Thus `mu=6`. At `w=0` each component has a Q-pole of order/index three,
giving `r_infinity=2` and total infinity ramification four. At `w=infinity`
each component has finite Q-value zero and index three, giving finite
ramification four. Since both genera are zero, the identity reads
`4 = 6 + 2 + 2(0-2)`.

The finite branch points at `w=infinity` approach `(x,y)=(0,0)`, a hole of the
rational map on the affine plane, not source infinity. This is a valid control
against deriving the source-boundary conclusion from the full-J equation
alone. It is not a polynomial Keller source and is no counterexample within
the actual-source hypotheses.

## First remaining gap and valid suffix

**FIRST BAD BRIDGE: none in the claimed RH identity.** The first remaining
source problem is to constrain the genera and, especially, the ramification
indices on finite-valued dicritical boundary points using the original
polynomial source. G10b's necessary condition `q_E > M_E` implies `q_E >= 2`
on a proposed positive-gradient-order polar divisor, but does not bound its
restriction degree or force the finite-valued branch budget to be impossible.
The candidate correctly leaves those terms uncontrolled.

The valid suffix is the exact cross-component budget with the complete Q-pole
set retained. It yields no exclusion or realization of a positive-gradient
order source, no G09 sign theorem, and no JC2 conclusion. The rational control
does not transfer to the polynomial Keller source class.

## Presentation note

The frozen `result.md` contains four literal tab bytes and one backspace in
its opening notation. The tabs corrupt parts of `\\to`, and the backspace
corrupts `\\bar C`. This does not change the mathematical review above, but
the notation should be repaired and the result re-frozen before reuse.
