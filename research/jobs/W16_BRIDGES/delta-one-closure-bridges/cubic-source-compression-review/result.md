# Independent reconstruction: selected cubic source compression

26 September 2026. Review of sections 2.1–2.2 of
`research/coord-20260926/connector-global-bridges/delta-one-and-chart-adapters.md`
from the frozen selected strict exact-system packet. Result is conditional on
the one selected `q_chart=1,n=3,beta=s` carrier and its actual chart
membership; it establishes no chart-admission theorem.

## Inputs and scope

Frozen repository base: `4d967f008699ed1548b17e5db8da5bc41682c136`
(`origin/main` at dispatch). The strict packet is the same unchanged
`P,Q in I=C[s,t] intersect C[u,chi]`, `u=1/s`, `chi=s^3*t+s`, with
`J(P,Q)=kappa != 0`, `p=dh`, `q=dk`, coprime `h,k>=2`,
`A_0=alpha*r^h`, `B_0=beta*r^k`, `W=Q^h-lambda*P^k=t^wG`,
`lambda=beta^h/alpha^k`, `w=d(hk-h-k)+2`, and nonzero leading
`G_0=c0*r^(hk-h-k)*S`. The cubic row is `S=sigma*(s-a)^3`, with
`sigma != 0` and marked root `a` retained. The exact-system input retains
the full power identity, every Jacobian coefficient, and every membership
row on this one pair; no lower row is discarded.

## 2.1 Reconstructed full-identity compression

Set `L=hk-h-k`, `D=dhk-w=d(h+k)-2`, and define

```text
U=(h*P*Q_t-k*Q*P_t)/kappa,
Z=(k*Q*P_s-h*P*Q_s)/kappa,
V=U*d/ds+Z*d/dt.
```

Direct differentiation gives `V(P)=hP`, `V(Q)=kQ`, and
`div(V)=h+k=tau`. The exact identity

```text
Q^(h-1)*(h*P*Q_t-k*Q*P_t)=P*W_t-k*W*P_t
```

has right-hand leading term
`alpha*r^h*g0*(w-kp)*t^(p+w-1)`, where `g0=c0*r^L*S` and
`w-kp=-D`. Since this identity itself shows divisibility by `Q^(h-1)`,
division is exact in `C[s,t]`; division by `kappa` is allowed because it is
nonzero. The resulting leading coefficient is

```text
lc_t(U) = (w-kp)*alpha*g0 /
          (kappa*beta^(h-1)*r^(k(h-1)-h))
        = -D*alpha*c0/(kappa*beta^(h-1))*S.
```

The `r` powers cancel because `g0` contains `r^L` and
`L=k(h-1)-h`. Its coefficient is nonzero. The degree is exactly
`p+w-1-(h-1)q = dh + dL+1 - dk(h-1) = 1`; hence
`U=A(s)t+b(s)` with `A=alpha1*S`,
`alpha1=-D*alpha*c0/(kappa*beta^(h-1)) != 0`. For the cubic row,
`A=alpha1*sigma*(s-a)^3`; this is forced by the full identity, not a
freely selected vector field.

The divergence equation then integrates exactly in `t`:

```text
Z=-(A'/2)*t^2+(tau-b')*t+c(s).
```

Here `c(s)` is a polynomial because `Z` is formed from the original source
polynomials.

## 2.2 Reconstructed chart restrictions

On the actual fixed chart, `J_(u,chi)(P,Q)=-kappa*u`. Solving the chain-rule
linear system for the components of `V` gives `V(u),V(chi)` in
`u^(-1)C[u,chi]`. This uses the actual `P,Q` and chart Jacobian. Since
`V(u)=-u^2*U`, it follows that `u^3*U` is polynomial. Substituting
`s=1/u`, `t=u^3*chi-u^2`,

```text
u^3*U = u^6*A(1/u)*chi-u^5*A(1/u)+u^3*b(1/u).
```

For cubic `A`, the first two terms have no negative powers of `u`. The
chi-free term has no negative powers exactly when `deg(b)<=3`; it cannot
cancel against the chi terms. Also
`V(t)=3u^2 V(u)*chi+u^3 V(chi)-2u V(u)` is polynomial, so the same-source
component `Z=V(t)` is polynomial in the chart coordinates. Its chi-free
coefficient is

```text
-u^4*A'(1/u)/2 - tau*u^2 + u^2*b'(1/u) + c(1/u).
```

The first three terms contain no negative powers after `deg(b)<=3`; chart
polynomiality therefore forces `c(1/u)` to have no negative powers, i.e.
`c` is constant.

Finally, the chi-free coefficient of `V(chi)` is

```text
2*A/s^2 - A'/(2*s) - 2*b + s*b' - tau*s + s^3*c.
```

The component belongs to `u^(-1)C[u,chi]`, whose Laurent powers in `s` are
at most `s^1`. The first two terms have degree at most one for cubic `A`.
Writing the same polynomial `b` in the translated variable `x=s-a` as
`b=B3*x^3+B2*x^2+B1*x+B0`, the `s^3` coefficient from
`-2b+s*b'` is `B3`, and from `s^3*c` it is `c`. Thus `c=-B3`.
Translation to `x` only studies the vector field around the marked root;
`a`, the chart, and `P,Q` are unchanged.

## Conditional cubic field and closure

The remaining field reduction in adapter sections 2.3–2.4 is consistent
with these restrictions. With `x=s-a`, define

```text
F=alpha1*c*x^4+x*b*b'-tau*x*b-(3/2)*b^2.
```

At any equilibrium of `V`, `V(P)=hP`, `V(Q)=kQ` and `J(P,Q)=kappa`
conjugate its linearization to `diag(h,k)`. Hence every equilibrium is
isolated and has determinant `hk=:m>0`. Off `x=0`, equilibria are
`t=-b/A` and `F=0`, with `det(DV)=-F'(x)/x=m`. This prevents `F` from
vanishing identically. If `B0!=0`, all roots of `F` are nonzero simple
roots, so `F | (F'+m*x)` and `deg F<=2`; the resulting constant, linear,
and quadratic cases are exactly

```text
d0=-(3/2)*B0^2,
F=d0;  F=ell*x+d0 with ell^2=m*d0;
or F=-(m/2)*x^2+d0.
```

If `B0=0`,
linearization on `x=0` either forces `B1 in {h,k}`, or the `B1=tau`
strata have no equilibrium / a forbidden equilibrium line. In the allowed
strata `F=x^2G`, `G(0)=-B1^2/2-tau*B1<0`. If `deg G=n>0`, root
determinants imply `G | (xG'+m)` and leading terms give
`xG'+m=nG`; evaluating at zero contradicts `m>0>nG(0)`. Thus
`deg F<=2` in these strata as well.

The `x^6` coefficient of `F` is `3*B3^2/2`; hence `B3=0` and chart
membership gives `c=0`. The `x^4` coefficient is then `B2^2/2`, so
`B2=0`. The remaining polynomial is

```text
F=-(B1^2/2+tau*B1)*x^2 - B0*(2*B1+tau)*x - (3/2)*B0^2.
```

The degree-at-most-two cases force `B0=0`: for `B0!=0`, the constant or
fixed `-m/2` quadratic cases force `B1=-tau/2`, giving the incompatible
positive quadratic coefficient `3*tau^2/8`; the linear case forces
`B1=0` or `-2*tau`, and `ell^2=m*d0` becomes respectively
`tau^2+3m/2=0` or `9*tau^2+3m/2=0`, impossible. With `B0=0`,
`B1=tau` gives the forbidden equilibrium-line case; the surviving field is

```text
V = beta_* x*d/dx + gamma_* t*d/dt
    + alpha1*x^2*t*(x*d/dx-(3/2)*t*d/dt),
{beta_*,gamma_*}={h,k}.
```

This is a conditional field-level classification from an assumed actual
selected source pair. In its full eigenfunction equation, the eigenfunction
with eigenvalue `beta_*` has a nonzero `x` coefficient (the source
Jacobian is invertible and `h!=k`). For coefficients `c_n` of
`x^(1+2n)t^n`, the full equation gives

```text
n*(2*beta_*+gamma_*)*c_n + alpha1*(n+1)/2*c_(n-1)=0, n>=1.
```

Every multiplier is nonzero, so all `c_n` are nonzero. Polynomial
termination is impossible. Consequently the selected cubic profile has no
same-pair realization under all the stated strict source and actual-chart
hypotheses. This is not a statement that an arbitrary source pair enters
that chart.

## Consumer edge and remaining source implication

For `W16_INTEGRALITY`, this closes the cubic `[3]` row of the selected
`q_chart=1,n=3,beta=s,delta=1` ODE-shape table, conditional on the actual
record satisfying the strict common-leading-form and all-chart-membership
hypotheses. It can satisfy the chart-exclusion OR only when a hypothetical
noninverse supplies such an actual marked prime/chart. The missing source
implication is source-quantified coverage/admission: no result here proves
that every noninverse has an actual missing prime with this q/e/beta and
delta-one profile (nor covers the residual q=1 or q>1 records). The
literal-`C[P,Q]` reciprocal-integrality route remains a separate producer
and is not supplied by this field exclusion. No W16 promotion follows.

## Freeze and verification

The frozen base and SHA-256 input digests are recorded in `freeze.json`.
The exact-system packet and its independent PASS-WITH-SCOPE review bound the
same-pair encoding; this review reconstructs the new cubic adapter and does
not claim independent acceptance beyond the derivation above. No code or
finite-prefix calculation was used.
