# q=2 subdiagonal recursion: exact next row and correction module

25 September 2026. This packet continues the conditional pure profile
`q=2,e=1,beta=w^2`, with `0<R<d`, `gcd(d,R)>=3`, `p=dh`, `s=dk`,
`gcd(h,k)=1`, and `a=alpha*rho^h`, `b=gamma*rho^k`. It uses the tracked
first-subleading result `d Z' +(rho'/rho)Z=0`; since `0<R<d`, `Z=0`.
It neither assumes an actual admitted chart nor identifies source and cover
fields.

## Exact next same-pair Jacobian row

Write

```text
P=aY^p + AY^(p-1) + CY^(p-2) + ...
Q=bY^s + BY^(s-1) + DY^(s-2) + ...
```

The coefficient of `Y^(p+s-3)` in `P_X Q_Y-P_Y Q_X` is exactly

```text
(s-2)a'D - p aD' + (s-1)A'B -(p-1)AB'
       + s b C' -(p-2)b'C = 0.                         (J_2)
```

No constant-J right hand side occurs at this positive degree. Put
`U=A/a`, `W=C/a`, `T=D/b`, and `lambda=rho'/rho`. From `Z=0`,
`B/b=(k/h)U`. Dividing (J_2) by `ab` and substituting these identities gives

```text
d W' + 2lambda W - (h/k)*(d T' + 2lambda T)
       + (k-h)/h * (d U U' + lambda U^2) = 0.           (R_2)
```

This is the exact recursion, with the actual `A` retained. In particular it
is a single affine linear differential equation for `W,T`, whose inhomogeneous
term is quadratic in `U`; it does not imply `A=0`, `B=0`, or an obstruction by
itself.

## Polynomial correction module, all root strata

Factor the nonconstant polynomial over `C` as
`rho=c prod_i (X-xi_i)^(m_i)`, where every `m_i>=1` and
`sum_i m_i=R`. This lists every repeated-root stratum, without a
squarefreeness assumption. For each root set `t_i=X-xi_i` and
`lambda=m_i/t_i + lambda_i^reg`, where `lambda_i^reg` is regular at `xi_i`.
The exact local polynomial-lift constraints are

```text
ord_xi_i(U) >= -min(h,k)*m_i  (both A and B polynomial),
ord_xi_i(W)   >= -h*m_i,       ord_xi_i(T) >= -k*m_i,
```

with `W=C/(alpha rho^h)` and `T=D/(gamma rho^k)`. These bounds are
necessary and sufficient for `A,B,C,D` to be polynomial at these roots;
polynomiality away from the roots is automatic. The local correction module
at this stratum is exactly the set of rational pairs `(W,T)` satisfying the
last two pole bounds and

```text
d W' + 2(m_i/t_i+lambda_i^reg)W
 - (h/k)*(d T' + 2(m_i/t_i+lambda_i^reg)T)
 = -(k-h)/h * (d U U' +(m_i/t_i+lambda_i^reg)U^2),
```

at every `xi_i`, together with regularity of the resulting `C,D` elsewhere.
Equivalently, globally it is the affine kernel of the displayed operator in
(R_2) on the polynomial-lift lattice. This is an exact module description for
each multiplicity partition `(m_i)`; it retains every partition of `R`,
including repeated roots. The `m_i/t_i` terms are essential: dropping them
would erase the rootwise recursion.

At `U=0`, the zero correction `(W,T)=(0,0)` belongs to the affine solution set. Nonemptiness for nonzero `U` remains unresolved.

## Exact intersection with whole-weight membership

For `E=C` of Y-degree at most `p-2`, and `E=D` of Y-degree at most `s-2`,
write `E=sum e_(a,j) X^aY^j` and
`C_(nu,E)(z)=sum_(2a-j=nu)e_(a,j)z^j`. The full q=2 membership intersection
is imposed on the same coefficients by

```text
(z+1)^ceil(nu/2) | C_(nu,E)(z) for every positive integer nu,
C_(nu,E)(-z)=(-1)^nu C_(nu,E)(z).
```

Thus the requested correction space is the preceding root-stratified
polynomial-lift kernel intersected with these two explicit whole-weight
subspaces (and the already established same conditions on `A,B`). This
intersection retains all repeated-root strata; it is not replaced by a finite
prefix of chart rows. The sharp individual coefficient ceiling is: for a
coefficient of Y-degree `j`, its X-degree is at most `j` for even `j`, and
at most `j-1` for odd `j`. For even `j`, the top value is attained by the
weight polynomial `(z^2-1)^(j/2)` at weight `nu=j`. For odd `j>=3`, the
value `j-1` is attained at `nu=j-2` by `z(z^2-1)^((j-1)/2)`; `a=j` is
impossible since the required root multiplicity at both `+1` and `-1` would
force degree at least `j+1`. The witness formula also covers `j=1`, where
`nu=-1` carries no positive-weight divisor condition. Apply the ceiling at
`j=p-2` for `C` and `j=s-2` for `D`.

## Result and boundary

The new exact row propagates the `A/B` relation to a forced affine correction
module for `C,D`. It supplies no obstruction: the module may intersect the
whole-weight subspaces, and no incompatibility for nonzero `U` has been proved.
In particular, no finite-root computation or control is promoted to a
full-array result. The precise unresolved bridge is to show that, for every
nonzero polynomial `A` satisfying its complete membership constraints and
`B=(k*gamma/(h*alpha))*rho^(k-h)A`, the affine module above has empty
intersection with the complete membership subspaces for `C,D` (or exhibit a
nonzero-`A` compatible point, then continue to subsequent rows).

Scope remains conditional on the stipulated q=2 chart and source terminal
profile. `C(X,Y),Y` are source polynomials; `rho` and `X` are source-side
profile data. `K_source=C(w^2,Y)` remains a proper subfield of
`K_cover=C(w,Y)`. This does not establish chart admission, a Keller pair, or
W16/JC2.
