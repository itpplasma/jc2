# The one-bottom-zero branch through the full arrays

25 September 2026. A scoped continuation of the reviewed [3,1], delta=1,
`c2` endpoint packet. It derives the first ordinary Jacobian and power rows,
records every membership row on the same arrays, and gives an exact chart
factorization. It does not find a contradiction or a full pair.

## Frozen scope and symmetry

Keep one unchanged pair `P,Q in I=C[t,st,s^2*t,s^3*t+s]`, with
`J_(s,t)(P,Q)=kappa!=0`, even `d>=4`, coprime `h,k>=2`,
`p=dh`, `q=dk`, `L=hk-h-k`, `w=dL+2`, and the reviewed profile

```text
S=sigma*(s-a)^3*(s-b), a!=b,
rho=gamma*S^(d/2),
in_t(P)=rho^h*t^p, in_t(Q)=rho^k*t^q,
W=Q^h-P^k=t^w G(s,1/t), G_0=delta*rho^L*S != 0.
```

Scalar output normalization and notation are those of the reviewed endpoint
result. Swapping outputs preserves membership in `I`, sends the Jacobian to
`-kappa`, exchanges `(h,p)` with `(k,q)`, and sends `W` to `-W`; the same
`d,S,rho,w` and strict delay remain valid. Thus it is enough to analyze
`a_0=0`; the `b_0=0` case is the same calculation after this checked swap.

Write `P=sum_(i=0)^p a_i(s)t^i` and
`Q=sum_(j=0)^q b_j(s)t^j`. In the `a_0=0` orientation, the constant-t
Jacobian row is

```text
kappa=a_0'*b_1-a_1*b_0'=-a_1*b_0'.
```

Since the product is a nonzero scalar in `C[s]`, there are
`alpha,beta in C*` and `gamma_0 in C` such that

```text
a_0=0, a_1=alpha, b_0=beta*s+gamma_0, kappa=-alpha*beta.
```

(The symbol `gamma_0` is the affine intercept and is separate from the
nonzero scalar in `rho`.)

## Next Jacobian rows and all-row form

Set coefficients outside their ranges to zero. For every `n>=0`, the exact
coefficient of `t^n` in the same Jacobian identity is

```text
J_n = sum_(i+j=n) ((j+1)*a_i'*b_(j+1) - (i+1)*a_(i+1)*b_j')
    = kappa*[n=0].
```

Here `[n=0]` is 1 for `n=0` and 0 otherwise; every row through the finite
support is imposed. The first two rows after `J_0` give

```text
J_1:  -alpha*b_1' - 2*beta*a_2 = 0,
      a_2 = -alpha/(2*beta)*b_1',

J_2:  a_2'*b_1 - alpha*b_2' - 2*a_2*b_1' - 3*beta*a_3 = 0,
      a_3 = -alpha/(6*beta^2)*b_1''*b_1
            -alpha/(3*beta)*b_2'
            +alpha/(3*beta^2)*(b_1')^2.
```

More generally, for `1<=n<p`, `J_n` determines `a_(n+1)` from
`a_0,...,a_n,b_0,...,b_(n+1)` because its coefficient is
`-(n+1)*b_0'=-(n+1)*beta`. The rows `n>=p` are terminal constraints because
`a_(n+1)=0`; they remain part of the problem. No row is discarded by this
recursion.

## Next power rows and the complete power identity

Let `W=sum_(ell=0)^w g_ell(s)t^ell`, with every `g_ell` determined by the
same `P,Q`. For all `n>=0`, the ordinary-t coefficient is exactly

```text
g_n = sum_(j_1+...+j_h=n) b_(j_1)...b_(j_h)
      - sum_(i_1+...+i_k=n) a_(i_1)...a_(i_k).
```

Because `a_0=0` and `a_1=alpha`, the first rows are

```text
g_0 = b_0^h,
g_1 = h*b_0^(h-1)*b_1,
g_2 = h*b_0^(h-1)*b_2 + binom(h,2)*b_0^(h-2)*b_1^2
      - [k=2]*alpha^2.
```

For `n<k`, the second convolution is zero; at `n=k` it first contributes
`alpha^k`. The strict profile also requires `g_w=G_0=delta*rho^L*S` and
`g_n=0` for `n>w`. The endpoint H bound on `g_0` is only
`deg_s(g_0)=h<=w-1` here, so it gives no contradiction.

For clarity, these are the low-t rows of the full, not truncated, common-power
identity. Put

```text
A(z)=sum_(i=0)^p a_(p-i)(s) z^i,
B(z)=sum_(i=0)^q b_(q-i)(s) z^i,
G(z)=sum_(i=0)^w G_i(s) z^i,   G_i=g_(w-i),
D=p+q-2.
```

Then the exact identity is

```text
B(z)^h-A(z)^k = z^D*G(z),
A_0=rho^h, B_0=rho^k, A_p=a_0=0, B_q=b_0=beta*s+gamma_0.
```

For every `0<=m<D`, the degree-m coefficient of `B^h-A^k` is zero; for
every `D<=m<=D+w=dhk`, it equals `G_(m-D)`. Coefficients outside that
range vanish. In particular `G_w=b_0^h=g_0`; all `G_i` are determined by
these same arrays, not extra variables.

## All literal membership rows and their first endpoint tests

For `F=sum_(ell=0)^N f_ell(s)t^ell`, membership in this fixed `I` is
exactly the simultaneous polynomiality of

```text
H^F_j(u)=sum_(ell=j)^N (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*f_ell(1/u), 0<=j<=N.
```

Thus all `H^P_j` and `H^Q_j` rows apply to the arrays above. Equivalently,
for every `j` in range and every integer `r>=1`, their negative-power
coefficients give

```text
sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
       *[s^(2*ell+j+r)]a_ell = 0,
sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
       *[s^(2*ell+j+r)]b_ell = 0.
```

The first `j=0,r=1` tests are

```text
-3*alpha/beta*[s^6]b_1
  + sum_(ell=3)^p (-1)^ell*[s^(2*ell+1)]a_ell = 0,
 beta - [s^3]b_1
  + sum_(ell=2)^q (-1)^ell*[s^(2*ell+1)]b_ell = 0.
```

The first uses `a_2=-alpha*b_1'/(2*beta)`. These are genuine constraints on
the same arrays, but their remaining terms involve higher coefficients. The
next Jacobian rows recursively couple those coefficients; the displayed
membership equations do not contradict `J_1` by themselves. All higher `H`
rows remain required. `W` membership is automatic from `P,Q in I`; its rows
are redundant consequences, not independent coefficient choices.

## Exact chart factorization and remaining implication

Write

```text
P#(u,c)=P(1/u,u^3*c-u^2)=sum_j H^P_j(u)c^j,
Q#(u,c)=Q(1/u,u^3*c-u^2)=sum_j H^Q_j(u)c^j.
```

The full H system is precisely `P#,Q# in C[u,c]`. The chart Jacobian is

```text
P#_u*Q#_c-P#_c*Q#_u = -kappa*u.
```

The top membership rows are already polynomial:
`H^P_p(u)=gamma^h*sigma^(p/2)*u^p*(1-a*u)^(3p/2)*(1-b*u)^(p/2)`, and
`H^Q_q(u)=gamma^k*sigma^(q/2)*u^q*(1-a*u)^(3q/2)*(1-b*u)^(q/2)`.
Thus the prescribed top coefficients do not themselves conflict with chart
polynomiality.

On the chart domain `u!=0`, the source divisor `t=0` maps to `uc=1`. The
endpoint data give
`P#(u,1/u)=0` and `Q#(u,1/u)=beta/u+gamma_0`. Since the kernel of
`C[u,c] -> C[u,u^(-1)]`, `c |-> u^(-1)`, is `(uc-1)`, there are polynomials
`H,K in C[u,c]` with

```text
P#=(uc-1)*H,
Q#=beta*c+gamma_0+(uc-1)*K.
```

Also `P#_c(u,1/u)=u^3*a_1=u^3*alpha`; hence `H(u,1/u)=alpha*u^2`.
These factorization and Jacobian equations are exact consequences of the
same arrays and all H rows. By themselves they encode only the chart and
constant-Jacobian restrictions; they do not yet use enough of the full
common-power profile to give a contradiction or a pair.

The precise remaining implication is to eliminate, or realize by one full
finite pair, the simultaneous system consisting of: (i) the displayed
factorized chart polynomials and exact chart Jacobian, with the prescribed
`c`-leading coefficients from `rho^h,rho^k`; (ii) every coefficient row of
`B^h-A^k=z^D G` with `G_0=delta*rho^L*S`; and (iii) every `H^P_j,H^Q_j`
polynomiality row on those same arrays. The first rows above narrow this
system but are not a finite-prefix existence argument. No compatible source
pair, uniform contradiction, chart admission, or W16/JC2 conclusion is
claimed.
