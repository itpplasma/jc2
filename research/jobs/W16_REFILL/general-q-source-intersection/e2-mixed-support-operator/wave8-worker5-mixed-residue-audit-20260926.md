# Wave 8 worker 5: mixed-residue lower-row audit

Base: `da0d187541b33bd1bb76cbef7d55369e29ca22f3`.
Consumer: `W16_SCOPE_ASSEMBLY`.

For `F=sum_j f_j(X)Y^j`, the first lower membership row for `q>1`, `e=2`,
`n=q+2` is

```text
H_(D-1)=w^n*f_(D-1)(w^q)-D*beta(w)*f_D(w^q).
```

Writing `f_D=sum_a A_a X^a`, `f_(D-1)=sum_m C_m X^m`, the shared-array
coefficient equations above the degree bound are

```text
1_(s == n mod q)*C_((s-n)/q) = D*sum_(q*a+k=s) A_a*b_k.
```

Only residue `n mod q` can be canceled by the correction polynomial; every
other residue requires its own convolution tail to vanish. This does not make
two nonzero beta residues incompatible by itself. The admissible profile
`q=3,n=5,beta=w+w^3`, with `F=Y`, has both lower rows within degree `5` and
supplies a same-array membership witness. It is not a complete Keller pair:
the two-output exact-J rows must still be imposed on unchanged `P,Q`
coefficients (`A0'B1-A1B0'=-q*kappa*u`, with every higher c-row zero).

Disposition: no residue-only contradiction, no full compatible pair, and no
source exclusion. Next couple every membership and exact-J row with top
support on the same source arrays. This supplements the existing specific
`q=2,beta=w` lower-row test without assigning independent arrays by residue.
