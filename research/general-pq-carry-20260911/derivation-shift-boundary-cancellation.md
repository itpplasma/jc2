# Derivation-normalizing shifts do not preserve original dicritical boundedness

12 September 2026. AUTHOR PROOF with exact symbolic replay. Original
unrestricted plane JC2 remains OPEN.

## Scope

The G1 interface often replaces a complete retained element `S` satisfying
`D_Q(S)=0` by `T~=Q+S`, so that `D_Q(T~)=1`. This note records an exact
boundary: boundedness of `T~` at a valuation does not imply boundedness of the
actual coordinate `Q`. The shift can cancel an actual `Q` pole.

## Parameter-uniform construction

For integers `n>=2`, `k,m>=1`, take the polynomial automorphism

```text
P=x+y^n,
Q=y+P^k,
J(P,Q)=1.
```

Adjoin `Y` with `Y^n=P` and set

```text
S=P^k+Y+lambda*P^(-m),  lambda in {0,1}.
```

At `y=infinity`,

```text
Y=y*(1+x*y^(-n))^(1/n),
S=Q+S_-,
S_- = sum_(j>=1) binom(1/n,j)x^j y^(1-nj) + lambda*P^(-m).   (1)
```

The polynomial part is exactly the actual Keller coordinate `Q`, and the
whole tail in (1) is retained. Since `S` is a function of `P` and `Y`,
`J(P,S)=0`, while

```text
T~=Q+S,  J(P,T~)=1.                                    (2)
```

For `n=beta*p` and `D=y^beta`, the canonical rows of (1) are explicitly

```text
R_1=...=R_(p-1)=0,
R_p = (x/n)y + lambda*1_(m=1),

R_(ell*p) = binom(1/n,ell)x^ell*y
             +lambda*1_(ell>=m)*binom(-m,ell-m)x^(ell-m),
```

with all other rows zero. Thus this control also passes the abstract
pre-scalar boundary and retains every later tail coefficient.

## Exact pole cancellation

Use birational coordinates

```text
P=u,  Q=xi-u^(-m),
y=xi-u^(-m)-u^k,
x=u-y^n.                                               (3)
```

The valuation `u=0` is a genuine divisorial valuation of the original plane
field, with residue field `C(xi)`. It has

```text
v(P)=1,  v(Q)=-m,
v(y)=-m, v(x)=-n*m,
dx^dy = dP^dQ = du^dx i.                                (4)
```

For `lambda=1`, the normalized shift is

```text
T~=Q+S = xi+u^k+u^(1/n),                               (5)
```

on the extension `Y^n=u`. Hence `P` and `T~` are bounded at `u=0`, and their
residue pair is `(0,xi)`, but the actual second target coordinate `Q` has a
pole. The determinant-one Laurent wedge/contact equations therefore hold for
the substituted pair `(P,T~)` without producing an original-plane dicritical
branch for `(P,Q)`.

The first failed implication is exactly

```text
v(P),v(T~)>=0 and (Pbar,T~bar) nonconstant,
J(P,T~)=J(P,Q)
    ==> v(Q)>=0,                                       (6)
```

which is false in (3)--(5). For `lambda=0`, the cancellation is absent; the
contrast isolates the role of the retained affine pole.

## Boundary

This is an automorphism control, not a residual two-ended source-normalized
Magnus branch or a JC2 counterexample. It does not refute the desired bridge
under its full hypotheses. It does show that any G1 proof must control the
actual `Q` and all affine poles before applying the derivation-normalizing
shift; positivity and contact for `(P,T~)` alone are insufficient.

Replay: `check_derivation_shift_boundary_cancellation.py`.
