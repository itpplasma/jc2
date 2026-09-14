# Two-ended transform of the first hatted defect

12 September 2026. PROVED HERE; scoped exact lemma and Keller countercontrol.
Original unrestricted JC2 remains OPEN.

## 1. Exact chart transform

Let

    P=X^(-u)A(X,w),  Q=X^(-v)B(X,w),  w=XY,
    M=u+v,

and let `E` be the zero-chart hatted bracket from
`first-nonscalar-hatted-row.md`:

    E=(X A_X-u A)B_w-A_w(X B_X-v B).

At infinity put

    tau=X^(-1),  zeta=Y=w/X,

and choose pole orders `ubar,vbar` for which

    Ainf=tau^(u+ubar) A(tau^(-1),zeta/tau),
    Binf=tau^(v+vbar) B(tau^(-1),zeta/tau)

are polynomials with nonzero `tau=0` coefficients. Put `Mbar=ubar+vbar`
and

    Einf=(tau Ainf_tau-ubar Ainf)Binf_zeta
         -Ainf_zeta(tau Binf_tau-vbar Binf).

Since `det(d(tau,zeta)/d(X,Y))=-tau^2`, direct application of the chain
rule gives

    Einf(tau,zeta)
      =-tau^(M+Mbar-1) E(tau^(-1),zeta/tau).             (1)

Consequently

    e_(r,j) X^r w^j
      -> -e_(r,j) tau^(M+Mbar-1-r-j) zeta^j.             (2)

The infinity filtration is therefore the zero-chart total-degree filtration
`r+j`, not the zero-chart row filtration `r`. Terms from different zero rows
can collide at infinity, and different degrees inside one zero row generally
land in different infinity rows. Formula (11) has no coefficientwise
zero-to-infinity transform for `Phi` without an additional isolated-diagonal
hypothesis on the full bivariate common-root jet.

For a Keller pair, (1) sends `E=X^M` to

    Einf=-tau^(Mbar-1),                                  (3)

which is the correct infinity scalar row. The shift by one is forced by the
Jacobian of `(X,Y)->(tau,zeta)`.

## 2. What the endpoint operator does and does not imply

On a nonconstant zero endpoint, after all lower common columns have been
absorbed, retain

    A=S^a+X^r U+O(X^(r+1)),
    B=S^b+X^r V+O(X^(r+1)),
    S(0,w)=G,
    Phi=a V-b G^(b-a)U.

Then the first row is

    C_r=-G^(a-1)
        (Delta G Phi'+(r-b Delta)G'Phi).                 (4)

If `G=H^e`, with `H` not a proper power, the nonzero function-field kernels
are

    Phi=c H^(e lambda),  lambda=b-r/Delta,               (5)

whenever the displayed power belongs to `C(w)`. It is polynomial only when
`e lambda` is a nonnegative integer. The following strata stay separate:

* `Phi=0` is the common-root composition tangent.
* Negative integral `e lambda` gives a rational mode with poles. Polynomial
  descent of `A,B` does not permit deleting it after divisions used to form
  `Phi`.
* For a nonzero constant `G`, the formal parenthesis in (4) only says
  `Phi'=0`; it need not be the first effective endpoint equation because
  `G'=0` and the endpoint filtration can reorder.
* If the endpoint coefficient vanishes, (4) is not the leading reduction.
* Repeated roots and singular/nonreduced spectral strata cannot be removed by
  dividing by `G`, `G'`, or a resultant. Equation (4) remains a polynomial
  identity, but its generic-point solution does not supply descent across
  those strata.

The two-ended positive Magnus lattice

    r in (d/gcd(d,e_0,e_inf)) Z                           (6)

tests global Magnus constants against polynomiality of two fixed endpoint
symbols. It neither identifies a general `Phi` at the two ends nor reverses
the shear (2). Thus (4) plus (6) and two-ended polynomial descent do not force
`Phi=0`.

## 3. Small exact polynomial Keller countercontrol

Take

    P=X+Y^2,
    Q=P^2+Y.                                             (7)

This is a polynomial automorphism:

    Y=Q-P^2,  X=P-(Q-P^2)^2,

and `[P,Q]=1`. In the zero chart, with `(u,v)=(2,4)`,

    A=w^2+X^3,
    B=A^2+X^3 w,
    E=X^6.                                               (8)

At the first unmatched row `r=3`, take `a=2,b=4,Delta=1,G=w`. Then

    U=1,  V=2w^2+w,
    Phi=2V-4w^2U=2w !=0,
    w Phi'-Phi=0.                                       (9)

Every common-root tangent has `Phi=0`, so (9) is a non-tangent resonant
kernel. Both zero hatted polynomials satisfy coefficientwise plane descent.

At infinity `ubar=1,vbar=2`, and

    Ainf=1+tau zeta^2,
    Binf=Ainf^2+tau^2 zeta,
    Einf=-tau^2.                                        (10)

The zero correction `X^3` becomes part of the constant infinity core, while
the terms `2X^3w^2` and `X^3w` land in infinity rows one and two. This is the
smallest nonlinear member (`h=k=2`) of the triangular Keller family
`P=X+Y^h, Q=P^k+Y`; it is an exact two-ended polynomial control, not a plane
Keller counterexample.

## 4. Precise boundary

Equations (1)-(2) disprove transport of a first zero row as a single infinity
row. Example (7) disproves the claim that unrestricted two-ended polynomial
descent forces every resonant `Phi` to be a common-root tangent. Its infinity
endpoint is constant. It therefore does **not** refute a theorem whose stated
hypotheses require two nonconstant proper-power endpoints and an
isolated-diagonal identification of their full common-root jets. That narrower
two-ended singular/nonprimitive problem remains open.

## 5. Exact diagonal transition and the missing isolation

For a Laurent polynomial `F(X,w)`, define its total-degree diagonal by

    D_N F(z) = sum_(i+j=N) [X^i w^j]F(X,w) z^j.

Writing `K=u+v+ubar+vbar-1`, the chart identity (2) gives the exact
coefficient transition

    [tau^(K-N)] Einf(tau,zeta) = -D_N E(zeta).       (11)

If total degree `N` is isolated to one zero-chart row `X^r C_r(w)`, with
`j=N-r`, its contribution is

    -[w^j]C_r(zeta) zeta^j.                           (12)

For the first-defect operator

    C_r = -G^(a-1)(Delta G Phi' + (r-b Delta)G' Phi),

(12) is an exact coefficient of
`G^(a-1)(Delta G Phi' + (r-b Delta)G' Phi) zeta^j`. This does not by itself
couple a nonzero resonant `Phi` to an infinity transverse coefficient: on an
actual Keller pair every pre-scalar `C_r` is zero, so (11) is only `0=0`.
The bracket row also does not isolate the two residual endpoint diagonals
separately. Their candidate indices are

    N_A = u+ubar-rbar,     N_B = v+vbar-rbar,

and they need not coincide. Any transport theorem must therefore supply
separate isolation for the `A` and `B` residuals, with zero, negative, repeated,
and singular strata retained. Division by `G`, `G'`, or a resultant is not
licensed.

## 6. Rank-zero first-order stratum

There is an exact first-order kernel that survives all lower fixed-column
conditions. Let `A_0=G^a`, `B_0=G^b`, with `b>a>1`, and write the first tail
columns as `U,V`. The first variation has

    Phi = a G^(a-1)V - b G^(b-1)U.

Thus every polynomial `U` admits

    V = (b/a) G^(b-a) U,                            (13)

for which `Phi=0` and the first bracket defect vanishes. This is not yet a
common-root tangent: removal of the tangent contribution requires the extra
divisibility condition

    G^(a-1) | U.                                     (14)

The missing producer must obtain (14), or its two-ended analogue, from the
aggregate carry and plane-descent equations at both endpoints. It does not
follow from first-order bracket transport alone.

## 7. Exact quadratic rank-zero control

The next bracket row sharpens, but does not remove, this gap. In the isolated
two-column truncation

    A=G^a+X^r U,       B=G^b+X^r V,
    V=(b/a)G^(b-a)U,

with `u=a Delta`, `v=b Delta`, direct expansion gives

    [X^(2r)]E
      =(b/a)(b-a)G^(b-a-1)
        (Delta*G*U*U' + (r-a*Delta)*G'*U^2).       (15)

Thus an isolated pre-scalar quadratic row forces

    Delta*G*U' + (r-a*Delta)*G'*U = 0

for nonzero `U`. In the fraction field this integrates to
`U=c*G^(a-r/Delta)`, subject to the retained proper-power and polynomial
strata. It yields tangent divisibility only if the resulting exponent is at
least `a-1`; that inequality is an additional order hypothesis, not a
consequence of rank-zero transport.

There is also an exact formal hostile control. Set `r=a*Delta` and take
`U=1`, `V=(b/a)G^(b-a)`. Then (15) vanishes and the full two-column hatted
bracket is identically zero, while `G^(a-1)` does not divide `U` for
nonconstant `G` and `a>1`. This is not a Keller pair: its scalar bracket is
zero. It records that even the isolated quadratic bracket equations alone do
not supply (14); aggregate carry, nonzero scalar data, and two-ended plane
descent must do the remaining work. Replay: `check_first_nonscalar_hatted_row_controls.py`.

## 8. Genuine Keller rank-zero control

The scalar-zero qualification above is not enough to rescue unrestricted
two-chart transport. The triangular Keller automorphism

    P=X+Y^2,       Q=P^4+Y

has inverse `Y=Q-P^4`, `X=P-(Q-P^4)^2` and `[P,Q]=1`. In the zero chart,
with `(u,v)=(2,8)`,

    A=w^2+X^3,
    B=A^4+X^7 w,
    E=X^10.                                          (16)

At `r=3`, the proper-power core is `G=w`, `a=2`, `b=8`, and the first tail
columns are `U=1`, `V=4w^6`. Hence `Phi=2wV-8w^7U=0`, but
`G^(a-1)=w` does not divide `U`. The quadratic row is the full nonlinear
identity

    [X^6]B=6w^4
      =4w^6[X^6]A + binom(4,2)w^4 U^2.

At infinity, `(ubar,vbar)=(1,4)` gives

    Ainf=1+tau*zeta^2,
    Binf=Ainf^4+tau^4*zeta,
    Einf=-tau^4.

Both endpoint polynomials descend, but the infinity endpoint is constant. This
exact Keller control kills the unrestricted claim that bracket identities and
two-chart polynomiality force common-root tangent divisibility. It does not
settle a theorem requiring two nonconstant proper-power endpoints plus separate
full-jet diagonal identification. Replay: `check_first_nonscalar_hatted_row_controls.py`.
