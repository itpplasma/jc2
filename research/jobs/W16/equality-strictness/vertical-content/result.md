# W16 strict Wronskian: content and vertical-fibre criterion

## Disposition

**Exact content formula and specialization criterion.** Above the strengthened
floor, the content in `C[s]` of the strict Wronskian factor is squarefree and
its roots are exactly the source fibres on which precisely one output vanishes
identically. Every such fibre has an affine restriction for the other output,
and the derivative of the Wronskian factor is forced to be a single monomial.
The both-zero and both-nonzero specializations are excluded using the full
constant-J equation, including every nonzero root in the special fibre.

This does not eliminate the one-output-zero fibres. Their compatibility with
the complete source membership rows and remaining coefficients is the first
gap.

## Setup and exact identities

Work over `C` with one fixed pair `P,Q in C[s,t]`, `J_(s,t)(P,Q)=kappa in
C*`, and the key-form hypotheses

```text
p=deg_t(P)=d*h, q=deg_t(Q)=d*k,
d>=1, h,k>=2, gcd(h,k)=1,
[t^p]P=alpha*r^h, [t^q]Q=beta*r^k,
alpha,beta in C*, r in C[s] nonzero.
```

For the W16 use, also retain the selected `q_chart=1,n=3` chart with
`beta_chart(s)=s`
coefficient scope and `P,Q in I=C[t,st,s^2*t,c]`, where
`c=s^3*t+s`. The argument below needs only the displayed source-polynomial
and exact-J hypotheses, so membership can only strengthen its conclusions;
it supplies no chart admission.

Put `L=hk-h-k`, `N=p+q-1=d(h+k)-1`,
`lambda=beta^h/alpha^k`, and `W=Q^h-lambda*P^k`. Here
`L=(h-1)*(k-1)-1>=1`. Also `W` cannot be zero: coprime `h,k` and unique
factorization would make `P,Q` constant multiples of powers of one
polynomial, forcing `J(P,Q)=0`. Write `w=deg_t(W)` and
`gamma=[t^w]W`, a nonzero polynomial in `C[s]`. Assume the strict branch above
the reviewed floor, `w>=d*L+2`. Top cancellation gives `w<d*h*k`.

```text
D=d*h*k-w>=1,        epsilon=N-D=w-d*L-1 >= 1,
P=t^p*A(s,z),       Q=t^q*B(s,z),       W=t^w*G(s,z),  z=t^(-1).
```

Then `A,B,G in C[s,z]`, `A(s,0)=alpha*r^h`, `B(s,0)=beta*r^k`,
`G(s,0)=gamma`, and the untruncated power identity is

```text
B^h-lambda*A^k=z^D*G.                                      (1)
```

The full exact constant-J equation is `E=kappa*z^N`, where

```text
E=A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s.                         (2)
```

If `A=sum_(i=0)^p a_i(s)z^i` and `B=sum_(j=0)^q b_j(s)z^j`, equation (2)
means every coefficient row

```text
sum_(i+j=n) ((q-j)*a_i'*b_j-(p-i)*a_i*b_j') = kappa*[n=N],
                                      0<=n<=p+q=N+1.
```

The last row is identically zero; no lower row is suppressed.

## Wronskian content

Define

```text
Omega=k*A_z*B-h*A*B_z.
```

For `X=B^h/(lambda*A^k)`, equation (1) gives
`X=1+z^D*G/(lambda*A^k)`. Thus `Omega/(A*B)=-(log X)_z` in
`C(s)[[z]]`: `Omega` has order at least `D-1`, with first coefficient

```text
xi_0=-D*A(s,0)*B(s,0)*gamma/(lambda*A(s,0)^k)
    =-D*alpha*gamma/(beta^(h-1)*r^L).
```

The degree-`N` coefficient of `Omega` is zero because `k*p=h*q`, so
`deg_z(Omega)<=N-1`. It follows coefficientwise that

```text
Omega=z^(D-1)*Xi(s,z),  Xi in C[s,z],  deg_z(Xi)<=N-D=epsilon,
Xi(s,0)=xi_0 != 0.                                        (3)
```

In particular, polynomiality of `xi_0` gives `r^L | gamma`.

The exact identity `J(P,W)=h*kappa*Q^(h-1)` has a zero coefficient at
`t^(p+w-1)`, since `p+w-1-q*(h-1)=epsilon>0`. Its leading coefficient is
`w*(alpha*r^h)'*gamma-p*alpha*r^h*gamma'=0`; hence

```text
gamma^d = C*r^w,       xi_0^d=C_0*r^(epsilon+1),
C,C_0 in C*.                                               (4)
```

For a root `s0` of `r` of multiplicity `m`,
`ord_(s0)(xi_0)=m*(epsilon+1)/d` is an integer. This holds at every root
of `r`, whether or not it is a content root.

Let `chi(s)` be the monic gcd in `C[s]` of all coefficients of `Xi` as a
polynomial in `z`. Equation (4) already shows that every root of `chi` is a
root of `r`.

## Specialization at a content root

Fix `s0` with `chi(s0)=0`, and put `A0(z)=A(s0,z)`, `B0(z)=B(s0,z)`.
Then `Xi(s0,z)=Omega(s0,z)=0`, so

```text
k*(A0)_z*B0-h*A0*(B0)_z=0.                                (5)
```

All four output cases are as follows.

**Both outputs vanish identically.** If `A0=B0=0`, then both `P` and `Q`
vanish on `s=s0`; their source Jacobian vanishes there, contradicting
`kappa!=0`.

**Both outputs are nonzero.** Equation (5) makes `A0^k/B0^h` constant.
Unique factorization and `gcd(h,k)=1` give
`A0=a*R^h`, `B0=b*R^k`, for `a,b in C*`, `R in C[z]`, and `deg(R)<=d`.
Because `s0` is a root of `r`, `A0(0)=B0(0)=0`, so `R(0)=0`. Every
nonzero root `rho` of `R` is unmarked by the special point `z=0`; at it,
`A0=(A0)_z=B0=(B0)_z=0`. Equation (2) would give
`kappa*rho^N=E(s0,rho)=0`, impossible. Thus all roots of `R` are at zero,
so `R=c*z^m` with `1<=m<=d`. The specialized source outputs are
`P(s0,t)=a*c^h*t^(h*(d-m))` and
`Q(s0,t)=b*c^k*t^(k*(d-m))`. If `m=d` both are constant; otherwise both
exponents are at least two. In either case their `t` derivatives vanish at
`t=0`, contradicting the same exact Jacobian. This handles all roots of
`R`, including the unmarked nonzero ones; monomiality is a conclusion of
the specialization argument, not an assumption.

**Exactly one output vanishes.** Suppose first `A0=0`, `B0!=0`. From
`J(P,Q)=kappa` on this fibre, `P_s(s0,t)*Q_t(s0,t)=kappa`; both factors
are nonzero constants. Write
`Q(s0,t)=c*t+e`, `P_s(s0,t)=kappa/c`, with `c!=0`. Direct substitution
and differentiation give

```text
B0=z^(q-1)*(c+e*z),
G(s0,z)=z^(w-h)*(c+e*z)^h,
Xi_s(s0,z)=h*kappa*z^epsilon.                              (6)
```

Indeed, `Omega_s(s0,z)=k*(A_s)_z*B0-h*A_s*(B0)_z`; substitution makes this
`kappa*z^(N-1)/c * (k*p*(c+e*z)-h*((q-1)*c+q*e*z))`
`=h*kappa*z^(N-1)` since `k*p=h*q`. Dividing by `z^(D-1)` gives (6).

The power identity requires `w>=h`; equation (4) gives `gamma(s0)=0`, so
in fact `w>h`. The symmetric case `B0=0`, `A0!=0` has

```text
A0=z^(p-1)*(c+e*z),
G(s0,z)=-lambda*z^(w-k)*(c+e*z)^k,
Xi_s(s0,z)=k*kappa*z^epsilon,
w>k.                                                        (7)
```

Here `Omega_s(s0,z)=k*(A0)_z*B_s-h*A0*(B_s)_z`; using
`B_s=-kappa*z^q/c` gives `kappa*z^(N-1)/c *`
`(-k*((p-1)*c+p*e*z)+h*q*(c+e*z))=k*kappa*z^(N-1)`, again by
`k*p=h*q`.

Since `epsilon>=1`, (6) or (7) makes `s0` a simple root of `chi` and
forces `ord_(s0)(xi_0)>=2`; hence
`m*(epsilon+1)/d>=2` for the multiplicity `m` of this root in `r`.
Moreover, all coefficients of `Xi` except its `z^epsilon` coefficient
vanish to order at least two at `s0`; that coefficient has derivative
`h*kappa` or `k*kappa` respectively.

## Content formula and first gap

Conversely, if `P(s0,t)` or `Q(s0,t)` vanishes identically, then
`Omega(s0,z)=0`, so `s0` is a root of `chi`. The four-case analysis proves
that every root of `chi` is exactly one such vertical zero-output fibre.
Every such root is simple. Therefore the content is exactly

```text
chi(s) = product_(s0 in V) (s-s0),
V={s0 in C : P(s0,t) identically 0 or Q(s0,t) identically 0},
```

with the empty product equal to `1`. Under the exact-J premise the two
outputs cannot both vanish on one fibre. Equations (4), (6), and (7) further
show that `V` is a subset of the roots of `r`; each root in `V` is simple in
the content and has multiplicity `m` in `r` satisfying
`d | m*(epsilon+1)` and `m*(epsilon+1)>=2d`.

Thus the content is a unit if and only if neither output has a vertical zero
fibre. The remaining gap is to exclude or construct such a fibre for an
exact pair. The next discriminator is the full same-pair system with, for
example, `P(s0,t)=0`, `Q(s0,t)=c*t+e`, and `P_s(s0,t)=kappa/c` (or its
symmetric form), while retaining the convolution in (1), every row of (2),
and, in the selected chart, every literal `I`-membership row. This result
does not infer that the content is a unit, does not eliminate strict degree,
and does not supply chart admission, `q_chart>1` transfer, literal target
integrality, W16, or JC2.
