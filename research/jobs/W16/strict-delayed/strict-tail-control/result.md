# W16 strict delayed tail: first surviving profile and exact next system

## Disposition

**First gap, with a sharper discriminator.** I found no theorem excluding every
strict delayed pair. The reviewed Kummer obstruction leaves the profile
`d=2, R=s^3(s-1)` open, and its smallest strict parameters are
`h=2, k=3, p=4, q=6, w=6, D=6, delta=3`. I specialized the complete same-pair
system to this profile and built a zero-J control satisfying the power identity
and every literal membership row. The first unresolved bridge is whether those
full equations can hold with `kappa != 0`; the forced exactness primitive exists
for this profile, so that condition alone cannot close the bridge.

This is a scoped profile test only. An empty fixed-profile coefficient system
would not exclude other `d,h,k,R` or prove W16.

## Frozen source and scope

The cited source is
`research/jobs/W16/strict-delayed/nonpower-rigidity/result.md` (SHA-256
`710de2f6dd34ba6de2166299d29ff13214fe8a19fa6ee03645ae05609f684359`), with
independent scoped review
`research/jobs/W16/strict-delayed/nonpower-rigidity/review-independent-v2/review.md`
(SHA-256 `e2c04fc5de56ab2cfedd00218599d21ee9dd7b1534ca0a83fae5624c5994a7a1`).
The capsule is `strict-tail-control` in `docs/queue/w16.yaml` (working-tree
SHA-256 `a17fdd6e0831925a218f25a974edc7506577a2c26c514f32b9fe33ccf728b63d`).
The review confirms the exact recurrence, all-coefficient moving-coordinate
equation, and scoped Kummer condition; it leaves same-pair compatibility with
the full power, Jacobian, and membership equations open.

The selected carrier remains `q_chart=1,n=3,beta=s`. Normalize the leading
coefficients by constant rescaling so that `A_0=R^2`, `B_0=R^3` and
`lambda=1`, where `R=s^3(s-1)`. Here
`r_*=2/gcd(2,3,1)=2`, and `delta=3>r_*`, so the resonant homogeneous
coefficient at order two is allowed. The Kummer test passes: with `T^2=R`,
`g=2/s^2` satisfies

```text
R*g' + (1/2)*R'*g = 1,
d(2*T/s^2) = ds/T.
```

The forced row therefore requires a primitive of the form
`C_3=2*c*T/s^2 + constant`, with `c != 0` proportional to `kappa`; this
is an available primitive, not a construction of the coefficient from a
polynomial pair.

## Complete profile-specific system

Write the *same* source pair as

```text
P = sum_(i=0)^4 p_i(s)*t^i,   p_4=R^2,
Q = sum_(i=0)^6 q_i(s)*t^i,   q_6=R^3,
A(s,z) = sum_(i=0)^4 a_i(s)*z^i,  a_i=p_(4-i),
B(s,z) = sum_(i=0)^6 b_i(s)*z^i,  b_i=q_(6-i).
```

The exact power identity is

```text
B^2 - A^3 = z^6*G,       G=sum_(j=0)^6 g_j(s)*z^j,    g_0=gamma*R^3,
gamma in C*.
```

Equivalently, every coefficient `[z^m](B^2-A^3)` vanishes for `0<=m<=5`,
and `g_j=[z^(j+6)](B^2-A^3)` for every `0<=j<=6`. No coefficient of the
power identity is dropped. The full exact Jacobian is the complete row family

```text
sum_(i+j=r) ((6-j)*a_i'*b_j - (4-i)*a_i*b_j') = kappa*[r=9],
                         0<=r<=10,             kappa in C*.
```

The differentiated residual identity is retained as well:

```text
sum_(i+j=r) ((6-j)*a_i'*g_j - (4-i)*a_i*g_j') = 2*kappa*b_(r-3),
                         0<=r<=10,
```

where an out-of-range coefficient is zero. This is the full equation (2) for
`h=2`; the row `r=3` is the first forced row. Keeping these equations does not
replace the power identity or the exact Jacobian rows.

Literal source membership is imposed on the very same coefficients by every
row

```text
H_j(P;u)=sum_(i=j)^4 (-1)^(i-j)*binom(i,j)*u^(2*i+j)*p_i(1/u) in C[u],
                                                   0<=j<=4,
H_j(Q;u)=sum_(i=j)^6 (-1)^(i-j)*binom(i,j)*u^(2*i+j)*q_i(1/u) in C[u],
                                                   0<=j<=6.
```

These are the complete membership conditions; no finite subset is a substitute.
For orientation, `F in I` with `t`-degree `m` has chart coefficients
`h_j(u)` in `F(1/u,u^3*c-u^2)=sum h_j(u)c^j`; hence each source coefficient
of `t^i` has degree at most `m+2i`. This gives a finite coefficient
parameterization for this one fixed profile while leaving all `H_j` conditions
explicit.

## Exactness-passing control

For any `eta in C*`, set

```text
P = R^2*t^4 + eta,
Q = R^3*t^6 + (3/2)*eta*R*t^2 + 1/2.
```

Then

```text
Q^2-P^3 = t^6*G,
G = R^3 - (3/4)*eta^2*R^2*z^2 + (3/2)*eta*R*z^4
          + (1/4-eta^3)*z^6.
```

All membership rows are polynomial, explicitly

```text
H_j(P;u)=(-1)^(4-j)*binom(4,j)*u^j*(1-u)^2 + eta*[j=0],  0<=j<=4,
H_j(Q;u)=(-1)^(6-j)*binom(6,j)*u^j*(1-u)^3
          +(3/2)*eta*[j<=2]*(-1)^(2-j)*binom(2,j)*u^j*(1-u)
          +(1/2)*[j=0],                                  0<=j<=6.
```

The exact Jacobian is zero:

```text
P_s*Q_t = 12*R^4*R'*t^9 + 6*eta*R^2*R'*t^5 = P_t*Q_s.
```

Thus this control satisfies the power identity and every literal membership
row, and it realizes the nonzero resonant prefix
`ell_2=-(3/4)*eta^2/R`. It is not a Keller pair: `kappa=0`. It only shows that
the passing root profile and its resonant tail are compatible with the exact
power and membership equations when the nonzero-Jacobian premise is removed.

## First gap and next test

The first missing argument is a compatibility theorem (or a full pair) for the
system above with `kappa != 0` and `gamma != 0`. The exactness primitive does
not determine `a_i,b_j`, and the zero-J control cannot test the forced
nonzero-J row. The discriminating next test is to eliminate or solve this
complete `p=4,q=6,R=s^3(s-1)` system: retain all six power coefficients, every
row `r=0..10` of both differential identities, all eleven `H_j` rows, and
saturate by `kappa*gamma` if using polynomial elimination. A surviving solution
must be checked in the displayed same-pair equations; an empty result would
exclude only this named profile and degree tuple. No prefix truncation,
coefficient cutoff beyond this explicitly scoped tuple, or W16 promotion is
licensed.
