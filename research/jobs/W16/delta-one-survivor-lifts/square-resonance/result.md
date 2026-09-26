# Square-resonance lift: exact next equations and residual

25 September 2026. **NARROWED; full nonzero-J system undecided.** This packet
keeps the selected `q_chart=1,n=3,beta=s` carrier and one unchanged pair. It
restricts the source exponent to `d>=3`, as requested. It does not identify a
full pair or exclude the profile.

## Frontier and conditional source adapter

The carrier hypotheses and the full finite system are those of the reviewed
`strict-membership` result: `P,Q in I=C[t,st,s^2*t,c]`, `c=s^3*t+s`,
`J(P,Q)=kappa in C*`,

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
 p=dh, q=dk, gcd(h,k)=1, h,k>=2, deg_s(r)<=3d,
 L=hk-h-k, w=dL+2, D=d(h+k)-2.
```

For the square ODE branch write `r=eta^d` up to a nonzero scalar, and let
`e=deg(eta) in {0,2,3}`. The root polynomial called `rho` in the prior
Moskowicz adapter is then `r`, of degree `R=de`; its theorem index is
`g=gcd(d,R)=d` (including `gcd(d,0)=d`). The adapter recorded in
`continuation-c1feaf2/children/quadratic-source-scope/result.md` gives:

- if `e=2` or `3` and `d=1` or `2`, the matched normalized slopes satisfy
  Theorem 2.6 and `g in {1,2}`;
- if `e=0` and `d=1` or `2`, Theorem 2.6's positive leading-coefficient-degree
  hypothesis fails, but choose a prime `ell` larger than all `s`-degrees of
  the coefficients and use the source shear `t -> t+s^ell`. Theorem 1.1 then
  applies to total-degree gcd `ell*d`, prime or twice-prime.

This is an imported **conditional adapter**, not a result proved here. Its
source-pair, exact leading-form, and same-source hypotheses must hold, and its
independent review is pending. No degree-1/2 coefficient work is repeated.
The adapter's exact source calculation is as follows. In Moskowicz's notation,
for leading coefficients `alpha*eta^(dh)` and `beta*eta^(dk)`, put
`R=deg_s(r)=d*e` and `g=gcd(d,R)=d` (with `gcd(d,0)=d`). Then

```text
u=deg_s(lc_t(P))=h*R,       v=deg_s(lc_t(Q))=k*R,
A_P=gcd(dh,hR)=h*g,         A_Q=gcd(dk,kR)=k*g,
deg_t(P)/A_P=deg_t(Q)/A_Q=d/g,
u/A_P=v/A_Q=R/g.
```

For `e=2,3`, the positive-degree and matched-slope hypotheses of Theorem 2.6
hold, and `g=d=1,2` is an allowed index. For `e=0`, the matched theorem's
positive-degree hypothesis is absent; the prime shear argument above instead
gives `gcd(deg(P),deg(Q))=ell*d`, to which Theorem 1.1 applies for `d=1,2`.
This is a source-coordinate theorem adapter: it assumes the actual same source
pair with the displayed exact leading forms; it does not transfer from a chart
field or prove chart admission. For `d>=3`, `g=d>=3`, so this adapter does not
decide the cases below.

## Full same-pair finite system

Use zero-padded arrays

```text
P=t^p*A(s,z), A=sum_(i=0)^p A_i(s)z^i,
Q=t^q*B(s,z), B=sum_(i=0)^q B_i(s)z^i,
W=Q^h-lambda*P^k=t^w*G(s,z), G=sum_(j=0)^w G_j(s)z^j,
z=t^(-1).
```

The full common-power identity is

```text
B^h-lambda*A^k=z^D*G.                                  (R)
```

Thus every coefficient through degree `dhk` is fixed: rows below `D` vanish,
rows `D,...,dhk` equal `G_(m-D)`, and coefficients above `dhk` vanish. The
full Jacobian identity and every one of its finite coefficient rows are

```text
A_s*(w*G-z*G_z)-(p*A-z*A_z)*G_s=h*kappa*z*B^(h-1),       (J)
E_m=sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
    =h*kappa*[z^(m-1)]B^(h-1),                            (J_m)
```

for all `m>=0`, with zero coefficients outside the displayed finite arrays.
Literal membership for the same P and Q is the complete family

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
              *u^(2*ell+j)*a_ell(1/u) in C[u], 0<=j<=p,
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
              *u^(2*ell+j)*b_ell(1/u) in C[u], 0<=j<=q,
```

where `P=sum a_ell(s)t^ell`, `Q=sum b_ell(s)t^ell`. These rows are
equivalent to membership in the selected intersection ring; `W` membership
follows because `I` is a ring. Equations below are additional named rows of
this full system, not a replacement for it.

## Exact normal form surviving the ODE and first rows

Rescale the leading constants in the standard way and write

```text
A_0=alpha*eta^p,  B_0=beta*eta^q,  G_0=gamma*eta^w,
 lambda=beta^h/alpha^k,  r=eta^d,
```

where `gamma!=0` and `eta` here is the polynomial root (not the ODE profile).
The three ODE profiles are `S_ode=sigma`,
`sigma*(s-a)^4`, and `sigma*(s-a)^6`, equivalently `eta` constant,
`eta=b*(s-a)^2`, and `eta=b*(s-a)^3`. The reviewed forced equation
`2*S_ode*Z'+S_ode'*Z=nu`, `nu!=0`, has the following complete rational
solutions in this square branch:

```text
S_ode=c:                 Z_C = nu*s/(2*c) + C;
S_ode=c*(s-a)^4:         Z_C = -nu/(2*c*(s-a)^3) + C/(s-a)^2;
S_ode=c*(s-a)^6:         Z_C = -nu/(4*c*(s-a)^5) + C/(s-a)^3.
```

Here `C in C` is the homogeneous resonance constant. The corresponding
polynomial root `eta` has degree 0, 2, or 3, with `r=eta^d`; scalar factors
are absorbed in `c`. For the same arrays, set
`H=A_1/A_0`. The `z^1` row of the common-power identity and the first
Jacobian row give exactly

```text
B_1=(k/h)*B_0*H,
G_1=G_0*(Z_C+(w/p)*H).
```

Thus the ODE plus the first power/Jacobian rows leave the explicit first-array
normal form

```text
A_1=A_0*H,  B_1=(k/h)*B_0*H,
G_1=G_0*(Z_C+(w/p)*H),
```

with `H` rational and these three coefficients polynomial. The first
membership rows are still exact constraints, not presumed automatic. With

```text
U_P=s^2*A_1-p*A_0, U_Q=s^2*B_1-q*B_0,
U_W=s^2*G_1-w*G_0,
```
they require `deg(U_P)<=3p-1`, `deg(U_Q)<=3q-1`,
`deg(U_W)<=3w-1`, and their shared compatibility is

```text
A_0*U_W-(w/p)*G_0*U_P = s^2*A_0*G_0*Z_C.       (M1)
```
The full `H^P_j,H^Q_j` rows for `0<=j<=p,q` remain imposed on this same pair.
No conclusion that any particular `C` survives *all* those rows is drawn.
In particular the zero-J realization of arbitrary homogeneous constants is
not a nonzero-J lift.

## First equations not consumed by the ODE normal form

Since `D=d(h+k)-2>=10` for `d>=3,h,k>=2`, the `z^2` coefficient of (R)
is still in its vanishing range. It is the first new common-power equation:

```text
h*B_0^(h-1)*B_2 + binom(h,2)*B_0^(h-2)*B_1^2
 - lambda*(k*A_0^(k-1)*A_2 + binom(k,2)*A_0^(k-2)*A_1^2) = 0.   (R2)
```

The next Jacobian coefficient, which must use the same `A_2,B_2,G_2`, is

```text
w*A_0'*G_2 - p*A_0*G_2'
 +(w-1)*A_1'*G_1 -(p-1)*A_1*G_1'
 +(w-2)*A_2'*G_0 -(p-2)*A_2*G_0'
 = h*(h-1)*kappa*B_0^(h-2)*B_1.                    (J2)
```

The first membership rows not used in (M1) are also already active. For
example, the exact `j=p-2` row of P membership is the condition that

```text
u^(3p-6)*A_2(1/u) -(p-1)*u^(3p-4)*A_1(1/u)
       + binom(p,2)*u^(3p-2)*A_0(1/u)
```
be a polynomial in `u`; the `j=q-2` row for Q is the identical formula with
`p,A_i` replaced by `q,B_i`. All later membership rows remain required.
These equations name the first uneliminated bridge; no finite prefix is
promoted to a full-array solution.

For reference, the true high-end Jacobian row is also retained. With
`N=p+w-1=q(h-1)+1`, the coefficient `J_N` reduces to

```text
A_p'*G_(w-1) - A_(p-1)*G_w' = h*kappa*B_q^(h-1),
```
while the top power row fixes
`B_q^h-lambda*A_p^k=G_w`. The ODE/first-row normal form does not determine
these bottom-source coefficients. These are genuine end-of-array conditions,
not extrapolations from `J2`.

## Outcome and exact gap

**Mode:** FALSIFY/REPAIR. **Result:** a precise surviving ODE/first-row normal
form, followed by the first unresolved coupled equations `(R2),(J2)` and the
first additional membership rows; full resonance survival is unresolved.

The task's requested all-degree obstruction or exact nonzero-`kappa`
full-array control was not obtained. In particular, this packet makes no
claim that a selected value of `C` survives all `R/J/H` rows, and no claim
that the displayed conditions are sufficient for a pair. The first gap is
whether `(R2),(J2)`, the remaining same-pair rows, and the actual end equations
force `kappa=0` or restrict `C` to an impossible set. The zero-J family and
the arbitrary-jet hostile control do not answer this question; the latter has
a nonconstant full determinant and only falsifies fixed-prefix extrapolation.

As a bounded indexing check, direct exact differentiation of a sample finite
polynomial array agreed with `J_0,J_1,J_2` and the endpoint row, and direct
binomial expansion agreed with `R2`. This checks only the displayed row
formulas, not existence or exclusion for any `d,h,k`.

## Frozen inputs

Base checkout: `b64656298e6c03aa1b47fb0bba86a9c7caa3f68d`.
The exact input file hashes, source patch digest, candidate digest, and local
scope are in `freeze.json`. The reused strict-system and ODE artifacts retain
their independent reviews and stated scope. The imported Moskowicz adapter is
unreviewed and remains conditional.

No canonical queue/graph, `PLAN.md`, status, or promotion file was edited.
No commit or push was made.
