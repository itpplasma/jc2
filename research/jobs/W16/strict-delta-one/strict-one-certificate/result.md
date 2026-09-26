# W16 δ=1: an unbounded exact-power control and a first-order no-go

**Disposition: scoped no-go for one repair mechanism; full nonzero-Jacobian
obstruction remains open.** The packet gives an exact infinite family in the
selected `q_chart=1,n=3,beta=s` carrier that has δ=1, satisfies the complete
common-power identity, and satisfies every literal membership row. Its
Jacobian is zero. A separate tangent calculation proves that no first-order
polynomial perturbation of this family can produce a nonzero constant
Jacobian. Neither statement excludes an actual κ≠0 pair.

## Fixed target system and scope

Assume the reviewed selected carrier
`S=C[s,t]`, `T=C[u,c]`, `u=1/s`, `c=s^3*t+s`,
`I=S intersect T=C[t,st,s^2*t,c]`, and one unchanged `P,Q in I` with
`J_(s,t)(P,Q)=kappa in C*`,

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
L=h*k-h-k, w=d*L+2, D=d*(h+k)-2.
```

Use the complete finite coefficient arrays
`P=t^p A(s,z)`, `Q=t^q B(s,z)`, and
`Q^h-lambda*P^k=t^w G(s,z)`, `z=t^(-1)`, where
`lambda=beta^h/alpha^k`. The full power identity is

```text
B^h-lambda*A^k = z^D*G.                                  (R)
```

The full nonzero-Jacobian consequence is

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s
       = h*kappa*z*B^(h-1).                               (J)
```

Equivalently, every coefficient row `m>=0` is imposed:

```text
sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
       = h*kappa*[z^(m-1)]B^(h-1).                        (J_m)
```

For `F=sum_(ell=0)^N f_ell(s)t^ell`, all literal membership rows are

```text
H_j^F(u)=sum_(ell=j)^N (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*f_ell(1/u) in C[u],
                                      0<=j<=N.            (H_j)
```

The target is to obstruct (R), every (J_m), and every (H_j) for the same
`P,Q` while preserving `kappa!=0`. The reviewed exact-system packet proves
these are the relevant full equations; this packet does not weaken or replace
them. The chart and coefficient conclusions remain conditional on the
selected carrier and do not establish chart admission or unrestricted JC2.

## Uniform δ=1 control family

For every pair of integers `h>=2`, `m>=1`, set

```text
k=m*h+1,       X=s^3*t^2,
P_0=X^h+1,
Q_0=sum_(i=0)^m binom(k/h,i)*X^(k-h*i).
```

Then `gcd(h,k)=1`; the top terms are exactly
`(s^3*t^2)^h` and `(s^3*t^2)^k`, so this has `d=2`, `r=s^3`,
`p=2h`, `q=2k`, and `deg_s(r)=3<=3d`. Write `L=hk-h-k`. Since
`L=(h-1)(k-1)-1>=1`, the following degree is positive.

To compute the exact degree of `W_0=Q_0^h-P_0^k`, use the Laurent expansion
at `X=infinity`:

```text
P_0^(k/h)=X^k*(1+X^(-h))^(k/h)
         =sum_(i>=0) binom(k/h,i)*X^(k-h*i).
```

This is only a device to calculate the degree of the displayed finite
polynomial `W_0`; it is not used as a formal-prefix solution. Because
`k=m*h+1`, the first omitted term after `Q_0` is
`c*X^(1-h)`, with `c=binom(k/h,m+1)!=0`. Thus

```text
Q_0-P_0^(k/h) = -c*X^(1-h) + O(X^(1-2h)),
W_0 = -h*c*X^(L+1) + terms of lower X-degree.
```

The coefficient is nonzero: `k/h=m+1/h` is not an integer, so none of the
factors in `binom(k/h,m+1)` vanishes. The quadratic error in the first
omitted term has exponent strictly below `L+1`, since its exponent differs
from `L+1` by `-(k+h-1)`. Therefore the degree statement is exact:

```text
w=deg_t(W_0)=2*(L+1)=2*L+2,
D=2*h*k-w=2*(h+k)-2,
w-(2*L+1)=1.
```

So this is an unbounded family with precisely the δ=1 degree profile, not a
homogeneous-delay example.

### Exact literal membership

For `n>=1` and each `0<=j<=2*n`, the complete row for the monomial
`X^n=s^(3n)*t^(2n)` is

```text
H_j^(X^n)(u)
 =(-1)^(2*n-j)*binom(2*n,j)*u^(n+j) in C[u].
```

Rows above `2*n` are zero. The constant `1` has `H_0=1` and all other rows
zero. Membership is linear, so every row for `P_0` and `Q_0` is polynomial,
over their complete ranges `0<=j<=2h` and `0<=j<=2k`. Hence `P_0,Q_0 in I`
literally; this verifies all rows, not a top-row or finite-jet surrogate.

### Exact power identity and the missing forcing

The finite polynomials define `G_*(s,z)` by
`W_0=t^w G_*(s,t^(-1))`. With `A_0=z^p P_0(s,1/z)` and
`B_0=z^q Q_0(s,1/z)`, the identity

```text
B_0^h-A_0^k=z^D*G_*
```

is exact, including every coefficient; it is just (R) for this finite pair.
But both outputs are polynomials in the same `X`, so

```text
J_(s,t)(P_0,Q_0)=0.
```

Consequently (J) has zero right-hand side for this control. It fails the
required `kappa!=0` premise and does **not** satisfy the nonzero δ=1 forcing
in (J_m), in particular not the forced first correction. Its role is only to
show that even an exact unbounded δ=1 power identity plus every membership
row cannot supply that forcing by itself.

## First-order perturbations cannot repair this control

Let `X=r(s)t^d` with `d>=2`; let `phi,psi in C[T]`; and consider arbitrary
polynomial perturbations

```text
P_epsilon=phi(X)+epsilon*U+O(epsilon^2),
Q_epsilon=psi(X)+epsilon*V+O(epsilon^2),
                         U,V in C[s,t].
```

The coefficient of `epsilon` in the Jacobian is exactly

```text
J(phi(X),V)+J(U,psi(X))
   =J(X, phi'(X)*V-psi'(X)*U).                             (T)
```

For any `T_0 in C[s,t]`,

```text
J(X,T_0)=r'(s)*t^d*(T_0)_t - d*r(s)*t^(d-1)*(T_0)_s,
```

which is divisible by `t^(d-1)`. Thus for the displayed family (`d=2`),
the first-order Jacobian variation is divisible by `t`; it cannot equal a
nonzero constant. This holds for all polynomial `U,V`, so it also holds after
restricting perturbations to preserve source membership, leading degrees, or
the δ=1 cancellation.

This proves a precise tangent-space no-go: there is no polynomial first-order
deformation of this common-`X` family whose Jacobian begins as
`epsilon*kappa+O(epsilon^2)` with `kappa in C*`. It does not rule out a
nonlinear deformation whose Jacobian first appears at order
`epsilon^2` or later, a pair unrelated to this family, or any actual
nonzero-J pair elsewhere in the selected carrier.

## Outcome and exact next gap

The family above falsifies any proposed certificate using only the exact
common-power relation and the complete `I` membership rows. The tangent result
additionally rules out the simplest perturbative repair of this family. It
does not falsify a certificate that genuinely uses the nonzero-Jacobian
forcing; that remains the missing information.

**First gap:** derive an obstruction from the nonzero right-hand sides of all
`(J_m)` that couples to (R) and all `(H_j)` for one same finite pair, or
construct such a pair with `kappa!=0`. No uniform full-system obstruction
for coprime `h,k` is established here.

**Discriminating next test:** any proposed perturbative construction based on
this control must compute the first order at which its Jacobian coefficient
can be constant. The first-order coefficient is impossible by (T); test the
second-order term `J(U_1,V_1)+J(X,phi'(X)V_2-psi'(X)U_2)` under the exact
finite supports and all membership rows. A surviving second-order direction
would only justify further work: it would still need all-order polynomial
support, (R), every `(J_m)`, and every `(H_j)` on one fixed pair.

## Bounded exact checks

`verify_controls.py` checks five small parameter choices by exact rational
polynomial arithmetic. It verifies the leading `X`-degree and coefficient,
the full chart relation, all membership rows, and zero Jacobian for those
instances. This is a regression check only; the family and tangent statements
above are proved symbolically for their stated quantifiers.

## Non-claims

- No pair with `kappa!=0` is constructed or excluded.
- No finite prefix, ODE survivor, or homogeneous approximation is treated as
  a polynomial solution.
- No universal chart entrance, `q_chart>1` transfer, literal
  `C[P,Q]`-integrality, or unrestricted JC2 conclusion is claimed.
- No parent node or shared authority is promoted or edited.
