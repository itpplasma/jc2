# Global elimination of the aligned repeated-root Euler stratum

26 September 2026. **Scoped exact no-go** for `W16_INTEGRALITY`; no parent
promotion. Worktree base: `8f80d6be36f361b5f86190bea776a5c936a6eca6`.

## Claim

For the exact aligned profile

```text
(d,h,k)=(3,2,3), p=6, q=9, w=5, D=13,
r=s^6, A0=s^12, B0=s^18, lambda=1, G0=gamma*s^10, gamma!=0,
```

there is no unchanged pair `P,Q in I=C[s,t] intersect C[u,c]`, with
`deg_t(P,Q)=(6,9)`, those leading coefficients, full power support
`deg_t(Q^2-P^3)=5`, and actual source Jacobian `J(P,Q)=kappa in C*`.
Both bottom endpoints are part of this Jacobian identity. In the exact
all-pivot criterion of the membership/end-row rank result, every maximal-minor
patch therefore has empty intersection with `tau*kappa!=0` after imposing this
aligned profile and its Euler row. This includes specializations where any
chosen pivot minor vanishes: the argument is global over every permitted P,
so it does not select or assume a generic pivot.

## Proof

Write `x=s` and form from this same pair the normalized polynomial vector
field

```text
E=F d_s+G d_t,
F=(2*P*Q_t-3*Q*P_t)/kappa,
G=(3*Q*P_s-2*P*Q_s)/kappa.
```

The exact Keller identity gives `E(P)=2P`, `E(Q)=3Q`, and
`F_s+G_t=5`. Differentiate the complete identity `Q^2-P^3=W`, retaining
`kappa!=0`; the leading coefficient equations give

```text
F=a(s)*t+b(s),   G=-a'(s)*t^2/2+(5-b'(s))*t+c(s),
a(s)=C*s^4, C=-13*gamma/kappa, hence C!=0.
```

Literal membership gives the required chart identities directly; no
invariance of I under E is assumed. Put `(u,chi)=(1/s,s+s^3*t)`. Since
`P,Q` are in `C[u,chi]`, their t-derivatives satisfy
`P_t=u^-3*P_chi` and `Q_t=u^-3*Q_chi`. Therefore

```text
u^3*F=(2*P*Q_chi-3*Q*P_chi)/kappa in C[u,chi].
```

Using `t=u^3*chi-u^2` and `F=C*s^4*t+b(s)`, this reads
`C*(u^2*chi-u)+u^3*b(1/u)`. Thus `u^3*b(1/u)` is a polynomial in u,
which forces `deg b<=3`; write `b=sum_(j=0)^3 b_j*s^j`.

For the other chart restriction, the chain rule gives
`J_(u,chi)(P,Q)=-kappa*u`, since `J_(s,t)(u,chi)=-s`. Solving the two
identities `E(P)=2P`, `E(Q)=3Q` in chart coordinates gives

```text
E(chi)=(3*Q*P_u-2*P*Q_u)/J_(u,chi)
      =(2*P*Q_u-3*Q*P_u)/(kappa*u) in u^-1*C[u,chi].
```

This follows from the actual membership rows and the actual Jacobian.
Direct substitution into `E(chi)=F*(1+3*s^2*t)+s^3*G`, with
`G=-a'*t^2/2+(5-b')*t+c(s)`, shows that its `chi^0` coefficient is

```text
2*a/s^2-a'/(2*s)-2*b+s*b'-5*s+s^3*c(s).
```

It must belong to `u^-1*C[u]`, whose Laurent powers of s are at most one.
For `a=C*s^4` the first two terms cancel. In `-2*b+s*b'`, only the
`b_3*s^3` term has degree above one; all terms of `s^3*c(s)` also have
degree above one. Their cancellation therefore forces `c(s)=-b_3`
identically. No membership row or endpoint is dropped.

At any zero of E, the eigenfunction equations force `P=Q=0`; differentiation
then shows that `DE` has eigenvalues 2 and 3 and determinant 6. For `s!=0`,
solving `F=0` gives `t=-b/a`. Substitution in G has numerator
`N=a^2*c+a*b*b'-5*a*b-a'*b^2/2=C*s^3*q(s)`. Thus its zero condition
for `s!=0` is exactly `q(s)=0`, where

```text
q=b3^2*s^6+(-C*b3+b2*b3)*s^5-5*b3*s^4
  -(5*b2+b0*b3+b1*b2)*s^3
  -(5*b1+2*b0*b2+b1^2)*s^2-(5+3*b1)*b0*s-2*b0^2.
```

At every nonzero root rho of q, the equilibrium determinant identity is
`-q'(rho)/rho=6`; in particular all such roots are simple.

If `b0!=0`, q has no zero at zero. If its degree n were at least three,
`q'+6s` (degree at most n-1) would vanish at its n distinct roots, an
impossibility. For degree two the same identity forces `q'+6s` to vanish
identically, hence `b1=-5/3`, `b2=0`, and `2*q2+6=100/9+6=154/9!=0`, a
contradiction. For degree one, the coefficient equations give
`(b1,b2)=(0,0)` or `(-5,0)`; the equilibrium determinant is respectively
`-25/2` or `-50`, not 6. Degree zero is impossible from the displayed
coefficients. Therefore `b0!=0` cannot occur.

Now let `b0=0`. The determinant identity also rules out `q` identically
zero, since at every nonzero s its F-zero point would be an equilibrium with
determinant 6 whereas `-q'/s=0`. Thus `q=s^2 R` with nonzero R. On the
full repeated-root fibre `s=0`, E restricts to
`((5-b1)*t-b3) d_t`. If `b1=5,b3=0`, this whole line is equilibria with
determinant zero. If `b1=5,b3!=0`, the restricted polynomial eigenfunction
equations have no nonzero polynomial solutions, forcing `s|P,Q` and hence
`s|J(P,Q)`, contrary to kappa nonzero. Otherwise there is an equilibrium
on that fibre, whose two eigenvalues imply `b1 in {2,3}`. Put beta=b1.
Factoring `q=s^2 R`, every nonzero root of R is simple and satisfies
`-s*R'(s)=6`. If `n=deg R>=1`, the degree-<n polynomial
`s*R'+6-n*R` vanishes at all n roots and is identically zero. At zero this
gives `6=n*R(0)=-n*beta*(beta+5)<0`, contradiction. Thus R is constant;
the coefficients of `s^6` and `s^3` force `b3=b2=0` (and `c=0`).

The only remaining field is

```text
E=beta*s*d_s+(5-beta)*t*d_t
  +C*s^3*t*(s*d_s-2*t*d_t), beta in {2,3}, C!=0.
```

Set `L=5+2*beta`, `z=s^3*t`, `w0=L+C*z`, `U=s/w0`, and
`V=t*w0^2`. Direct differentiation gives `E(U)=beta*U`,
`E(V)=(5-beta)*V`, and `J(U,V)=L`. Since `L!=0`, these are formal
coordinates at the origin, with inverse
`s=L*U/(1-C*U^3*V)`,
`t=V*(1-C*U^3*V)^2/L^2`. In these coordinates the weight-beta formal
eigenspace is exactly `C*U`: the positive coprime weights are 2 and 3,
and the only nonnegative solution to `beta*i+(5-beta)*j=beta` is
`(i,j)=(1,0)`. The polynomial output of weight beta (P if beta=2, Q if
beta=3) must therefore satisfy `w0*P=c0*s` or `w0*Q=c0*s`, with
`c0!=0`. This is impossible because the nonconstant `w0` is coprime to s
and cannot divide `c0*s`. This exhausts both cases for b0 and proves the claim.

## Patch implication and boundary

The reviewed rank criterion expresses the full same-pair system as the union
of the opens `Delta_I!=0`, with the exact compatibility minors and
`Delta_I*N_tau*N_kappa*Hprofile!=0`. Its full-column-rank proof holds for
every allowed P, including `s=0` root multiplicity and vanishing of any
particular pivot. Any point on any such open reconstructs the complete Q,
then W and every power/Jacobian row, and retains literal membership and
both actual endpoints. It would consequently be a pair ruled out above.
Therefore every patch open is empty on the strict nonzero-J aligned stratum;
no patch is privileged, and vanishing of one Delta merely leaves the other
rank patches available. This is a global proof of emptiness, not a claimed
separate Groebner unit certificate for each patch.

This excludes only the displayed q=1 aligned repeated-root quartic profile.
It supplies no chart admission, transfer to another source or q>1 chart,
literal target-ring integrality, universal W16 conclusion, or JC2 result.
