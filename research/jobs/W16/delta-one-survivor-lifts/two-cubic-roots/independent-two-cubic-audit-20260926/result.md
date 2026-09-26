# Independent audit: two-cubic full-array exclusion

26 September 2026. Conditional exclusion for the unchanged selected chart and
the complete `h=2,k=5`, `d=2n>=4` profile over `C`. I independently traced the
full-membership, endpoint, Euler-field, and equilibrium steps in the frozen
candidate `astra-xhigh-20260926T013522Z`. The conditional exclusion is sound
within its stated scope. It does not establish chart admission or a source-wide
claim.

## Exact scope

Assume one pair of actual source polynomials `P,Q in C[s,t]` satisfies

```text
I=C[s,t] intersect C[u,c], u=1/s, c=s^3*t+s,
P,Q in I, J_(s,t)(P,Q)=kappa in C*,
R=(s-a)^3(s-b)^3, a!=b, n>=2,
p=4n, q=10n, w=6n+2, D=14n-2,
P=sum_(i=0)^p A_i*t^(p-i), Q=sum_(i=0)^q B_i*t^(q-i),
Q^2-lambda*P^5=t^D sum_(j=0)^w G_j*t^(w-j),
A0=alpha*R^(2n), B0=beta*R^(5n), G0=gamma*R^(3n+1),
alpha*beta*gamma!=0, beta^2=lambda*alpha^5.
```

The arrays terminate at the displayed degrees. The argument uses the exact
Jacobian, every coefficient identity implied by the full power relation, and
literal membership of these same `P,Q` in `I`; it does not use a truncated
array, change source coordinates for membership, or transfer from another
chart or profile.

## Termination, first jet, and endpoints

Set `W=Q^2-lambda*P^5`,
`M=2P Q_t-5Q P_t`, and `N=5Q P_s-2P Q_s`. Direct differentiation gives

```text
Q M=P W_t-5P_t W.
```

The right side has `t`-degree at most `p+w-1=q+1`, and its leading
coefficient is `(w-5p)A0G0=-D A0G0 != 0`. Since `Q` has degree `q`, exact
divisibility proves `M=U t+V` with `U,V in C[s]`; this is a termination
consequence of the complete pair. Comparing its top two coefficients and
using the same-array first power row gives

```text
U=-D (alpha*gamma/beta) R,
V=-(alpha*gamma/beta)*((D+1)Y+(D/p)T),
Y=RZ, T=A1/(alpha*R^(2n-1)).
```

Here the reviewed first Jacobian row has
`Z=-4 eta(s-(a+b)/2)/((b-a)^2(s-a)^2(s-b)^2)` and
`eta=-kappa*beta/(2n*alpha*gamma)`. As `V,Y` are polynomials, the identity
forces `R^(2n-1)|A1`. The complete top P-membership cap gives
`deg(A1)=12n-2`, `lc(A1)=p*alpha`; hence
`A1=alpha*R^(2n-1)T` with `deg(T)=4`, `lc(T)=p`. In particular the earlier
R5/R6 prefix strata with root order at most `3n` cannot be full pairs.

The same exact Euler identities are

```text
M_s+N_t=7*kappa,
M(P)=2*kappa*P, M(Q)=5*kappa*Q.
```

Integrating in `t` yields
`N=-U'/2*t^2+(7*kappa-V')t+C(s)`, where
`C=5B_q A_p'-2A_p B_q'` is the actual bottom endpoint polynomial. Thus
`C` is not a free integration choice.

## Literal membership fixes the remaining endpoint

In the unchanged chart, the exact Jacobian is `J_(u,c)=-kappa*u`. The inverse
Jacobian formulas for the derivation with eigenvalues `(2*kappa,5*kappa)` show
`M(u),M(c) in u^(-1)C[u,c]`. This uses the complete literal membership of
both outputs and their nonzero exact Jacobian.

Transport `M(c)` using `c=s^3*t+s`, then put `t=(c-s)/s^3`. Its coefficient
independent of `c` is

```text
2U/s^2-U'/(2s)-2V+sV'-7*kappa*s+s^3*C.
```

Membership allows s-degree at most one. The formulas above give `deg(U)=6`,
`deg(V)=4`, and `v_4=u_6`; canceling the `s^4,s^3` terms forces
`deg(C)<=1` and exactly
`C=-u_6*s+u_5/2-v_3` (where `u_j=[s^j]U`, `v_j=[s^j]V`). The `s^2`
coefficient cancels identically. This is the decisive endpoint/pole bridge:
the coefficient is the actual bottom endpoint, and both forbidden chart
poles fix it.

## Equilibrium contradiction

If `V(r)=0` at `r=a` or `b`, also `U(r)=0`. On the original source line
`s=r`, `2P Q_t-5Q P_t=0`. If both restricted outputs are nonzero, they are
constant multiples of `H^2,H^5`; a zero of nonconstant `H` makes both
`t`-derivatives vanish and contradicts the exact Jacobian. Constant `H`
also contradicts it. If both restrictions vanish identically, their
`t`-derivatives vanish. Therefore exactly one restriction is zero, and the
specialized Jacobian forces the other to be affine with nonzero slope. The
actual source-line restriction is injective. Gwoździewicz's injective-line
theorem applies to the same polynomial map on `Spec C[s,t]`, making it an
automorphism. Then `s in C[P,Q] subset C[u,c]`, impossible because `s=u^-1`.
Consequently `V(a)V(b)!=0`.

Conjugate the polynomial derivation `M/kappa` by the affine isomorphism
`s=(a+b)/2+(b-a)x/2`, `t=y/((b-a)/2)^2`. This is used only for the
polynomial vector field and its eigenfunctions; chart membership has already
been used in the original coordinate. With `v=x^2-1`, the exact field is

```text
Mhat=(rho*v^3*y+Vhat)*partial_x
 +(-3rho*x*v^2*y^2+(7-Vhat')y-rho*x-b0)*partial_y,
Vhat=rho*x^4+b0*x^3+c2*x^2+d0*x+e0,
rho!=0, Vhat(1)Vhat(-1)!=0.
```

On the zero set of its first component, the second component is
`f/(rho*v^4)`, where

```text
f=rho*(-rho*x-b0)*v^4+v*Vhat*Vhat'-7v*Vhat-3x*Vhat^2.
```

This polynomial has degree at most six and
`f(1)=-3Vhat(1)^2`, `f(-1)=3Vhat(-1)^2`, so every root is away from
`v=0` and gives a finite equilibrium. At an equilibrium the invertible source
Jacobian conjugates the linearization to `diag(2,5)`, of determinant 10.
Direct differentiation of the restricted second component gives the same
determinant as `-f'(r)/v(r)`. Thus `f'(r)=-10v(r)` for every root, so
`f | f'+10v`.

Degree at least four is impossible by degree comparison. For degrees 3, 2,
1, and 0, coefficient comparison gives the exact ideals `I3,I2,I1,I0`
recorded in the candidate result. In degrees 0–2, `f_0`, `f_1`, or `f_2`
is nonzero as appropriate; adjoining the endpoint nonvanishing via
`zeta*rho*Vhat(1)*Vhat(-1)-1` only enlarges the parameter domain to the
required open set. The four Singular multiplier vectors multiply their
respective original generators to exactly 1, so each degree case is empty
over characteristic zero. This contradicts the assumed full pair.

## Checks and boundary

I ran the frozen exact checks at the candidate base:

```text
python3 .../astra-xhigh-20260926T013522Z/verify.py
Singular -q .../astra-xhigh-20260926T013522Z/equilibrium-certificate.sing
```

Both pass: symbolic identities, pole adapters, affine conjugacy, determinant
and coefficient adapters, plus four exact ideal certificates. These checks
support the algebraic steps; the uniform conclusion comes from the displayed
degree and ideal arguments, not sample parameters.

The conclusion excludes a complete same-array pair only under the specified
conditional profile and literal chart admission. It does not prove such a
profile must occur for a source map, nor cover another profile, `q>1`, global
integrality, W16 as a whole, or JC2. The next decisive falsifier is a specific
failed identity in either the exact membership transport/cancellation or one
of the four multiplier-vector identities; neither failed in this audit.
