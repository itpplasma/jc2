# Mixed-residue first-row check on unchanged coefficients

Disposition: **precise no-go for a first-row mixed-residue contradiction**. The
correct lower row gives simultaneous equations on one source coefficient
array, but two beta residues do not by themselves make those equations
incompatible. The full two-output exact-J system remains unresolved.

Let `q>1`, `e=2`, `n=q+2`, `x=w^q`,
`y=w^(-n)(c-beta(w))`, and
`F(X,Y)=sum_(j=0)^D f_j(X)Y^j`, where every `f_j` is the unchanged source
coefficient polynomial. From

```text
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^q)
                 (-beta(w))^(j-ell) w^(n(D-j)),
```

the first lower row is

```text
H_(D-1,F) = w^n f_(D-1)(w^q) - D beta(w) f_D(w^q).
```

Write `f_D(X)=sum_a A_a X^a`, `f_(D-1)(X)=sum_m C_m X^m`, and
`beta(w)=sum_(k>=1) b_k w^k`. For every exponent `s>nD`, membership is
exactly the single-array equation

```text
1_(s congruent n mod q) C_((s-n)/q)
    = D sum_(a>=0,k>=1; qa+k=s) A_a b_k.
```

(Here `C_m=0` outside its polynomial range.) The right side is evaluated
from the same `A_a` for every residue of `k`; it is not assigned independent
correction arrays. If `s` is not congruent to `n mod q`, the sum must vanish.
Only the residue `n mod q` can be canceled by `f_(D-1)`. In particular the
beta term has residue `k mod q`, not `n+k mod q`; the earlier shifted
convolution must not be used.

The admission restrictions do not remove the mixed-residue test case. For
`q=3`, `n=5`, and `beta=w+w^3`, one has `b_2=0`, nonempty interior support
`{1,3}`, and `g=gcd(3,5-1,5-3)=1`, consistent with the reviewed necessary
e=2 profile conditions. Legal marked scaling leaves both terms nonzero, and
the legal marked shear only changes degrees `n+qZ`; neither changes these
low terms. This is a profile witness, not a claim that an actual Keller chart
with this beta exists.

For this profile, the unchanged single source polynomial `F=Y` has `D=1`,
`f_1=1`, `f_0=0`. Its two rows are `H_(1,F)=1` and
`H_(0,F)=-(w+w^3)`, both of degree at most `nD=5`. Thus the two beta residues
are simultaneously compatible with all membership rows for this one output;
the first lower row does not force a residue correction conflict. This does
not give a compatible pair: the second unchanged output must satisfy its own
full set of `H` bounds, and the actual source Jacobian must still hold.

For actual pullbacks `A=sum_i A_i(u)c^i`, `B=sum_j B_j(u)c^j`, retain the
complete determinant tower

```text
sum_(i+j=t+1) (j A_i' B_j - i A_i B_j') = 0,  t>=1,
A_0' B_1 - A_1 B_0' = -q*kappa*u,  kappa!=0.
```

No cover-field Jacobian is substituted. I have not eliminated the `H` rows
for both unchanged P,Q arrays against this tower and have not found a full
compatible pair. The precise remaining block is that same-array,
all-row, both-endpoint system. This result only rules out treating mixed
residue mismatch in the first lower row as an incompatibility proof.

Source paths: `research/jobs/W16_REFILL/general-q-source-intersection/e2-mixed-support-operator/result.md` (corrected row and prior residue error); `.../continuation-luna-lead3-20260926/result.md` (full `H` operator, stabilizer range, and Wronskian tower); `research/coord-20260926/proof-paths/w16-assembly.md` (consumer boundary and source/cover distinction).
