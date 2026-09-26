# The uniform two-cubic J2 family fails both highest literal membership rows

25 September 2026. Exact characteristic-zero obstruction for the same-array
family in `continuation-family-j2-transfer-20260925`, retaining the original
marked coordinate `s` and arbitrary distinct marked roots `a,b`. Assume
`n>=2`, `p=4n`, `q=10n`, `w=6n+2`,

```text
R=(s-a)^3(s-b)^3,
A0=alpha*R^(2n),  B0=beta*R^(5n),
A1=p*alpha*(s-a)^M*(s-b)^M*H,
M=ceil((3n-3)/2),  deg(H)=12n-2-2M,  H(a)H(b)!=0,
A2=0,
B1=(5/2)*(beta/alpha)*R^(3n)*A1,
B2=(15/8)*(lambda*alpha^3/beta)*R^n*A1^2,
beta^2=lambda*alpha^5,
```

where `alpha,beta,lambda` are nonzero and `H` is monic. The displayed `G2`
from the source packet does not enter either membership row. No recentering is
made; `a,b` and the marked point `s=0` remain as given.

## Exact row conditions

With `u=1/s` and the frozen convention
`H^P_j=sum_(ell=j)^p (-1)^(ell-j) binom(ell,j)u^(2ell+j)A_(p-ell)(1/u)`
(and the identical `B` convention through `q`), the two requested rows are

```text
H^P_(p-2)(u) = u^(3p-6) A2(1/u)
                 -(p-1)u^(3p-4) A1(1/u)
                 +p(p-1)/2*u^(3p-2) A0(1/u),
H^Q_(q-2)(u) = u^(3q-6) B2(1/u)
                 -(q-1)u^(3q-4) B1(1/u)
                 +q(q-1)/2*u^(3q-2) B0(1/u).
```

Equivalently, define the ordinary polynomials

```text
K_P(s)=s^4*A2(s)-(p-1)s^2*A1(s)+p(p-1)/2*A0(s),
K_Q(s)=s^4*B2(s)-(q-1)s^2*B1(s)+q(q-1)/2*B0(s).
```

Then `H^P_(p-2)(u)=u^(3p-2)K_P(1/u)` and
`H^Q_(q-2)(u)=u^(3q-2)K_Q(1/u)`. Thus the exact respective conditions are
`deg_s(K_P)<=3p-2` and `deg_s(K_Q)<=3q-2`, including the zero-polynomial
case. These are exact iff conditions, not just necessary cap estimates.

## Uniform obstruction on the stated family

Here `deg(A0)=3p`, `lc(A0)=alpha`, `deg(A1)=3p-2`, and the first-layer top cap
gives `lc(A1)=p*alpha`. As `A2=0`, the coefficient of `s^(3p)` in `K_P` is

```text
-(p-1)*lc(A1) + p(p-1)/2*lc(A0)
= -p(p-1)/2*alpha != 0.
```

Therefore `deg(K_P)=3p`, exceeding the required `3p-2`; explicitly the
coefficient of `u^(-2)` in `H^P_(p-2)` is `-p(p-1)alpha/2`.

For the Q row, the source formulas and `beta^2=lambda*alpha^5` give

```text
deg(B0)=3q,      lc(B0)=beta,
deg(B1)=3q-2,    lc(B1)=q*beta,
deg(B2)=3q-4,    lc(B2)=30*n^2*beta.
```

The coefficient of `s^(3q)` in `K_Q` is consequently

```text
30*n^2*beta -(q-1)*q*beta + q(q-1)/2*beta
= -5*n*(4*n-1)*beta != 0,
```

so `deg(K_Q)=3q`, exceeding `3q-2`; the coefficient of `u^(-2)` in
`H^Q_(q-2)` is `-5*n*(4*n-1)beta`.

Hence the parameterized locus in this displayed family satisfying both rows
is empty for every integer `n>=2`, every `a!=b`, every admissible monic `H`,
and all nonzero characteristic-zero constants satisfying the stated
normalization. In fact each row separately fails, uniformly. For the frozen
sample `n=2,p=8,q=20,alpha=beta=1`, these leading terms are `-28*u^(-2)` and
`-70*u^(-2)`, matching the previously recorded fixed-jet calculation.

This also excludes every top-cap-compatible member with `A2=0` and the same
`R1`-forced `B1,B2` formulas, irrespective of the lower coefficients of
`A1` or the chosen marked roots. Allowing a nonzero `A2` can alter the `P`
row, and is outside this obstruction; no claim is made about such a coupled
choice. The result does not test `R_(D+2)`, later rows, chart admission,
source transfer, W16, or JC2.

## Verification and provenance

`verify_top_membership.py` uses exact SymPy rational-function algebra in
symbolic `n` to recompute both top-degree coefficients and confirms their
nonvanishing polynomials. It also checks the sample values. Source convention
and family inputs are frozen by `freeze.json`; the reviewed source packet and
its review remain unchanged.
