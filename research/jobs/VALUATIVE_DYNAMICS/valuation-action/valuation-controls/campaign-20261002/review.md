# REVIEW / RESULT — valuation action controls

Input: `controls-20261001.md`, SHA-256
`2403b7b45b43d86adcfb66f33867f70ac373db236c5f1d3fa4e8636c3657bdcd`.
Capsule: `VALUATIVE_DYNAMICS/valuation-action/valuation-controls` (open,
runnable; consumer `VALUATIVE_DYNAMICS`). Review base:
`d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`. Tracked patch digest:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The frozen input was not changed.

## Result

No formula error found in the controls. For a primitive divisorial valuation
`v` on the source with raw pushforward `F_*v = e w` for primitive divisorial
`w` on the target, the checked identity is

\[
A(v)+v(J_F)=eA(w),\qquad (F_*v)(g)=v(g\circ F),\qquad
A(q)=1+q(dx\wedge dy)
\]

with target coordinates used for `w`. The local normal form at the generic
points has transverse parameter `u=t^e` and a separating residue parameter
`s=z`; its differential contributes `e t^{e-1}dt\wedge dz`. Thus the
Jacobian order includes the generic ramification correction `e-1` (over
characteristic zero). This sign agrees with pullback of the target volume
form. For polynomial iterates, use
`J_{F^n}=\prod_{i=0}^{n-1}J_F\circ F^i` and the raw valuation at that
iterate; this gives no assertion that its center stays at infinity.

When `d(F,nu)=-\min(\nu(F_1),\nu(F_2))>0` on the infinity domain and
`F_\bullet nu=(F_*nu)/d(F,nu)`, homogeneity gives

\[
A(F_\bullet nu)=\frac{A(nu)+nu(J_F)}{d(F,nu)}.
\]

At `d(F,nu)=0`, division does not define a normalized valuation in that
domain, so the normalized action and this displayed quotient are undefined.
The raw pushforward may still exist and have an affine center.

## Recomputed controls

**Automorphism `H_d=(y,y^d-x)`, `d\ge2`.** It has polynomial degree
`mu_poly=d`, inverse `(X^d-Y,X)`, Jacobian `1`, and function-field cover
degree `[C(x,y):H_d^*C(X,Y)]=1`. For source `v_inf=ord_{Z=0}` on `P^2`,
`v_inf(x)=v_inf(y)=-1`. The raw target valuation `q=H_{d*}v_inf` satisfies
`q(X)=-1`, `q(Y)=-d`; hence it is primitive, `e=1`, and its center is the
target infinity point `[0:1:0]`. A generic target linear form `aX+bY+c` has
value `-d` if `b!=0`, and `-1` if `b=0,a!=0`. Consequently the infinity
normalization denominator is `d(H_d,v_inf)=d`, and the normalized values
are `(-1/d,-1)` on `(X,Y)`. Since `J=1`, pullback of the target affine
two-form is the source affine two-form, so `A(q)=A(v_inf)` and the raw
identity holds with `e=1`; after normalization its value is divided by
`d`. This keeps the raw target prime and the normalized infinity valuation
distinct. No prime of an actual Keller source is represented here.

**Nonproper map `G=(x,xy)`.** It has polynomial degree `mu_poly=2`,
Jacobian `x`, and function-field cover degree `1`:
`C(X,Y)\simeq C(x,y)` via `X=x`, `Y=xy`, with inverse `y=Y/X` on `X!=0`.
The source prime `E` is given near its generic point by `x=t`, `y=z/t`,
so `v_E(x)=1`, `v_E(y)=-1`; it is centered at infinity on the chosen source
compactification. The map there is `(X,Y)=(t,z)`, so `E` maps with
valuation index `e=1` to the affine target prime `D=(X=0)`, not to infinity.
Indeed `G_*v_E(X)=1`, `G_*v_E(Y)=0`, hence `G_*v_E=ord_D`. Also
`J_G=x`, `v_E(J_G)=1`, and
`dx\wedge dy=t^{-1}dt\wedge dz`, giving `A(v_E)=0`; `A(ord_D)=1`.
Thus `0+1=1=1\cdot1`, while dropping the Jacobian correction would fail.
The infinity denominator is `d(G,v_E)=0` because both output coordinates
have nonnegative value. The raw affine-centered mark is retained for the
raw action, and omitted from the normalized infinity domain; there is no
normalized action at this endpoint. This verifies nonproperness directly:
as `t\to0` with fixed `z`, source points escape while `(X,Y)\to(0,z)`.

**Ramification-only control `R=(x^2,y)`.** This is solely a local formula
control, not a nonproper or Keller source. Its polynomial degree is
`mu_poly=2`, and its function-field cover degree is `2`, with
`C(X,Y)\hookrightarrow C(x,y)`, `X\mapsto x^2`, `Y\mapsto y`. For
`v=ord_{x=0}`, the target prime is `w=ord_{X=0}` and
`R_*v(X)=2`, `R_*v(Y)=0`, so `e=2`. The Jacobian is `2x`, hence
`v(J_R)=1=e-1`; both affine divisor log discrepancies are `A(v)=A(w)=1`.
Therefore `A(v)+v(J_R)=2=eA(w)`. This explicitly checks the generic
ramification term without assigning it to either of the other examples.

## Scope and next adapter

The controls verify the raw formula, the positive-denominator formula, and
the `d=0` stopping rule. They yield no claim about an actual Keller source,
its retained or omitted boundary primes, a stable/eigenvaluation, or a
source-wide exclusion. In particular, retained affine-centered raw
valuations remain affine-centered under every polynomial iterate; an
omitted valuation may enter, and the normalized infinity action stops at
`d=0`.

The next adapter must start from the actual hypothetical Keller map and its
marked source compactification: name each retained and omitted source
prime, compute its raw pushforward and center at every required iterate,
record the valuation index `e`, polynomial degree `mu_poly`, function-field
cover degree/fields, Jacobian order, and infinity denominator separately,
and establish positivity of that denominator wherever the normalized action
is used. Only then can a stable-domain claim be tested. First gap: the
actual Keller source and these marks are not supplied by this control input.
