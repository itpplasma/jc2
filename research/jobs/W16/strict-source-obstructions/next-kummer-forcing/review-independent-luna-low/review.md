# Independent Luna review: next Kummer forcing

Disposition: **PASS WITH SCOPE**.

## Frozen input and reproducibility

Reviewed at base commit `d9de6753627dde177fcb79b293289e8f2ed78125`. The author freeze hashes for `result.md`, `verify.py`, and `candidate.patch` match the files reviewed. The exact checker runs successfully:

```text
d=4: original forced row, parameterization, residue, mutant PASS
d=5: original forced row, parameterization, residue, mutant PASS
d=7: original forced row, parameterization, residue, mutant PASS
general symbolic inverse through L2 PASS
```

These are scoped substitution checks, not evidence that a full polynomial pair exists or that the all-d argument is proved by finite sampling.

## Independent reconstruction

For every integer `d>=4`, the declared profile has `p=2d`, `q=3d`, `R=s^(d+1)(s-1)^(d-1)`, `A0=R^2`, `B0=R^3`, `w=2d`, `D=4d`, and `delta=d-1`. It satisfies `D+delta=p+q-1`; the Kummer degree is `d` because `gcd(d,d+1,d-1)=1`.

With `v^d=(s-1)/s`, `s=(1-v^d)^(-1)` and `T=R^(1/d)=s^2 v^(d-1)`. Hence `K=C(v)` and direct differentiation gives `ds/T=d dv`, so first exactness indeed passes identically.

The moving-coordinate argument retains the same A-array. Since `xi=z*A^(-1/p)`, `V(xi)=0`. Dividing the delayed equation by `A G` gives `V(log E)=-2*kappa*z^delta*B/(A G)` for `E=G/A`. Using `B/A^(3/2)=(1+z^(4d)G/A^3)^(1/2)` and `z^delta A^(-1/2)=xi^delta A^(-1/p)`, the chain rule gives

```text
partial_s|xi E = (kappa/d)*xi^(delta+2)*partial_xi(1/z)
                 *(1+z^(4d)*G/A^3)^(1/2).
```

For `a=A1/A0`, `b=A2/A0`, series inversion yields

```text
1/z = 1/(T*xi) - a/p + L1*xi + L2*xi^2 + ...,
L1 = T*((p-1)*a^2/(2*p^2)-b/p).
```

The square-root factor starts at order `xi^(4d)`. Comparing coefficients therefore gives `e_delta'=-kappa/(d*T)`, `e_(delta+1)'=0` (the constant `-a/p` contributes no xi derivative), and `e_(delta+2)'=(kappa/d)*L1`. Since `delta+2=d+1`, this is precisely the next differential on the same A1,A2, and its coefficient differential must be exact in `K`. The stated L2 expression is consistent with series inversion through cubic order.

On the selected slice `A1=0,A2=A0`, `L1=-T/p`. Pullback gives

```text
T ds = x^(1-1/d)/(1-x)^4 dx,  x=v^d,
```

whose residue at `x=1` is the cubic Taylor coefficient `binom(1-1/d,3)=(d^2-1)/(6*d^3)`, nonzero for `d>=4`. Thus this coefficient slice is excluded by the necessary exactness condition. No broader exclusion is established: the row depends on A1 and A2, and `A1=A2=0` passes this row (as well as the first exactness condition).

## Scope and boundary

The (d=4,5,7) substitutions independently exercise the original delayed forced-row equation, Kummer parametrization, and residue formula; the deliberately mutated row fails. This supports the specified exact formulas at those sample degrees. The all-d conclusions above follow from the symbolic derivation, not from those samples.

The result is a necessary same-array coefficient constraint only. It does not construct or exclude a complete finite pair, does not prove source admission, does not transfer to `q>1`, and does not promote W16/JC2 status. The result's own remaining-row and polynomiality/power/Jacobian/membership boundary is correctly stated.
