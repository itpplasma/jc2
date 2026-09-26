# e=2 mixed support: same-source operator and residual block

Disposition: **precise block, with a chart-profile narrowing**. The full
same-array membership/Jacobian system has been put in exact finite form, but
no elimination or compatible source pair is obtained. This is conditional on
one actual admitted q>1 chart for the unchanged source pair.

## Exact reduction on the original arrays

Write `n=q+2`, `x=w^q`, `y=w^(-n)(c-beta(w))`, with
`beta(w)=sum_{k>=1} b_k w^k` and `b_2=0`. For either unchanged source output
`F(x,y)=sum_{j=0}^D f_j(x)y^j`, define, for every `0<=ell<=D`,

```text
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^q)
                 (-beta(w))^(j-ell) w^(n(D-j)).
```

The exact source-membership condition is `deg_w H_(ell,F)<=nD` for every
row. Indeed the coefficient of `c^ell` in the pullback is
`A_ell(1/w)=w^(-nD) H_(ell,F)(w)`, so these inequalities are equivalent to
all coefficients lying in `C[u]`. This uses the same `f_j` at every beta
residue. In particular, both endpoint rows are retained:

```text
H_(D,F)   = f_D(w^q),
H_(0,F)   = sum_(j=0)^D f_j(w^q)(-beta(w))^j w^(n(D-j)).
```

For the two actual arrays P,Q, let their pullbacks be
`A=sum_i A_i(u)c^i` and `B=sum_j B_j(u)c^j`. The full determinant identity
`J_(u,c)(A,B)=-q*kappa*u` is equivalent to

```text
sum_(i+j=t+1) (j A_i' B_j - i A_i B_j') = 0,       1<=t<=deg_c(A)+deg_c(B)-1,
A_0' B_1 - A_1 B_0' = -q*kappa*u.                 (t=0)
```

Rows beyond the displayed upper index vanish identically. Thus the top
Wronskian endpoint and the nonzero bottom endpoint are both imposed, along
with every H row for P and Q. No cover-coordinate constant-Jacobian equation
is substituted for the source determinant, and `K_source=C(w^q,y)` remains a
proper subfield of `K_cover=C(w,y)` for q>1.

## Profile consequence and its limit

For any admitted e=2 chart, let
`g=gcd(q,{q+2-k : b_k!=0})`, using all nonzero beta terms, and use the
reviewed admission conditions `gcd(g,e)=1` and `g=1 or e>=g+1`. If `g>1`,
then `g` is odd and at least 3, while `e>=g+1>=4`, contradicting `e=2`.
Therefore every such chart has `g=1`. Together with `b_2=0` and nonempty
interior support, this restricts the whole profile but does not exclude mixed
residues. For example, at `q=3`, `beta=w+w^3` has `n=5`, interior support
`{1,3}`, two residues modulo 3, and `g=gcd(3,4,2)=1`. This is only a
necessary-profile witness; it is not a pullback of a Keller pair. It shows
why distinct residues cannot themselves be used as a contradiction.

The actual missing implication is now precise: show that for every admitted
e=2 profile with `g=1`, no *same* pair of source arrays can satisfy all H
degree bounds and the complete Wronskian tower with `kappa!=0`, or exhibit a
complete compatible pair that also lies in the original source field. The
first-row condition alone cannot do this: its corrected formula is
`H_(D-1,F)=w^n f_(D-1)(w^q)-D beta(w)f_D(w^q)`, and residue tails constrain
one shared `f_D`; they are not independently selectable arrays.

## W16 discriminator

For `W16_INTEGRALITY`, the next discriminator is the joint all-row elimination
on the terminal source profile from the reviewed adapter: after lawful
shears, `deg_y P=d h`, `deg_y Q=d k`, `gcd(h,k)=1`, `h,k>=2`, common leading
factor `rho`, and `G=gcd(d,deg rho)>=3`; also retain the actual chart bound
`q deg(rho)<= (q+2)d`. Couple these source constraints to the complete H
rows and both determinant endpoints. A contradiction would exclude this
actual chart class; a compatible full source array would falsify that
exclusion route. No q=1 recurrence or cover-field equality is available.

For `W16_SCOPE_ASSEMBLY`, this is one candidate chart-exclusion arm in the
source-complete alternatives: prove that every hypothetical noninverse has
at least one actual record meeting a reviewed excluded-chart theorem, or use
a direct whole-source invariant, or separately exclude `r=1` and `r>=2`
while retaining mixed q_i on the same P,Q. The present e=2 reduction proves
none of those terminal disjunctions and does not require adding reciprocal
integrality to direct chart exclusion. The source/cover inclusion, actual
missing-prime identity, and polynomial termination remain part of every
eventual source theorem.

No computation or finite truncation is used. This result is an exact
reduction and scoped block, not a proof of W16 or an admission theorem.
