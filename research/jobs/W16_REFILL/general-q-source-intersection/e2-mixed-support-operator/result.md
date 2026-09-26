# e=2 mixed beta support: first lower-row operator

Disposition: **genuine narrowing; no incompatibility proved at this row**.
This is conditional on an already admitted chart and keeps the original source
coefficients fixed. It neither identifies the Kummer cover with the source
nor transfers a q=1 recurrence.

## Setup

Let q>1, e=2, n=q+2, and let

```text
x = w^q,  y = w^(-n)(c-beta(w)),
T = C[u,c],  u=w^(-1),  beta(w)=sum_(k>=1) b_k w^k.
```

Use one actual source polynomial
`F(X,Y)=sum_(j=0)^D f_j(X)Y^j`, with `f_j` in `C[X]`. Its chart image
has coefficient rows

```text
H_l,F(w) = sum_(j=l)^D binom(j,l) f_j(w^q)
             (-beta(w))^(j-l) w^(n(D-j)).
```
Membership in `T` requires each row to have degree at most `nD`. The exact
Jacobian residue condition gives `b_2=0`; the other beta coefficients remain
those of this same chart. Legal marked scalings multiply each coefficient by
a nonzero scalar, and the marked shear changes only degrees `n+qZ>=0`.
Thus the residue support and the conditions below degree `n` cannot be
normalized away by the permitted stabilizers.

## First lower row, separated by residue

The first row below the top row is exactly

```text
H_(D-1),F(w) = f_(D-1)(w^q) - D w^n beta(w) f_D(w^q).
```

**Erratum (26 September 2026).** The displayed row has the factors of `w^n`
on the wrong terms. From the defining formula for `H_l,F`, the correct row is

```text
H_(D-1),F(w) = w^n f_(D-1)(w^q) - D beta(w) f_D(w^q).
```

Accordingly, the residue convolution and cancellation conclusions immediately
following the earlier display (which used exponents `q*a+n+k` and put
`f_(D-1)(w^q)` in residue zero) are invalid and must not be used. The corrected
coefficient of `w^s` in the correction term is
`-D * sum_{a,k : q*a+k=s} A_a b_k`; the first term is supported at exponents
`n+q*m`. No replacement residue exclusion is asserted here. See the
26 September full-system checkpoint for a formulation that uses the defining
`H_l,F` operator and does not rely on the old first-row calculation.

Write `f_D(X)=sum_(a>=0) A_a X^a`. For each residue `s mod q`, the
coefficient at `w^s` from the correction term is

```text
-D * sum_{a,k>=1 : q*a+n+k=s} A_a b_k.
```
Since `n congruent 2 mod q`, beta residue `r=k mod q` contributes only to
row residue `s congruent 2+r mod q`. The term `f_(D-1)(w^q)` lies solely in
residue 0. Therefore for every `s` not congruent to 0, the displayed
convolution must vanish whenever `s>nD`; it cannot be repaired by
`f_(D-1)`. For `s congruent 0`, the correction can only be canceled by the
same source coefficient array `f_(D-1)` (and only at exponents divisible by
q). These are exact coefficient equations, not separate choices of arrays
for different beta residues.

Equivalently, for each `r`, the potentially forbidden tail is the part above
`nD` of

```text
-D w^n ( beta_(r)(w) f_D(w^q) ),
 beta_(r)(w)=sum_(k congruent r mod q) b_k w^k.
```
For `r != q-2`, this tail must vanish on its residue classes. For `r=q-2`,
its residue is 0 and cancellation is possible only against the fixed
`f_(D-1)(w^q)`. If multiple beta residues occur, these equations are all
simultaneous constraints on the one `f_D`; no independent coefficient array
has been introduced.

## What this does and does not decide

Two nonzero beta residue classes produce distinct residue equations, but
that fact alone is not an incompatibility: the common `f_D` may annihilate
both tails, and for bounded beta support and sufficiently low-degree `f_D`
the degree cutoff can make a tail condition vacuous. Also the same two actual
outputs P,Q have different fixed coefficient arrays and are coupled by
`J_(x,y)(P,Q)=kappa`; this first row by itself supplies no demonstrated
identity contradicting that Jacobian. Consequently this operator is a
uniform necessary condition, not a source-class exclusion or a construction.

The remaining discriminator is to combine these residue-tail equations for
all rows and both unchanged arrays of P,Q with the exact source Jacobian,
while retaining every admitted beta profile and stabilizer. No conclusion
about existence follows from the first row alone. In particular the present
result does not assign independent arrays to beta residues, call residue
compatibility a contradiction, or use q=1 same-field formulas.
