# Uniform q=2, e=1 intersection obstruction for even beta tails

25 September 2026. Author derivation, conditional on an admitted chart. The
result covers every polynomial even tail after the reviewed marked source
normalization; it does not establish that any such chart is admitted.

## Profile and normalization

Work in the q>1 cover field with

```text
X=w^2=u^-2,   Y=w^-3(c-beta(w)),   u=1/w,   T=C[u,c],
I_beta = image(C[X,Y]) intersect T.
```

The source field is `C(w^2,Y)`, properly contained in the cover field
`C(w,Y)=C(u,c)`. No use is made of `u` as a source coordinate.

For an actual q=2, e=1 chart, n=3. The reviewed exact-J residue condition is
`b_1=b_e=0`; the BGV profile requires a nonzero interior coefficient
`b_k`, `1<=k<3`. Hence `b_2!=0`. This also gives stabilizer gcd `g=1`, so
the remaining reviewed stabilizer conditions hold, regardless of higher
beta coefficients. These are necessary profile conditions only.

The reviewed marked source changes have beta action
`beta_new(W)=alpha^3 d beta(W/alpha)-W^3 h(W^2/a)`, with `alpha,d!=0`.
Thus they scale coefficients and add any element of `W^3 C[W^2]`. They
normalize `b_2` to 1 and remove every odd-degree tail. The even coefficients
of degree at least 4 cannot be removed by this action. Therefore every
profile with a nonzero even tail is marked-equivalent to

```text
beta(w)=w^2 a(w^2),   a(0)=1,   m=deg(a)>=1.
```

The condition `m>=1` is invariant under these marked changes. The residual
orbit `beta=w^2` (m=0) is outside this result.

For this normalization take `alpha=1`: the source change is
`Y_new=dY+h(X)` and the chart change is `c_new=d*c`. Both are polynomial
automorphisms. Re-expressing a source pair in `Y_new` preserves chart
regularity, and its source Jacobian is multiplied by `d^-1`. Thus existence
of a pair in the intersection with nonzero constant Jacobian transfers
between the original beta and its normalized beta.

## Exact intersection theorem

Assume `beta=w^2 a(w^2)` with `a(0)=1`, `m=deg(a)>=1`, and leading
coefficient `lambda!=0`. Regard `X` also as a formal variable and define

```text
H(X)=(a(X)^2-1)/X in C[X],   F=Y^2-H(X).
```

Then the exact intersection is

```text
m=1:  I_beta = C[F, F*Y, F*Y^2];
m=2:  I_beta = C[F];
m>=3: I_beta = C.
```

In particular, every `P,Q in I_beta` has source Jacobian either zero or
nonconstant. It cannot be a nonzero constant.

### Proof and cancellation control

Put `t=u^-2=X`. The substitutions become

```text
Y = u D(t,c),       D(t,c)=t^-1*c-a(t),
F = t^-1 - 2*t^-2*a(t)*c + t^-3*c^2.
```

`X` and `F` are even Laurent polynomials in `u`; `Y` is odd. Every source
polynomial has a unique decomposition
`P=A(X,F)+Y B(X,F)`, with `A,B in C[X,F]`, because
`Y^2=F+H(X)` is monic quadratic. Thus negative even and odd powers of `u`
cannot cancel each other.

For a nonzero Laurent polynomial in `t` over `C[c]`, let `deg_t` be its
largest exponent of `t`. A term `t^r` is regular in `u` exactly when `r<=0`;
for the odd part, `u*t^r` is regular exactly when `r<=0` as well.

If `m>=2`, then `deg_t(F)=m-2` with leading coefficient `-2*lambda*c`,
and `deg_t(D)=m` with leading coefficient `-lambda`. For any nonzero
`A=sum a_ij X^i F^j`, the largest possible exponent is

```text
D_A = max_(a_ij!=0) (i+(m-2)j).
```

At that exponent, tied monomials contribute distinct powers `c^j`, since
for fixed `D_A,j` the index `i` is determined. Their coefficient cannot
cancel. Hence this displayed maximum is the actual degree. The same argument
applies to `B`. Every nonzero `B` has `deg_t(B)>=0`, so
`deg_t(YB)=m+deg_t(B)>0`; its leading odd power is a pole. It follows that
regularity forces `B=0`. For `A`, regularity means `D_A<=0`. If `m=2`,
this is exactly `A in C[F]`; if `m>=3`, it forces `A` to be constant.
Conversely these stated elements are regular. This proves the m=2 and m>=3
cases.

For `m=1`, write `a(t)=1+lambda*t`. Then

```text
F=t^-1*(1-2*lambda*c)-2*t^-2*c+t^-3*c^2,
D=t^-1*c-1-lambda*t.
```

The leading coefficient of `F` is the nonconstant affine polynomial
`rho(c)=1-2*lambda*c`, at exponent `-1`; `D` has leading coefficient
`-lambda` at exponent `1`. For `A=sum a_ij X^iF^j`, the leading exponent is
`max(i-j)`. When indices tie, their leading coefficients are distinct
powers `rho(c)^j`, linearly independent over `C`; thus there is no hidden
leading-term cancellation. Therefore `A` is regular exactly when every
monomial has `i<=j`, which gives `A in C[F,XF]`. Likewise `YB` is regular
exactly when every monomial of `B` has `i<j`, equivalently
`B in F*C[F,XF]`. Even/odd separation then gives

```text
I_beta = C[F,XF] + FY*C[F,XF].
```

Here `H=2*lambda+lambda^2*X` and
`FY^2=F^2+2*lambda*F+lambda^2*XF`, so
`C[F,XF]=C[F,FY^2]`. This yields
`I_beta=C[F,FY,FY^2]`, including the reviewed `w^2+lambda*w^4`
packet as its m=1 case.

### Jacobian consequence

For `m=2`, any two elements of `C[F]` have dependent differentials, so their
Jacobian is zero. For `m>=3`, both elements are constant. For `m=1`,
`F=Y^2-lambda^2*X-2*lambda` is a nonempty smooth curve because
`F_X=-lambda^2!=0`. Every element of `C[F,FY,FY^2]` restricts to a constant
on `F=0`. Thus `dP` and `dQ` both annihilate its tangent line, and
`Jac_(X,Y)(P,Q)` vanishes along this curve. In all cases it cannot equal
`kappa in C*`.

The chart chain rule is consistent with the exact q>1 formula:
`Jac_(u,c)(X,Y)=-2`, so a source Keller pair would pull back to chart
Jacobian `-2*kappa`. The intersection theorem rules such a pair out for
the stated even-tail class, conditional on an actual admitted chart.

## Scope

This is an all-degree theorem for the marked q=2, e=1 beta class with at
least one non-removable even tail, not a check of finitely many beta degrees.
It does not handle the marked orbit `beta=w^2`, prove chart admission, or
establish a source-wide q>1 exclusion, W16 closure, or a JC2 conclusion.
The derivation uses no CAS.
