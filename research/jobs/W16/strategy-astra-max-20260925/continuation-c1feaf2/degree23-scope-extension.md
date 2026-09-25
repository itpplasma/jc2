# Source degree (2,3) scope extension

25 September 2026. Author-level independent reconstruction for the controller.
Strategy base: `c1feaf2b07555dfc8c2b5c1da993b1c67edcf508`.
This is not an independent review or a promoted theorem. The live low-beta
packet remains under its owner's correction and fresh audit. The controller's
subsequent primary-source audit found this entire source class already covered
by Moskowicz, arXiv:1810.08202v2, Theorem 2.7. The calculation is retained as
a checked algebraic method and correction record; it adds no JC2 scope and
must not become a new live exclusion job.

Let `P,Q in C[s,t]` have exact `t`-degrees 2 and 3 and suppose
`J_(s,t)(P,Q)=kappa in C*`. Their leading coefficients are
`alpha*r^2,delta*r^3` for a polynomial `r!=0`, by the highest Jacobian row.
Rescale outputs, retaining a nonzero constant Jacobian, and write

```
P=r^2*t^2+b*t+c,
Q=r^3*t^3+e*t^2+f*t+g.
```

Every coefficient here is in `C[s]`. No chart or degree bound on `r` is
used below. The `t^3` row yields `e=3*r*b/2+E*r^2`. The legal target
shear `Q <- Q-E*P` lets us set `e=3*r*b/2`.
The next rows and their rational first integrals are

```
t^2: 2*r*r'*f-2*r^2*f'+3*(r*b*b'-r'*b^2)/2+3*r^3*c'=0,
v=b/r,        f/r=3*v^2/8+3*c/2+C2,
t^1: b'*f-b*f'+3*r*b*c'-2*r^2*g'=0,
2*g'=W',     W=-v^3/8+(3*c/2+C2)*v,
t^0: c'*f-b*g'=kappa.
```

Assume `r` has a root `sigma` of multiplicity `ell>0`. If
`b(sigma)!=0`, the `-3*r'*b^2/2` term in the `t^2` row has order
`ell-1`, smaller than every other term, a contradiction. Thus
`b(sigma)=0`, and `t^0` forces `f(sigma)!=0` and `c'(sigma)!=0`.
If `b` is identically zero, `2*r*r'*f` has uncancelled lowest order
`2*ell-1`; this also contradicts `t^2`.

Otherwise write `z=s-sigma`, `r=R*z^ell+...`, `b=B*z^m+...`, and
`f=F+...`, where `R,B,F!=0` and `m>=1`. The first two terms in `t^2`
have nonzero initial term `2*ell*R^2*F*z^(2*ell-1)`. The grouped `b`
terms have initial term
`3*(m-ell)*R*B^2*z^(ell+2*m-1)/2` when `m!=ell`.
The last term has order at least `3*ell`. If `m=ell`, the grouped
`b` terms start at order at least `3*ell`, so they cannot cancel the
first term. In every other case cancellation forces `2*m=ell`.
This conclusion holds for every positive multiplicity `ell`.

Consequently `v=b/r` has a pole of order `m`. The polynomial `c` makes
`(3*c/2+C2)*v` have pole order at most `m`, while `-v^3/8` has pole
order exactly `3*m`. Thus `W'` has pole order `3*m+1` in
characteristic zero, contradicting the polynomial `2*g'`. Hence `r`
has no root and is a nonzero constant.

The constant case can also be excluded without chart membership. Make the
polynomial source coordinate change `z=r*t+b/(2*r)`. It has nonzero
constant Jacobian, with explicit polynomial inverse. After subtracting an
appropriate constant multiple of `P` from `Q`, rescale to write

```
P=z^2+C(s),       Q=z^3+F(s)*z+G(s).
```

The exact Jacobian rows give `F'=3*C'/2`, `G'=0`, and
`C'*F=nonzero constant`. Hence `F=3*C/2+C0`. If `C` is constant the
last identity vanishes; otherwise its left side has degree
`2*deg(C)-1>=1`. Both cases are impossible. Thus no polynomial Keller
pair has these exact partial degrees in any polynomial source frame.

The source coordinate change above is used as an explicitly invertible
re-expression of the same polynomial equations. It is not asserted to be
an automorphism stabilizing the literal target ring.

The corrected low-beta membership rows are
`H_1(P)=s^3*b-2*beta*a` and `H_2(Q)=s^3*e-3*beta*d`.
The erroneous factor 3 on their first terms does not change the degree
envelopes used by the existing proofs: those factors are nonzero constants,
the leading rows are unchanged, and `H_0(P)` is unchanged. In particular,
the constant-leading proof still gets `deg(b)<=3`, and its degree-8/7
end rows still give `c_2=lambda*b_3`, `c_1=b_3+lambda*b_2`.
Claims to have displayed the exact full membership system require the
correction and a new freeze; the scope extension above uses none of those
membership rows.

Prior coverage supersedes a new consumer for this degree pair. The redirected
quadratic-source child now audits the exact Moskowicz adapter on the entire
W16 leading profile, including the `(4,6)` strict systems. Any future use of
the pole mechanism needs a source class beyond that prior coverage.
