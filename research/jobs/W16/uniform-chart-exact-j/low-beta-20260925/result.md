# Low-beta q=1 obstruction in the constant common-factor (2,3) profile

25 September 2026. Scoped coefficient obstruction for one permitted q=1
chart class. This packet neither selects such a chart for every source nor
claims that an actual Keller pair in the stated profile exists.

## Theorem and scope

Take an actual admitted q=1 chart, conditional on the per-prime source
adapter, with

```text
S=C[s,t],  T=C[u,c],  u=s^(-1),  c=s^3*t+beta(s),
beta(s)=s+lambda*s^2,  lambda in C*,  I=S intersect T.
```

This is an admitted chart class: q=1, e=2, n=3, and beta has nonzero
interior coefficients below degree n. Its beta is genuinely outside the
beta=s orbit of the marked source/chart group. For q=1,n=3 that group's
action scales each beta coefficient below degree 3 by a nonzero scalar and
adds only a term in W^3 C[W]. Thus the nonzero degree-2 coefficient remains
nonzero. The literal-target stabilizer is a subgroup of this marked group,
so it cannot remove the obstruction. No unmarked source automorphism is
being assumed or classified.

Let P,Q in I have t-degrees 2 and 3, respectively, and suppose their top
coefficients are constants A,D in C*. Then

```text
Jac_(s,t)(P,Q) is not a nonzero constant.
```

The same holds with the two outputs exchanged. Equivalently, the constant-r
terminal leading profile

```text
P = A*t^2 + lower t-terms,   Q = D*t^3 + lower t-terms
```
has no nonzero exact-J coefficient solution satisfying the full chart
membership rows, for every lambda in C*. Here “constant-r” means the common
leading factor r(s) from the reviewed q=1 exact-J reduction is constant, in
the d=1,h=2,k=3 profile. This is a one-profile obstruction only.

For the inverse chart map

```text
iota(u,c)=(s,t)=(u^(-1),u^3*(c-beta(u^(-1))))
```

the full identity is

```text
Jac_(c,u)(P o iota,Q o iota)=kappa*u,
```
when Jac_(s,t)(P,Q)=kappa. It is equivalent to the source identity because
q=1 gives the same function field. The beta derivative does not alter this
Jacobian factor.

## Exact membership rows and the beta coefficient

For F(s,t)=sum_(j=0)^m f_j(s)t^j, chart membership is equivalent to all
rows

```text
H_(ell,F)(s) = sum_(j=ell)^m binom(j,ell)
                 f_j(s)*(-beta(s))^(j-ell)*s^(3*(m-j)),
deg_s(H_(ell,F)) <= 3*m,             0 <= ell <= m.
```

These are the full q=1 intersection criterion, not the beta=s generator
description. For a general degree-m output, the first lower row is

```text
H_(m-1,F) = s^3*f_(m-1) - m*s*f_m - m*lambda*s^2*f_m,
deg_s(H_(m-1,F)) <= 3*m.
```

The degree-2 beta term is therefore present in the first forced membership
row. Since q=1, it shares the same exponent lattice as the s^3*f_(m-1) row;
there is no residue-class separation that would forbid cancellation. It also
enters every lower row through the displayed powers of beta.

Write the exact profile as

```text
P=A*t^2+b(s)*t+c(s),
Q=D*t^3+e(s)*t^2+f(s)*t+g(s).
```

All seven membership rows are

```text
P: H_2=A,                                  deg H_2 <= 6,
   H_1=3*s^3*b-2*beta*A,                  deg H_1 <= 6,
   H_0=s^6*c-s^3*beta*b+beta^2*A,         deg H_0 <= 6;

Q: H_3=D,                                  deg H_3 <= 9,
   H_2=3*s^3*e-3*beta*D,                  deg H_2 <= 9,
   H_1=s^6*f-2*s^3*beta*e+3*beta^2*D,     deg H_1 <= 9,
   H_0=s^9*g-s^6*beta*f+s^3*beta^2*e-beta^3*D, deg H_0 <= 9.
```

The P,H_1 row gives deg(b)<=3. The P,H_0 row then gives deg(c)<=2 and,
writing b=b_0+b_1*s+b_2*s^2+b_3*s^3 and c=c_0+c_1*s+c_2*s^2, its
degree-8 and degree-7 coefficients force exactly

```text
c_2=lambda*b_3,              c_1=b_3+lambda*b_2.       (M)
```

Thus the nonremovable lambda enters the source coefficient c, including at
the end row. No specialization of lambda was used. From the Q rows, once
the exact-J first row below gives deg(e)<=3, H_1 gives deg(f)<=3 and H_0
gives deg(g)<=2. H_2 is retained as written; with these bounds its degree is
at most 6 and hence automatically at most 9.

## Full exact-J, power, and membership arrays

Direct expansion of Jac_(s,t)(P,Q)=kappa has its complete coefficient rows:

```text
t^3:  3*D*b' - 2*A*e' = 0;
t^2:  2*e*b' + 3*D*c' - 2*A*f' - b*e' = 0;
t^1:  f*b' + 2*e*c' - 2*A*g' - b*f' = 0;
t^0:  f*c' - b*g' = kappa.
```

The t^4 row is identically zero because A and D are constants. The first
nontrivial Jacobian row gives

```text
e = rho*b + E,       rho=3*D/(2*A) in C*,       E in C.
```

In particular deg(e)<=3, as used above. The identity has no omitted
coefficient rows because these are all powers from t^3 through t^0.

The complete leading-power difference is also finite in this profile. Put
mu=D^2/A^3 and

```text
P/t^2 = A+b*z+c*z^2,
Q/t^3 = D+e*z+f*z^2+g*z^3,       z=1/t.
```

Because a nonzero constant Jacobian makes P,Q algebraically independent,
the power difference is nonzero. Then

```text
(Q^2-mu*P^3)/t^6 = sum_(j=1)^6 pi_j*z^j,
pi_1 = 2*D*e - 3*mu*A^2*b,
pi_2 = e^2+2*D*f - 3*mu*A^2*c - 3*mu*A*b^2,
pi_3 = 2*D*g+2*e*f - 6*mu*A*b*c - mu*b^3,
pi_4 = f^2+2*e*g - 3*mu*A*c^2 - 3*mu*b^2*c,
pi_5 = 2*f*g - 3*mu*b*c^2,
pi_6 = g^2 - mu*c^3.
```

The constant row vanishes by the definition of mu. If the exact power
difference has cancellation order nu, its power rows are precisely
pi_1=...=pi_(nu-1)=0 and pi_nu != 0; the remaining displayed pi_j are the
full residual coefficients. The first exact-J row implies pi_1'=0, so
pi_1 is a scalar; if nu>=2, the first power row sets that scalar to zero.
The remaining power rows are beta-free as source identities; beta enters
them only through the complete membership restrictions above. The
contradiction below excludes all possible nu, so no cancellation-depth case
has been discarded.

## Exact row consequence

Using e=rho*b+E in the t^2 Jacobian row gives

```text
rho*b*b' + 2*E*b' + 3*D*c' - 2*A*f' = 0.               (J_2)
```

By membership, deg(f)<=3, so deg(f')<=2. Equation (M) gives deg(c')<=1.
If b had degree m>=2, the first term of (J_2) would have degree 2*m-1
with leading coefficient rho*m*b_m^2 != 0. The other terms have degrees at
most m-1, 1, and 2, respectively, so this leading term cannot cancel.
Therefore deg(b)<=1. Then b_2=b_3=0 and (M) gives c_1=c_2=0, so c is
constant and c'=0.

The final exact-J row is now `-b*g'=kappa`. Since kappa is assumed nonzero,
b is nonzero and divides a nonzero constant in C[s], hence b is constant.
The t^2 row then gives f'=0, and the t^1 row gives g'=0. This contradicts
the t^0 row. Every step is exact for arbitrary A,D,lambda in C*; the proof
does not specialize parameters or discard an output orientation. The full
power array cannot restore a solution to this already inconsistent subset
of the exact-J and all-membership rows.

## Comparison, limits, and first checkpoint

The nearest exact q=1 control is the reviewed n=3,beta=s intersection
`I=C[t,st,s^2*t,c]` and its arbitrary-jet family. That family satisfies
the complete membership rows and matches any fixed finite boundary-Jacobian
prefix, but its full source Jacobian is nonconstant. It is therefore not a
survivor of the exact-J rows above. The nearby strict-delay control at
beta=s satisfies a full power identity and every membership row with
Jacobian zero; it likewise cannot supply kappa!=0. These controls explain
why neither finite jets nor power plus membership alone settles this
profile.

The new narrowing is conditional on q=1,n=3,beta=s+lambda*s^2 and the
constant-r,d=1,h=2,k=3 leading stratum. It excludes no nonconstant r, no
d>1 profile, no other degree pair or beta class, and no q>1 chart. It does
not assert that every source has this chart, or that any source does. The
all-source chart selector remains separate.

**First checkpoint:** keep q=1,n=3,beta=s+lambda*s^2 with lambda!=0 and
extend the same full-row elimination to the first nonconstant common factor,
deg(r)=1, still at p=2,q=3. Parameterize the four P rows and four Q rows
before using exact J and the complete pi-array; the first discriminator is
whether the degree-7/8 terms in H_0(P) still force enough of c' to bound
the leading term of J_2. Do not normalize away lambda or transfer this
profile result to other admitted charts.

## Frozen input scope

The exact base, source hashes, and result-patch digest are recorded in the
adjacent `freeze.json`. The two modified strategy memos and all unrelated
untracked research files present at task start were left untouched.
