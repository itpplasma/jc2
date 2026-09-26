# Two negative layers with an affine positive profile

**Mode / result:** FALSIFY; scoped no-go for a natural three-layer first-coordinate family.

## Claim and scope

In `B_2 = C[q,w,r]/(q^2 r - w(w-1))`, put `T=w(w-1)` and

```text
F_(alpha,beta) = r^2 + r + q(alpha*w + beta),
alpha,beta in C, (alpha,beta) != (0,0).
```

Every member has a critical point on the chart `q != 0`. Thus no polynomial
`G in B_2` satisfies `{F_(alpha,beta),G}=1`. Under the reviewed native decoder
`phi_2`, `P=F_(alpha,beta)(phi_2)/2` is an actual polynomial and has a source
critical point; consequently `J(P,Q)=0` there for every polynomial
`Q in C[x,y]`. This rules out a Keller mate for this family. It is neither a
native bracket-one pair nor a plane Keller counterexample, and it says nothing
about unrestricted JC2.

This is the next weight pattern explicitly left open after the reviewed
two-layer and balanced-three-layer results: two negative layers and one
positive layer. Its weights are `-4,-2,+1`; its chart degree in `w` is four.
The lowest coefficient at weight `-4` is `T^2`, so the coprime-root descent
does not apply (`gcd(4,2)=2`). The weight `-2` term is `r`, whose coefficient
is nonzero at both boundary origins.

## Exact critical-point proof

On `q != 0`, use `r=T/q^2` and set `K=alpha*w+beta`, `T'=2w-1`, and
`X=2T+q^2`. Then

```text
F = T^2/q^4 + T/q^2 + q*K,
q^5 F_q = -2*T*X + q^5*K,
q^4 F_w = X*T' + alpha*q^5.                 (1)
```

If `alpha != 0`, the two critical equations imply

```text
2*alpha*T + T'*K = 0.                       (2)
```

Indeed, (1) gives `X*(2*alpha*T+T'*K)=0`, while `X=0` would force
`alpha*q^5=0`. The left side of (2) is
`4*alpha*w^2 + (-3*alpha+2*beta)*w - beta`. It has a root `z` with
`T(z)*T'(z) != 0`: it is nonzero at `w=1/2`; if `beta=0`, take `z=3/4`;
if `beta=-alpha`, take `z=1/4`; otherwise neither endpoint is a root, so
either root works. For this `z`, the degree-five polynomial

```text
q^5 + (T'(z)/alpha)*q^2 + 2*T(z)*T'(z)/alpha
```
has a root `q0 != 0`, since its constant term is nonzero. Equations (1)
then hold, using (2).

If `alpha=0`, then `beta != 0`. Set `z=1/2`. Here `T=-1/4`, `T'=0`, and
the critical equations reduce to

```text
beta*q^5 + q^2/2 - 1/4 = 0.
```

This nonconstant polynomial has a nonzero complex root. In both cases,
`r0=T(z)/q0^2` gives an actual point of `B_2` with `dF=0`.

Since `z` avoids `0` and `1`, choose `d0` with `d0^2=z` and set
`x0=q0/d0`, `y0=(d0-1)d0^2/q0^2`. Direct substitution gives
`phi_2(x0,y0)=(q0,z,T(z)/q0^2)`. Also `J_xy(q,w)=2q0^2 != 0`, so the lift
is an ordinary local source point and `dP(x0,y0)=0`.

## Decoder and membership

The finite native decoder is

```text
D = 1 + x^2*y,
q = x*D,
w = D^2,
r = 2*y + x^2*y^2.
```

It satisfies `q^2*r=w(w-1)` and the reviewed Jacobian identities
`J(q,w)=2q^2`, `J(q,r)=2(2w-1)`, `J(w,r)=4rq`. The family member is already in
the unique monic normal form

```text
A(q,r) + w*B(q,r),
A = r^2+r+beta*q,  B = alpha*q.
```

The decoded plane polynomial is explicitly

```text
2P = 2y + 4y^2 + x^2*y^2 + 4x^2*y^3 + x^4*y^4
     + (alpha+beta)*x + (3alpha+beta)*x^3*y
     + 3alpha*x^5*y^2 + alpha*x^7*y^3.
```

The attached checker reduces every supplied polynomial in `q,w,r` by
`w^2=w+q^2*r`, checks the generator brackets, decodes to `Q[x,y]`, and checks
the chain-rule Jacobian identity on an independent sample mate. It also checks
the displayed critical equations symbolically. For example, `alpha=1,
beta=0` has the explicit critical-chart data `w=3/4` and
`16*q^5+8*q^2-3=0`; every root is nonzero.

## Exclusion audit

- The reviewed two-layer theorem has exactly one negative and one positive
  layer; the balanced theorem has one negative, one zero, and one positive
  layer. This family has two negative layers and no zero layer.
- It has both strict weight signs and three nonzero layers, so it passes the
  reviewed halfspace/layer-count necessary conditions. It is not a one-sided
  coordinate, including after the recorded shear: for
  `sigma_h(w)=w+q^2h`, `sigma_h(r)=r+(2w-1)h+q^2h^2`, the inverse image of
  `F` has a negative `r^2` term and, for nonzero `h` of degree `d`, an
  uncancelled top term of weight `4+4d` from `(r-(2w-1)h+q^2h^2)^2`.
- The HC2 mixed-binomial controls have the form `a*r^m+q^k` up to the stated
  Poisson shears. Our normal form has an additional `r` term and a `q*w`
  profile. A shear of `a*r^m+q^k` has `r`-degree `m`; matching degree two
  requires `m=2`. In its `B_2` normal form, the `w*r` coefficient is `4a*h(q)`;
  matching the present form forces `h=0`, after which the linear `r`
  coefficient is zero rather than one.
- The affine-`r` control is at most linear in `r`. The separated-potential
  chart form is `a*q^(s-2)*T+g(q)+h(w)` and cannot produce `q^-4*T^2`.
  The reviewed cubic `wr` family has chart degree at most three, whereas this
  family has degree four. It is not a fixed-`q` or weighted-homogeneous
  coordinate.
- X3's coprime-negative-depth theorem only excludes a putative mate whose
  negative depth is coprime to this depth `4`; its prime-depth corollary does
  not apply to depth `4`. R17's multiplicity-four `(4,6)` obstruction needs
  a common bottom-root `h` with a zero of multiplicity four; the present
  bottom coefficient `T^2` has multiplicity two at each endpoint and imposes
  no depth `6` on a mate.
- The LND classification only imposes a necessary pencil condition on a
  hypothetical pair. Here `F` itself is outside `C[q]`, so its Hamiltonian is
  not locally nilpotent; no claim is made about an absent mate's whole pencil.

## Frontier record

**First gap:** none for this scoped no-go. The displayed critical point blocks
every polynomial mate, with no bound on mate support.

**Non-claims:** no rational-mate exclusion; no arbitrary-source adapter beyond
the reviewed `phi_2`; no bracket-one producer; no JC2 conclusion.

**Next distinct family:** change the positive weight, for example test
`r^2+r+q^2*K(w)` with `K` nonconstant. The critical equations then eliminate
to `(T*K)'=0`, not (2); this changes the obstruction equation and is not a
degree-only extension of the present calculation. No result for that family
is claimed here.

## Provenance

Controls were read at immutable archive commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`: D0's two-layer theorem and Luna
review, D0's balanced three-layer theorem and Luna review, X1's halfspace and
fixed-`q` reviews, the HC2 late-return review, U1's cubic and LND controls, and
the X2 decoder review. The X2 review is the source for the decoder and the
surface-to-plane chain rule. The current crosswalk is
`research/a1-20260922/surface-scope-crosswalk/review-luna-20260922/review.md`.
X3's prime-negative-extremum control was also read at the same archive pin;
R17's multiplicity-four control was checked at `b6a89181...` in
`research/r17/constructive-counterexample/02-poisson-construction.md`.

The working base when this package began was
`c059980ccebd4c56385a883ba0ee5628e7b0a032`. Existing untracked files in the
shared checkout were left untouched. The decoder, source lift, and
root-selection proof received an independent scoped audit; novelty and
controller integration remain open. No graph, PLAN, route status, or
promotion was changed.
