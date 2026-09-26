# Generic-q terminal adapter check and retained lowest Jacobian row

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: the q=1
terminal adapter is not obtained from the currently reviewed terminal
source theorem; the exact source-array discriminator for q>1 remains the
full H system together with a q,e-dependent Jacobian tower. No actual
compatible Keller pair or generic-q exclusion is produced.

**Correction to the capsule coefficient conversion:** direct substitution in the
actual chart gives `A_l(u)=u^(nD) H_(l,F)(u^(-1))`, hence
`A_l(1/w)=w^(-nD)H_(l,F)(w)`. This corrects the reciprocal exponent in the
previous capsule text. The corresponding (G_q) equation is unchanged when
`U_l,V_l` are defined with these corrected negative powers. For example,
`F=y^D` has `H_(D,F)=1` and pullback coefficient `A_D=u^(nD)`, fixing the
sign unambiguously.

## Why the q=1 adapter does not follow

Keep a single unchanged pair `P,Q in C[x,y]`, its nonzero source Jacobian
`kappa`, and the actual admitted chart

```text
x=w^q,  u=w^(-1),  c=w^(q+e)y+beta(w),  n=q+e.
```

For each unchanged source output `F=sum_(j=0)^D f_j(x)y^j`, its complete
source-membership test is

```text
H_(l,F)(w) = sum_(j=l)^D binom(j,l) f_j(w^q)
                (-beta(w))^(j-l) w^(n*(D-j)),
 deg H_(l,F) <= n*D  (0<=l<=D).
```
These are conditions relative to the actual q-chart. The reviewed terminal
adapter uses the top rows and exact source Jacobian to give, after lawful
target shears, source degrees `p=d*h`, `s=d*k`, `gcd(h,k)=1`, `h,k>=2`,
leading coefficients `alpha*rho^h`, `gamma*rho^k`, and `G=gcd(d,deg rho)>=3`.
For the actual chart it further yields only `q*deg(rho)<=n*d`. None of these
conclusions supplies an actual q=1 chart or identifies `w` with a source
coordinate. The numerical terminal conditions do not even force q=1: the
necessary values `q=2,e=1,d=3,deg(rho)=3,h=2,k=3` obey `qR<=nd` and `G=3`.
The admitted pure profile `beta=w^2` also survives the reviewed q>1
necessary beta-profile restrictions. These are surviving necessary data,
not a claimed full H-array witness.

Thus the full lower H rows must still be eliminated on the same q>1 source
arrays to get a contradiction. They cannot be replaced by a q=1 recurrence
unless an actual q=1 chart and that recurrence's other hypotheses are
proved for this same pair. The chart label q is not an output coefficient
that a target shear changes.

## Lowest exact Jacobian row in the same arrays

Write the actual pullbacks as
`P_hat=sum_i A_i(u)c^i`, `Q_hat=sum_j B_j(u)c^j`. Chain rule in the
unchanged chart gives the polynomial identity

```text
J_(u,c)(P_hat,Q_hat) = -q*kappa*u^(e-1).
```
Consequently the actual lowest coefficient row is

```text
A_0'(u) B_1(u) - A_1(u) B_0'(u) = -q*kappa*u^(e-1),
```
with every higher c-row equal to zero. It retains the factor q and the
order e-1. In source arrays, put

```text
U_l(w)=w^(-n*deg_y(P)) H_(l,P)(w),
V_l(w)=w^(-n*deg_y(Q)) H_(l,Q)(w),  l=0,1.
```
Then `A_l(1/w)=U_l(w)` and `B_l(1/w)=V_l(w)`, so the same lowest row is
exactly

```text
U_0'(w) V_1(w) - U_1(w) V_0'(w) = q*kappa*w^(-(e+1)).    (G_q)
```
The displayed `U,V` remain binomial beta-mixtures of the original source
coefficients `f_j(w^q)` with the actual n; they are not independent cover
coefficients. Equation (G_q), every higher determinant row, and every H
bound are necessary on the same arrays. For q>1 or e>1, (G_q) is not the
selected q=1 terminal recurrence: both its scalar and pole order differ.

This advances the capsule only to an exact localization of the missing
elimination. The equations above give no contradiction for arbitrary
admitted q,e,beta, and the surviving terminal arithmetic is not a full
compatible array. Therefore the requested generic-q incompatibility and
the q=1-hypothesis implication both remain open. No cover/source field
identification, profile transfer, source replacement, or determinant
normalization is used.

**Next discriminator:** eliminate (G_q), the remaining exact determinant
rows, all H_(l,F) bounds, and the source lower Jacobian row on an actual
q>1 terminal array, or prove actual q=1 admission in the unchanged source
frame before invoking a q=1 consumer.
