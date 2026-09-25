# Nonzero-c2 branch: bottom rows of the same full arrays

25 September 2026. This continuation couples the reviewed endpoint identities
to the ordinary coefficient arrays of the same pair. It extracts a divisibility
recurrence from every bottom power/Jacobian row and checks the first two levels.
The first levels do not force a contradiction. No full compatible pair or
all-d exclusion is claimed.

## Scope and exact system

Keep the reviewed selected carrier and one unchanged pair in
`I=C[t,st,s^2*t,s^3*t+s]`, with `J_(s,t)(P,Q)=kappa!=0`, even `d>=4`,
coprime `h,k>=2`, and

```text
p=dh, q=dk, L=hk-h-k, w=dL+2, D=p+q-2,
S=sigma*(s-a)^3*(s-b), a!=b,
rho=gamma*S^(d/2),
in_t(P)=rho^h*t^p, in_t(Q)=rho^k*t^q.
```

Use the reviewed scalar normalization and write the same arrays in ordinary
`t` and reversed `z=t^(-1)` form:

```text
P=sum_(n=0)^p a_n(s)t^n = t^p A(s,z),   A_i=a_(p-i),
Q=sum_(n=0)^q b_n(s)t^n = t^q B(s,z),   B_i=b_(q-i),
W=Q^h-P^k=sum_(n=0)^w g_n(s)t^n = t^w G(s,z), G_i=g_(w-i).
```

The exact full power and Jacobian identities are

```text
B^h-A^k = z^D G,                                      (R)
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s
                                      = h*kappa*z*B^(h-1).   (J)
```

Since `D+w=dhk`, the ordinary bottom coefficient `g_n` is the coefficient
of `z^(dhk-n)` in (R); this is the far-end row of the same full identity,
not an independent endpoint array. The exact literal membership rows for
each `F=sum_(n=0)^N f_n(s)t^n` are

```text
H_j^F(u)=sum_(n=j)^N (-1)^(n-j)*binom(n,j)
                    *u^(2*n+j)*f_n(1/u) in C[u], 0<=j<=N.
```

Impose every row for `P` and `Q`; `W` is in `I` because `I` is a ring. For a
full pair with `deg_t(W)=w`, its rows use `N=w`. The degree projections used
below are only consequences of these complete rows: `deg(f_n)<=N+2n`, and,
for the reviewed top coefficient of degree `2N`, `deg(f_0)<=N-1`.

Let `a_0,b_0` be the bottom coefficients. The reviewed endpoint result gives

```text
r=b_0^h-a_0^k=g_0,            deg(r)<=w-1,
c2=h*a_0*b_0' - k*b_0*a_0',
b_0^(h-1)*c2 = a_0*r' - k*r*a_0',
a_0^(k-1)*c2 = b_0*r' - h*r*b_0'.
```

This packet assumes `c2!=0`, so `a_0,b_0` are nonzero. Also `r'!=0`:
if `deg(r)=0`, the reviewed endpoint degree split either forces both bottom
coefficients constant (then `c2=0`) or gives `deg(r)>=m*L+1>0` in its
high-degree branch. Here `L>=1` because `h,k` are coprime and at least two.

## Exact bottom-row recurrence

For each `n>=1`, define quantities from the same lower coefficients:

```text
ell_n = [t^n](sum_(i<n)b_i*t^i)^h - [t^n](sum_(i<n)a_i*t^i)^k,
R_n   = g_n-ell_n,
j_n   = sum_(i=1)^(n-1) ((n-i)*a_i'*b_(n-i)-i*a_i*b_(n-i)'),
tau_n = kappa*[n=1]-j_n.
```

The coefficient of `t^n` in the full power relation and the coefficient of
`t^(n-1)` in `J(P,Q)=kappa` are exactly

```text
R_n = h*b_0^(h-1)*b_n - k*a_0^(k-1)*a_n,
n*(a_0'*b_n-a_n*b_0') = tau_n.
```

Eliminating the shared `a_n,b_n` gives, for every such row,

```text
r'*a_n = a_0'*R_n - (h/n)*b_0^(h-1)*tau_n,
r'*b_n = b_0'*R_n - (k/n)*a_0^(k-1)*tau_n.       (B_n)
```

Thus both right sides must be divisible by the same nonzero `r'`; their
quotients must be the actual array entries satisfying all `H` rows. For
`n>w`, `g_n=0`; for `n>p` or `n>q`, the corresponding `a_n` or `b_n` is
zero. These tail conditions remain part of (B_n), not new free variables.

At the first two levels this reads

```text
n=1:  g_1=h*b_0^(h-1)*b_1-k*a_0^(k-1)*a_1,
      kappa=a_0'*b_1-a_1*b_0',
      r'*a_1=a_0'*g_1-h*kappa*b_0^(h-1),
      r'*b_1=b_0'*g_1-k*kappa*a_0^(k-1).

n=2:  ell_2=binom(h,2)*b_0^(h-2)*b_1^2
              -binom(k,2)*a_0^(k-2)*a_1^2,
      j_2=a_1'*b_1-a_1*b_1',   tau_2=-j_2,
      R_2=g_2-ell_2,
      r'*a_2=a_0'*R_2+(h/2)*b_0^(h-1)*j_2,
      r'*b_2=b_0'*R_2+(k/2)*a_0^(k-1)*j_2.
```

The `n=1` Jacobian row also forces `gcd(a_0',b_0')=1`, since a common
nonconstant divisor would divide `kappa`. Neither this coprimality nor the
displayed `r'` divisibilities alone yield an incompatible degree bound here.
The next exact obstruction is simultaneous solvability of all `(B_n)`, the
full reversed `R` support rows, the full `J` rows, and every `H` row on these
same arrays.

## First-row control, not a full pair

The following exact control shows compatibility of the endpoint equations and
the first two bottom power/Jacobian coefficients, including literal
membership of `P,Q`, for one allowed parameter choice. It is not a full-array
control: its power difference has the wrong degree.

Take `d=4,h=2,k=3,a=0,b=1,sigma=gamma=1`, so
`S=s^3*(s-1)`, `rho=S^2`, `p=8,q=12,w=6`. Set `chi=s+s^3*t`, the ring
generator, and define

```text
P=chi-t*chi^3+t^8*rho^2,
Q=chi+1+t*(1-chi^3)+t^12*rho^3.
```

Both polynomials are in `I`. The pure top terms are in `I` because their
coefficient degrees are `16=2p` and `24=2q`, so every displayed `H` row is
polynomial; the lower terms are expressions in `t,chi`. Their prescribed
leading `t` coefficients are `rho^2` and `rho^3`. The first bottom
coefficients are

```text
a_0=s, a_1=0, a_2=-3*s^5,
b_0=s+1, b_1=1, b_2=-3*s^5.
```

Consequently

```text
r=-s^3+s^2+2*s+1,  deg(r)=3<=w-1,
c2=-s-3 != 0,
g_1=2*(s+1),
g_2=9*s^7-6*s^6-6*s^5+1,
J(P,Q)|_(t^0)=1,  [t^1]J(P,Q)=0.
```

Direct substitution verifies both reviewed endpoint divisibilities. Also
`deg(a_0),deg(a_1),deg(a_2)`, `deg(b_0),deg(b_1),deg(b_2)`, and
`deg(g_0),deg(g_1),deg(g_2)` satisfy the corresponding coarse degree
projections of the full membership rows. Since `I` is a ring, `W` has literal
membership too. But the coefficient of `t^24` in `Q^2-P^3` cancels while
the coefficient of `t^20` is `3*rho^4*s^9!=0`; hence `deg_t(W)=20`, not
`w=6`. This control checks only the listed bottom `R/J` rows and does not
solve the delayed full power or Jacobian rows.

## Result and open bridge

The endpoint divisibilities coupled to the first bottom rows give the exact
same-array recurrence `(B_n)` and the derivative-coprimality condition. A
finite low-row control shows no contradiction at the first two bottom levels,
even with `P,Q` in `I` and their required top coefficients. Its failure at
the full `W` degree is explicit. I do not infer feasibility or exclusion from
this finite control.

The first target-zero row beyond the required support is `n=w+1`: there
`g_(w+1)=0`, so `(B_n)` requires

```text
r'*a_(w+1) = -a_0'*ell_(w+1)
              -(h/(w+1))*b_0^(h-1)*tau_(w+1),
r'*b_(w+1) = -b_0'*ell_(w+1)
              -(k/(w+1))*a_0^(k-1)*tau_(w+1).
```

Here `a_(w+1)` or `b_(w+1)` is zero if the index exceeds its array's degree.
This is the first support cut on the same arrays; the packet does not show it
incompatible with the preceding rows in general. In the displayed `w=6`
control, this exact row is already the first failure:
`[t^7](Q^2-P^3)=3*s^16*(21*s+2) != 0`. The higher coefficient
`[t^20](Q^2-P^3)=3*rho^4*s^9` also confirms `deg_t(W)=20`.

The remaining task is to solve or contradict `(B_n)` together with the
`z^m` rows of `B^h-A^k=z^D G`, every row of (J), and every `H_j^P,H_j^Q`
for the same finite arrays. No uniform-in-`d` contradiction, narrowed
all-array theorem, or W16/JC2 conclusion follows here.
