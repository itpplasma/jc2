# Constant square profile: a uniform exclusion from equilibrium spectra

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer: `W16_INTEGRALITY`. Result: an exact exclusion of the entire
constant ODE branch of this capsule, for every retained `d,h,k` and every
resonance constant. The quartic and sextic branches remain open.

## Claim and exact scope

There are no `P,Q in C[s,t]` satisfying all of

```text
J(P,Q)=P_s Q_t-P_t Q_s=kappa in C*,
p=deg_t P=dh, q=deg_t Q=dk,
d>=3, h,k>=2, gcd(h,k)=1,
lc_t(P)=alpha in C*, lc_t(Q)=beta in C*,
W=Q^h-lambda P^k, lambda=beta^h/alpha^k,
deg_t W=w=d(hk-h-k)+2.
```

In particular no full same-pair R/J/H array exists in the selected ring
`I=C[t,st,s^2t,s+s^3t]` for `S_ode` constant. This proves impossibility in
the larger polynomial ring, so every literal membership condition and both
actual endpoints are retained. No membership hypothesis is replaced by a
finite jet, and no source admission is inferred.

The new step is an equilibrium argument applied to the full polynomial
eigenfunction equations. The reviewed Wronskian compression alone supplied
no exclusion. Its realization in a global polynomial coordinate when its
leading coefficient is constant is the extra feature used here.

## 1. Full power cancellation gives a constant-slope Wronskian

Put `D=p+q-2=kp-w>0` and `gamma(s)=lc_t(W)`. The full chain identity is

```text
J(P,W)=h*kappa*Q^(h-1).
```

The coefficient at `t^(p+w-1)` on its left is `-p*alpha*gamma'`.
The right side has degree `(h-1)q=p+w-2`, so `gamma'=0`.
Consequently `gamma in C*`. Define the two Wronskians of this same pair:

```text
U=h*P*Q_t-k*Q*P_t,       V=h*P*Q_s-k*Q*P_s.
Q^(h-1)*U=P*W_t-k*W*P_t.
```

The last identity follows by differentiating the full power identity.
Its right side has degree exactly `p+w-1`, with nonzero leading coefficient
`(w-kp)*alpha*gamma=-D*alpha*gamma`. Since `Q^(h-1)` has degree
`(h-1)q=p+w-2`, it follows exactly that

```text
U=a*t+b(s),       a=-D*alpha*gamma/beta^(h-1) in C*.
```

This is a full polynomial identity, including the bottom coefficients.
There is no row cutoff or cancellation at a root of `Q`.

## 2. A polynomial vector field on the unchanged source

Write `tau=(h+k)*kappa` and `mu=h*k*kappa^2`. Direct differentiation gives

```text
U_s-V_t=tau,
V=(b'-tau)*t+c(s),
X=U*partial_s-V*partial_t,
X(P)=h*kappa*P,             X(Q)=k*kappa*Q.
```

Here `c(s)=V(s,0)` is the actual bottom Wronskian; it is not chosen
independently or set to zero. Make the polynomial coordinate change
`v=a*t+b(s)` on this same source, whose inverse is `t=(v-b(s))/a`.
Denote the reexpressed pair by `Pbar,Qbar`. Its Jacobian in `(s,v)` is
`kappa/a != 0`. In these coordinates the vector field is exactly

```text
X=v*partial_s+(tau*v+f(s))*partial_v,
f=b*b'-tau*b-a*c in C[s].
```

It still satisfies `X(Pbar)=h*kappa*Pbar` and
`X(Qbar)=k*kappa*Qbar`. This coordinate change is a polynomial
automorphism of the original source. No new chart or cover is substituted.

## 3. Every equilibrium has the same two eigenvalues

If `f(r)=0`, then `(s,v)=(r,0)` is an equilibrium of `X`. The two
eigenfunction identities force `Pbar(r,0)=Qbar(r,0)=0`. Differentiate those
identities at this equilibrium. Terms involving second derivatives of
`Pbar,Qbar` vanish because `X=0` there. With `M` their Jacobian matrix,

```text
M*DX=diag(h*kappa,k*kappa)*M.
```

The matrix `M` is invertible. But
`DX=[[0,1],[f'(r),tau]]`, so its determinant gives

```text
f'(r)=-mu != 0                  at every root r of f.
```

If `f` is nonconstant, it therefore has only simple roots and
`f | (f'+mu)` in `C[s]`. The latter polynomial has smaller degree than
`f`, unless it is zero. Thus `f'=-mu` identically: `f` is affine linear.
This is the uniform obstruction; it uses every root of a finite polynomial,
not a bounded list of coefficient rows.

## 4. The no-equilibrium cases and the final degree contradiction

First suppose `f=c0` is constant, including zero. Set

```text
w0=v+c0/tau,       y=s-w0/tau.
X=tau*w0*partial_w0-(c0/tau)*partial_y.
```

A polynomial eigenfunction of eigenvalue `h*kappa`, expanded as
`sum_j F_j(y)*w0^j`, must satisfy

```text
-(c0/tau)*F_j'+(j*tau-h*kappa)*F_j=0.
```

For every integer `j>=0`, `j*tau-h*kappa` is nonzero, since
`0<h<h+k`. Comparing the highest power of `y` forces every `F_j=0`.
This contradicts the nonzero polynomial `Pbar`. No existence of a common
zero of `P,Q` has been assumed in this case.

It remains that `f=-mu*(s-r)`. Translating `s` by `r` makes `X` linear,
with distinct eigenvalues `h*kappa,k*kappa`. There are invertible linear
coordinates `x,y` in which

```text
X=kappa*(h*x*partial_x+k*y*partial_y).
```

The polynomial eigenspace at `h*kappa` is exactly `C*x`: a monomial
`x^i*y^j` has that eigenvalue only if `h*i+k*j=h`; the assumptions
`gcd(h,k)=1`, `h,k>=2` leave only `(i,j)=(1,0)`. Similarly the eigenspace
at `k*kappa` is `C*y`. Hence `Pbar,Qbar` are affine linear in `(s,v)`.
Since `v=a*t+b(s)`, both original polynomials have `t`-degree at most one.
This contradicts `p=dh>=6`, `q=dk>=6`, proving the claim.

## Controls, surviving work, and next action

The corrected quartic/sextic J2 prefixes and both reviewed endpoint lemmas
remain valid. The constant-profile first-row assignments also remain valid
as finite prefixes; this proof shows they cannot terminate as the required
same-pair polynomials, for any resonance constant.

The zero-J power/membership family fails the nonzero Jacobian premise.
The arbitrary-jet control has nonconstant full Jacobian and therefore does
not give the constant divergence or fixed equilibrium spectrum used here.
The verifier checks both failures directly. A positive polynomial Keller
control with constant-slope `U` has degree one in `t`, exactly as the lemma
requires; a mutation to nonconstant Jacobian breaks the spectral argument.

**First gap:** none claimed within this author-level constant-profile
proof; independent mathematical review remains required. For the capsule
as a whole, `eta=b*(s-a0)^2` and `b*(s-a0)^3` remain unresolved.
Their Wronskian slope is proportional to `eta^2` and is not a unit, so the
global polynomial coordinate step above is unavailable.

**Surviving conditional suffix:** the complete R/J/H system and reviewed
endpoint dependency remain the test for those two profiles; all old finite
prefixes retain their stated scope. The common-root-gap eigenfunction
compression transfers as an identity only, not as this exclusion.

**Strongest next discriminator:** try to extend the equilibrium-spectrum
argument to the nonconstant Wronskian slope while retaining its zero divisor
and the original source. On its complement, `v=U` gives a rational vector
field; rootwise spectral constraints alone must not discard the omitted
vertical fibre. Prove a global restriction there before computing more rows.

**Why the next action changes:** after independent review, retire all
constant-profile prefix/endpoint extension tasks and concentrate this capsule
on the quartic and sextic branches. The transferable lemma is: a Keller pair
with coprime nondividing positive weights and `U=a*t+b(s)`, `a in C*`, has
both `t`-degrees at most one. It does not require chart membership.

Reproduce the bounded exact behavioral checks with `python3 verify.py` in
this directory. The algebraic proof above, rather than their finite range,
establishes the quantified claim. Exact input/result hashes and the candidate
patch digest are recorded in `freeze.json`, with base
`8d79d4c75b1371c08145689836c485408e20c8ab`. No shared state is promoted.
