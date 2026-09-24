# W16 strict-degree common-power residual

24 September 2026. Conditional coefficient analysis of the strict case left
open by the reviewed terminal-keyform checkpoint. This packet does not settle
the full strict-degree class.

## Frontier packet

- **Mode:** CHARACTERIZE / FALSIFY.
- **Claim and scope:** In the selected `q=1,n=3,beta=s` carrier
  `S=C[s,t]`, `T=C[u,c]`, `u=1/s`, `c=s^3*t+s`, and
  `I=S intersect T=C[t,st,s^2*t,c]`, assume `P,Q in I`,
  `J_(s,t)(P,Q)=kappa in C*`, and the reduced leading forms
  `in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, with
  `p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`, and `deg_s(r)<=3d`.
  For `lambda=beta^h/alpha^k` and `W=Q^h-lambda*P^k`, analyze
  `d*(hk-h-k)+1 < w=deg_t(W) < dhk`.
- **Established input:** The reviewed checkpoint proves
  `J(P,W)=h*kappa*Q^(h-1)`, the degree floor, and the strict-case top
  coefficient relation. The independent review passes only in that scope.
- **Result here:** The entire strict case has an exact two-order formal
  description. Its top relation forces an explicit common polynomial power;
  when the next coefficient is homogeneous, it gives one more rational ODE
  and an exact interaction with the first nontrivial `I`-membership equation.
- **First gap:** These restrictions do not solve the coupled lower coefficient
  system or exclude/construct a full `P,Q`.
- **Forbidden inferences:** No chart admission, literal integrality, target-only
  descent, finite-jet extrapolation, or `q>1` transfer is used.

## Exact strict-case system

Set

```text
L=hk-h-k,  m=(h-1)q,  delta=w-(dL+1),  D=dhk-w.
```

Strictness and the checkpoint's degree bounds give

```text
1 <= delta <= d(h+k)-2,  D >= 1,
D+delta=d(h+k)-1.
```
Write the coefficient expansions, padding missing terms by zero, as

```text
P=t^p A(s,z),  Q=t^q B(s,z),  W=t^w G(s,z),  z=t^(-1),
A=sum_(i>=0) A_i(s)z^i, B=sum_(i>=0) B_i(s)z^i,
G=sum_(i>=0) G_i(s)z^i.
```
Thus `A_0=alpha*r^h`, `B_0=beta*r^k`, and `G_0=gamma`. The identity
`W=Q^h-lambda*P^k` is exactly

```text
B(z)^h-lambda*A(z)^k = z^D*G(z).                 (1)
```

Using `J_(s,t)(F,H)=F_s*H_t-F_t*H_s`, the exact identity
`J(P,W)=h*kappa*Q^(h-1)` is exactly

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s
    = h*kappa*z^delta*B^(h-1).                    (2)
```

Equations (1) and (2) are polynomial identities in `z` with coefficients in
`C[s]`; they include every lower coefficient equation, not just the first
one. In particular, the left side of (2) has order exactly `delta` in `z`,
with coefficient `h*kappa*B_0^(h-1)` at `z^delta`. The cancellation depth
`D` in (1) and Jacobian delay `delta` in (2) always add to `d(h+k)-1`.

Equivalently, if `A_i=a_(p-i)`, `B_j=b_(q-j)`, `G_l=g_(w-l)`, the coefficient
of `z^r` on the left of (2) is

```text
E_r = sum_(i+j=r) ((w-j)*A_i'*G_j - (p-i)*A_i*G_j').
```

Therefore `E_r=0` for every `0<=r<delta`, and
`E_delta=h*kappa*B_0^(h-1)`. At `r=0`,

```text
w*A_0'*G_0 - p*A_0*G_0'=0,
(G_0^p/A_0^w)'=0.
```

Let `g=gcd(p,w)`, `p_0=p/g`, and `w_0=w/g`. Since `C[s]` is a UFD
and `gcd(p_0,w_0)=1`, this relation is equivalent to

```text
A_0=a*V^p_0,  G_0=b*V^w_0
```

for a polynomial `V in C[s]` and nonzero constants `a,b`. Since
`A_0=alpha*r^h`, if `M=deg_s(r)`, then

```text
deg_s(V)=g*M/d in Z,   d divides g*M,
 deg_s(G_0)=w*M/d <= 3w.
```
The last inequality is just the already reviewed `M<=3d` bound. Thus the
common-power relation is compatible with the leading-coefficient degree
budget. Also, `A_0` is a `p`th power in `C[s]` exactly when `r` is a `d`th
power up to a nonzero constant.

## Next coefficient and exact membership

When `delta>=2`, the `r=1` equation is homogeneous. Put

```text
X=G_1/G_0,  Y=A_1/A_0,  Z=X-(w/p)*Y.
```
Direct substitution into `E_1=0`, using `G_0'/G_0=(w/p)A_0'/A_0`, gives

```text
p*Z' + (A_0'/A_0)*Z=0,
Z=C*A_0^(-1/p),  C in C.
```
If `A_0` is not a `p`th power, rationality forces `C=0`; hence
`G_1/G_0=(w/p)*(A_1/A_0)`. If `A_0` is a `p`th power, the extra homogeneous
solution is allowed by this equation. This is a restriction on the next
coefficient, not a full pair construction or exclusion.

The exact `I`-membership conditions for a source polynomial
`F=sum_(i=0)^D f_i(s)t^i` are, for every `0<=j<=D`,

```text
H_j(u)=sum_(i=j)^D (-1)^(i-j)*binom(i,j)*u^(2*i+j)*f_i(1/u) in C[u].
```
Applying the first two such conditions to any `F in I` of `t`-degree `D`
gives

```text
deg_s(f_D)<=3D,
deg_s(s^2*f_(D-1)-D*f_D)<=3D-1.                (3)
```
For `P` and `W`, (3) says that
`R_P=s^2*A_1-p*A_0` and `R_W=s^2*G_1-w*G_0` are polynomials with degrees at
most `3p-1` and `3w-1`, respectively. Consequently

```text
Z = (1/s^2)*(R_W/G_0 - (w/p)*R_P/A_0).           (4)
```
Equations (3)-(4) combine the next Jacobian coefficient with exact
membership; they do not force `Z` to be nonzero or make (4) impossible.
For example, at the level of these first coefficient equations only,
`A_0=G_0=1`, `A_1=G_1=0` satisfies (3), `E_0=0`, and (when `delta>=2`)
`E_1=0`. The polynomials `t^p,t^w` witness the individual leading data in
`I`; this is only a top-two-coefficient control. It does not satisfy (1),
the remaining equations, or assert any exact Keller pair.

If `delta=1`, there is no homogeneous `E_1` equation: its right side is the
first nonzero coefficient in (2), namely
`h*kappa*beta^(h-1)*r^(k(h-1))`. Equivalently,

```text
p*Z' + (A_0'/A_0)*Z
 = -h*kappa*beta^(h-1)*r^(k(h-1))/(A_0*G_0).
```
The same membership identity (4) applies, but no contradiction follows from
this single inhomogeneous equation.

## Status and next gap

The strict residual is now characterized by the exact coupled system (1),
(2), and all `H_j` membership equations for `P` and `Q`, together with the
common-power factorization and the next-coefficient constraints above. The
first unsupported step remains deriving a contradiction from this entire
system or producing a full exact solution. The top-power factorization and
the next coefficient alone are insufficient; no finite-jet conclusion is
promoted to an all-degree result.

No actual normalizer admission, literal `C[P,Q]`-integrality, target-only
descent, `q>1` transfer, graph/PLAN update, commit, or push is claimed.
