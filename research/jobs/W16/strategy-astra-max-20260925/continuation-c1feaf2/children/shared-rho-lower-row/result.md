# First lower exact-J row after the common leading factor

25 September 2026. Conditional analysis for one unchanged source pair in the
reviewed common linear frame. The beta-free quotient of the two first-lower
membership rows gives no new cross-prime restriction beyond a single-chart
degree inequality, which is already implied by the top row and the exact-J
recurrence. The individual beta-bearing rows remain open as a stacked system.

## Scope and statement

Let `I` be the finite set of actual missing primes of one hypothetical pair
`P,Q in C[x,y]` with `J_(x,y)(P,Q)=kappa in C*`, in the reviewed common
source frame. Assume `|I|>=2` and every admitted chart uses the same source
polynomials, with

```text
x=w_i^m_i,  c_i=w_i^n_i*y+beta_i(w_i),
n_i=m_i+e_i,  m_i,e_i>=1,  beta_i in w_i*C[w_i].
```

Write `p=deg_y(P)>0`, `q=deg_y(Q)>0`, and

```text
P=a(x)y^p+b(x)y^(p-1)+...,   Q=c(x)y^q+d(x)y^(q-1)+...,
g=gcd(p,q),  p=g*h,  q=g*k,  gcd(h,k)=1,
a=alpha*rho^h,  c=gamma*rho^k,
alpha,gamma in C*,  0!=rho in C[x].
```

The last line is the reviewed leading-coefficient consequence of the source
Jacobian. Put
`phi=b/(p*a)-d/(q*c) in C(x)` and `r=deg_x(rho)`. For every `i`, the
complete `c_i^(p-1)` and `c_i^(q-1)` membership rows on these same `b,d` are

```text
R_P,i = w_i^n_i*b(w_i^m_i)-p*beta_i(w_i)*a(w_i^m_i),   deg R_P,i <= n_i*p,
R_Q,i = w_i^n_i*d(w_i^m_i)-q*beta_i(w_i)*c(w_i^m_i),   deg R_Q,i <= n_i*q.
```

For `p+q>2`, the coefficient of `y^(p+q-2)` in the exact source Jacobian
is

```text
E = q*c*b' - p*a*d' + (q-1)*d*a' - (p-1)*b*c' = 0.
```

Using `q*a'/a=p*c'/c`, direct substitution gives

```text
E = p*q*a*c * (phi' + (rho'/(g*rho))*phi),
(rho*phi^g)' = 0,  hence  rho*phi^g = lambda in C.
```

This is the rational first integral. If `lambda=0`, then `phi=0`. If
`lambda!=0`, every root multiplicity of `rho` is divisible by `g`, so
`rho=delta*tau^g` for `delta in C*`, `tau in C[x]`, and `phi=epsilon/tau`
for a constant `epsilon`. In particular, if `rho` is constant then `phi` is
constant; if `rho` is not a `g`th power up to a scalar then necessarily
`phi=0`.

The sole excluded degree profile from the homogeneous recurrence is
`p=q=1`. There `E` is the constant coefficient of the Jacobian, so
`E=kappa`, not zero. Since `a=alpha*rho` and `c=gamma*rho`, its correct
inhomogeneous equation is

```text
(rho*phi)' = kappa/(alpha*gamma*rho).
```

It must not be treated as the homogeneous first integral above. This profile
is nevertheless impossible under the stated chart rows: set
`N=gamma*b-alpha*d in C[x]`. Then `rho*N'=kappa`, which forces `rho` to be
constant and `N` to have degree one. But (1) specializes to
`deg_inf(phi)<=-deg(rho)=0`, while
`phi=N/(alpha*gamma*rho)` has degree one. Thus any admitted pair in this
scope has `p+q>2`.

## What stacking the lower rows does

Set `A_i=a(w_i^m_i)` and `C_i=c(w_i^m_i)`. The two full rows satisfy the
exact identity

```text
R_P,i/(p*A_i) - R_Q,i/(q*C_i) = w_i^n_i*phi(w_i^m_i).
```

Thus `beta_i` cancels, including its residue class `n_i mod m_i`. Define
`deg_inf` of a nonzero rational function as numerator degree minus denominator
degree, and `deg_inf(0)=-infinity`. The row ceilings imply

```text
n_i + m_i*deg_inf(phi)
  <= max(n_i*p-m_i*h*r, n_i*q-m_i*k*r)
   = max(h,k)*(n_i*g-m_i*r).                    (1)
```

The top rows already give `m_i*r<=n_i*g`. If `phi=0`, (1) is vacuous. If
`phi!=0`, the first integral gives `deg_inf(phi)=-r/g`, so (1) reduces to

```text
T_i <= g*max(h,k)*T_i,  T_i=n_i-m_i*r/g >= 0.
```

For `p+q>2`, `g*max(h,k)>=2`; this holds, including the boundary case
`T_i=0`. Hence the beta-free inequality from each stacked pair of rows is
already forced by the top row and the single-chart exact-J recurrence. It
does not become stronger when imposed at a second actual prime. The same
source `phi` appears at every prime, but this particular quotient supplies
no additional cross-prime restriction.

There are still residue conditions in the individual rows. Writing
`beta_i=sum_(s mod m_i) beta_(i,s)`, a nonzero component with
`s != n_i mod m_i` cannot cancel against the first term. It therefore obeys
the already-known bounds

```text
deg(beta_(i,s))+m_i*h*r <= n_i*p,
deg(beta_(i,s))+m_i*k*r <= n_i*q.
```

In the `n_i mod m_i` class, the complete combinations with `b` and `d` must
meet their row ceilings. Those beta-bearing constraints may still couple the
same `b,d` across actual primes; this calculation does not eliminate them
or prove that they are redundant.

The leading-degree exceptions are covered as follows. `rho` is nonzero by
definition; `r=0` is the constant-`rho` case above. Zero `b`, zero `d`,
`phi=0`, or cancellation of their leading terms uses the convention
`deg_inf(0)=-infinity` and only weakens (1); no division by `b` or `d` was
made. If an entire lower row vanishes, its ceiling is automatic. The
homogeneous formula applies also when `p=1<q` or `q=1<p`; only `p=q=1`
places the coefficient at the constant Jacobian degree.

## Hostile control for the weak checkpoint

For any two synthetic chart labels with `m_i,e_i>=1`, let `n_i=m_i+e_i`,
`beta_i=w_i`, and take

```text
P=y,  Q=y^2+x^2.
```

Here `p=1,q=2,g=h=1,k=2,rho=1`, and `b=d=phi=0`. Both top rows pass. The
first-lower rows are `R_P,i=-w_i` and `R_Q,i=-2*w_i`, whose degrees are at
most `n_i*p` and `n_i*q`; both high exact-J coefficients vanish. Yet
`J_(x,y)(P,Q)=-2*x` is not constant. This control satisfies the proposed
truncated coefficient/row hypotheses only. The labels are not asserted to
be actual missing-prime charts, the full membership system is not asserted,
and this is not a Keller counterexample.

## Scoped no-go, falsifier, and first gap

**Scoped no-go.** For every one source pair and every admitted family with
`|I|>=2`, `p+q>2`, and all stated top and first-lower row conditions, the
beta-free combination is exactly `w_i^n_i*phi(w_i^m_i)`. Its only degree
consequence is (1), which follows from each chart's top bound and the
homogeneous source recurrence. No beta-dependent equation is obtained by
this subtraction. This does not assert that the individual stacked rows
carry no further information.

**Falsifier.** A source-side instance in this exact scope for which the
displayed normalized row identity fails, or for which all row ceilings and
top bounds hold but (1) fails, would refute this result. A claimed stronger
no-go would also be refuted by an exact derivation from the individual
`n_i mod m_i` rows of a beta-dependent condition on the common `b,d` not
implied by the listed per-chart ceilings.

**First gap.** The common coefficient arrays must still satisfy every
beta-bearing `n_i mod m_i` row and every lower exact-J coefficient. No
argument here proves those systems inconsistent, or extracts a new
cross-prime relation from them. In particular, the result neither constructs
nor excludes an actual Keller pair and does not promote W16.

## Adjacent conditional target-shear suffix

The top-row/degree-zero part of the legal target-shear reduction does extend
to arbitrary actual chart exponents `m_i>=1`. Let `A_i` be the subring of
literal source polynomials admitted by chart `i`. The exact source-membership
predicate gives `A_i intersect C[x]=C`, and each top row gives
`m_i*deg(a_p)<=n_i*p` for the same literal source coefficient array. A
determinant-one target shear such as
`Q <- Q-(gamma/alpha^k)*P^k` when `h=1` preserves every chart image ring and
the source Jacobian; the symmetric shear applies when `k=1`. If a sheared
output had `y`-degree zero, its membership would make it constant and force
the Jacobian to vanish. Since `p+q` strictly decreases and both degrees
remain positive, this conditional reduction terminates in a coprime
nondividing degree profile. It uses neither a cover-field identification nor
a cover Jacobian. The terminal profile is not excluded here.
