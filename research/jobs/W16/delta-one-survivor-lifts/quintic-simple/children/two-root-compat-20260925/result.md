# Two-root compatibility for the nonsquare quintic-simple survivor

25 September 2026. **Exact first-row narrowing; no full-array verdict.** This
child works with `S_ode=sigma*(s-a)^5*(s-b)`, `a!=b`, in the selected
`q_chart=1,n=3,beta=s` carrier. It keeps the source-relevant even `d>=4`,
coprime `h,k>=2`, one unchanged pair, and the marked chart coordinate `s`.
No translation or rescaling of the membership coordinate is made.

## Root data and forced correction

Put `x=s-a`, `delta=b-a`, and `y=x-delta`; these are only polynomial
factor notations. The reviewed nonsquare profile yields

```text
rho=x^5*y,  r=rho^(d/2),  p=dh, q=dk, L=hk-h-k, w=dL+2,
A0=alpha*rho^(p/2), B0=beta*rho^(q/2), G0=gamma*rho^(w/2),
alpha*beta*gamma != 0.
```

The forced ODE is `2*S*Z'+S'*Z=eta`, with `eta!=0` and
`S=sigma*rho`. Direct substitution gives its unique rational solution

```text
Z = eta*(2*x+delta)/(3*sigma*delta^2*x^4).
```

At the multiplicity-five root, its Laurent principal term is
`eta/(3*sigma*delta)*x^(-4)`. At the simple root, it is regular and
`Z(b)=eta/(sigma*delta^5)`, also forced directly by `S'(b)Z(b)=eta`.
At infinity, `Z=2*eta/(3*sigma*delta^2)*s^(-3)+O(s^(-4))`.
Thus the second root is not an optional generic point: it carries a nonzero
finite forced value, while the pole occurs only at `a`.

## First power row and polynomiality at both roots

The exact `z^1` power row for this same pair is

```text
B1 = (k*beta/(h*alpha))*r^(k-h)*A1.
```

The first Jacobian row fixes `G1/G0-(w/p)*A1/A0=Z`, hence

```text
G1 = (w*gamma/(p*alpha))*rho^((w-p)/2)*A1 + gamma*rho^(w/2)*Z.
```

The second summand is polynomial: its orders at `(a,b)` are
`(5w/2-4,w/2)`, nonnegative in this range. If `w<p`, the first summand
can be polynomial only if `A1` has orders at least
`(5(p-w)/2,(p-w)/2)` at `(a,b)`. The pole at `a` and regular nonzero value
at `b` do not cancel this denominator: the second summand is already
polynomial. Independently, if `k<h`, polynomiality of `B1` requires orders
at least `(5d(h-k)/2,d(h-k)/2)` for `A1`. Combining both necessary
conditions gives

```text
x^u*y^v divides A1,
u=max(5*(p-w)_+/2, 5*d*(h-k)_+/2),
v=max(  (p-w)_+/2,   d*(h-k)_+/2),
where z_+=max(z,0).
```

These are separate root valuations in the unchanged polynomial coordinate;
they do not identify `a` or `b` with the marked membership point `s=0`.

For even `d>=4`, `w<p` iff `L<h`, equivalently `(h-1)k<2h`. Under
coprimality this is `k=2` with odd `h>=3`, or `(h,k)=(2,3)`. In the
former family the combined order is `(u,v)=(5d(h-2)/2,d(h-2)/2)` for
odd `h>=5`, and `(5(d-1),d-1)` for `h=3`. For `(2,3)` it is
`(5(d-2)/2,(d-2)/2)`. When `w>=p`, the displayed general max formula still
records the possible `R1` divisibility if `k<h`.

## Infinity and full constraints retained

The top two literal membership rows still require

```text
UP=s^2*A1-p*A0,  deg(UP)<=3p-1,
UQ=s^2*B1-q*B0,  deg(UQ)<=3q-1,
UW=s^2*G1-w*G0,  deg(UW)<=3w-1,
A0*UW-(w/p)*G0*UP=s^2*A0*G0*Z.
```

In particular, the first three bounds force the leading terms
`A1=p*alpha*s^(3p-2)+...`, `B1=q*beta*s^(3q-2)+...`,
`G1=w*gamma*s^(3w-2)+...`, since `deg(A0,B0,G0)=(3p,3q,3w)`.
The `R1` leading coefficient agrees with the forced `B1` term. The
correction has `Z=O(s^-3)`, so it contributes only degree `3w-1` to
`UW`; this is within, and can reach, its exact bound. The two-root divisor
above has degree at most `3p-2`: its two candidate total orders are
`3(p-w)` when `w<p`, and `3d(h-k)` when `k<h`, each strictly below
`3p-2`. Thus this first-row test finds no conflict between root polynomiality
and the necessary infinity degree/leading-term constraints.

These checks do **not** solve the polynomial equation for `UP,UQ,UW`, nor
certify all membership rows. The complete finite same-pair constraints remain
in force. With `A=sum_(i=0)^p A_i*z^i`, `B=sum_(i=0)^q B_i*z^i`,
`G=sum_(j=0)^w G_j*z^j`, these are

```text
B^h-lambda*A^k=z^D*G,  D=d(h+k)-2,
E_m := sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
       = h*kappa*[z^(m-1)]B^(h-1), for every m>=0.
```

For the literal carrier membership, write
`P=sum_(ell=0)^p a_ell(s)t^ell`, `Q=sum_(ell=0)^q b_ell(s)t^ell`;
every row remains imposed:

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)*u^(2*ell+j)*a_ell(1/u),
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)*u^(2*ell+j)*b_ell(1/u),
H^P_j,H^Q_j in C[u],  0<=j<=p,q respectively.
```

`G` remains derived from this same `A,B`; bottom ordinary-`t` coefficients
remain included. The first-row construction above is not claimed to satisfy
these remaining equations.

## Disposition

The correction has been checked at both roots and at infinity, yielding the
explicit two-root divisibility of `A1` above. In fact the first-row subsystem
is compatible: let `m=u+v` and choose
`A1=p*alpha*x^u*y^v*s^(3p-2-m)`. The exponent is nonnegative by the degree
bound above. This has the leading coefficient required by `UP`; `R1` gives
polynomial `B1` with leading term `q*beta*s^(3q-2)`; and the forced formula
gives polynomial `G1` with leading term `w*gamma*s^(3w-2)`. Consequently all
three top membership bounds hold, and their compatibility equation follows
identically from the definition of `Z`. This is only an assignment through
the first power and Jacobian rows and the top membership rows. No uniform
exclusion or all-row compatible nonzero-`kappa` array follows. The first
unsolved bridge is extension through `R2`, higher Jacobian rows, all remaining
literal membership rows, and the bottom coefficients of the same finite
arrays. This is only a polynomial coefficient narrowing in the selected
carrier, not chart admission or a source-level theorem. No parent state,
graph, queue, or `PLAN.md` was edited.

## Reproducibility

The ODE solution, root valuations, and degree comparisons are exact symbolic
identities displayed above; no numerical computation or root normalization
is used. The adjacent `freeze.json` records the base commit and input hashes.
