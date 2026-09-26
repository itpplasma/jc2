# Parameterized d=4 support-row eliminant and the (r'=0) stratum

**Disposition: exact two-row parameterized reduction; the lower-array elimination remains open.** This keeps every coefficient before the row being solved free. It identifies the exact divisibility conditions for the first two zero-support rows, and it retains the singular points of the Jacobian coefficient matrix. On the earlier fixed control, the second row fails those conditions even with both coefficients free. No uniform exclusion of the lower arrays follows.

## Same-array equations

Specialize to (d=4,h=2,k=3,p=8,q=12,w=6). Write

```text
P=sum a_i(s)t^i,   Q=sum b_i(s)t^i,
L_n=[t^n](Q^2-P^3) with a_n=b_n=0,
K_(n-1)=[t^(n-1)](P_s Q_t-P_t Q_s) with a_n=b_n=0,
r'=2*b_0*b_0' - 3*a_0^2*a_0' = (b_0^2-a_0^3)'.
```

For `n=7,8`, the target power coefficients and nonconstant-Jacobian coefficients are zero. On the same arrays, their exact equations are

```text
2*b_0*b_n - 3*a_0^2*a_n + L_n = 0,
n*(a_0'*b_n - b_0'*a_n) + K_(n-1) = 0.
```

This follows by coefficient extraction: the newest entries occur linearly, while all remaining monomials and derivative terms are retained in `L_n,K_(n-1)`. The coefficient matrix for `(a_n,b_n)` is

```text
[ -3*a_0^2       2*b_0 ]
[ -n*b_0'        n*a_0' ]
```

and its determinant is exactly `n*r'`. Thus, on the endpoint branch where the prior result gives `r'` a nonzero polynomial, the necessary and sufficient polynomial-solvability conditions for this two-row subsystem are

```text
r' | (2*b_0*K_(n-1) - n*a_0'*L_n),
r' | (3*a_0^2*K_(n-1) - n*b_0'*L_n).
```

When they hold, the unique entries are the two displayed numerators divided by `n*r'`. At every root of `r'`, both numerators must vanish; for a multiple root they must vanish to its full multiplicity. This is the retained Jacobian-degenerate stratum: the reduction never divides after specializing to a root. The separate case `r'` identically zero is outside this endpoint branch, whose cited degree split establishes `r' != 0`.

At `n=7`, `L_7,K_6` depend on all earlier coefficients through index 6. At `n=8`, `L_8,K_7` also retain `a_7,b_7` and their derivatives. So this is a parameterized same-array elimination, not the previous fixed-prefix calculation. It does not eliminate the lower coefficients against one another, the full higher R/J rows, or the H membership rows.

## Fixed-control check and boundary

The exact runtime check verifies the determinant and Cramer identities for algebraically independent entries through each tested row. On the previously frozen `a_0=s,b_0=s+1` d=4 control, it first verifies that the `n=7` numerators are divisible by `r'=-3s^2+2s+2`, recovering the existing polynomial coefficients `a_7=U,b_7=V`. Thus the control passes the `t^7` row despite the matrix being singular at both roots of `r'`. It then reconstructs `L_8,K_7` and finds the same nonzero remainder for both `n=8` numerators modulo `r'`:

```text
118606336*s/1240029 - 346084736/3720087.
```

Its gcd with `r'` is 1, so it is nonzero at both roots `s=(1±sqrt(7))/3` where the matrix is singular. Hence there is no pointwise compatibility at either singular root, and no polynomial choice of either `a_8` or `b_8` can repair this fixed control. This agrees with the existing frozen-slice exclusion, while allowing both coefficients to vary.

**Named runtime falsifier:** run `check_parameterized_rows.py` in a Python environment with SymPy. Any failure of its generic coefficient/determinant assertions falsifies the parameterized identities; any change from the two exact remainders or their gcd checks falsifies the stated fixed-control specialization. The recorded run passed.

The unsolved stratum is the space of lower same-array coefficients satisfying the `n<=6` R/J rows and every H row, with `c2!=0`, `r'!=0`, plus the divisibility constraints above at `n=7,8`. No elimination of that parameter space has been obtained, so the full [3,1] branch and W16 remain open. The result is confined to the first two d=4 support rows.

## Provenance

Base commit: `ed9230009c89fd517192009ba057ac9b87f4ecdd` in the assigned worktree. This artifact adds only the parameterized row derivation and its finite exact checker under this worker namespace. The fixed control is taken from `research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/support-cut-continuation-20260925/result.md`; older evidence was left untouched.
