# Exact joint form of the two c2 support cuts and reversed membership

26 September 2026. **Scoped characterization; no uniform obstruction found.**
For arbitrary admitted even `d>=4`, coprime `h,k>=2`, the rows at
`m=w+2,w+3` can be substituted exactly into every reversed membership
coefficient equation. This gives a finite augmented system with no frozen
coefficients. The resulting equations still contain all earlier and later
array coefficients; I do not infer they are solvable or incompatible.

## Support-cut substitution

Use the inherited notation `P=sum_(n=0)^p a_n t^n`,
`Q=sum_(n=0)^q b_n t^n`, `W=Q^h-P^k=sum_(n=0)^w g_n t^n`,
`r=b_0^h-a_0^k`, and `r'!=0`. At `m>w`, set

```text
ell_m=[t^m](sum_(i<m)b_i*t^i)^h-[t^m](sum_(i<m)a_i*t^i)^k,
j_m=sum_(i=1)^(m-1)((m-i)*a_i'*b_(m-i)-i*a_i*b_(m-i)').
```

The full ordinary power/Jacobian rows at `m` have `g_m=0` and eliminate to

```text
F_m=-a_0'*ell_m+(h/m)*b_0^(h-1)*j_m,
G_m=-b_0'*ell_m+(k/m)*a_0^(k-1)*j_m,
r'*a_m=F_m,       r'*b_m=G_m.                 (C_m)
```

Apply this at both `m_2=w+2=d(hk-h-k)+4` and
`m_3=w+3=d(hk-h-k)+5`, with `ell_(m_3),j_(m_3)` recomputed after the
forced `m_2` coefficients are included. If `m>p`, require `F_m=0` and set
`a_m=0`; if `m>q`, require `G_m=0` and set `b_m=0`. Otherwise polynomial
quotients by `r'` uniquely set the corresponding coefficient. These support
conditions are part of each cut, not optional variables.

## Exact reversed-H coefficient equations

For `F=sum_(n=0)^N f_n(s)t^n`, write
`f_(n,l)=[s^l]f_n`. Every exact row `H_j^F(u) in C[u]` is equivalent to the
finite family

```text
sum_(n=j)^N (-1)^(n-j)*binom(n,j)*f_(n,2*n+j+e)=0,
                  0<=j<N, 1<=e<=N-j.          (H-coeff)
```

Indeed the summand contributes to the coefficient of `u^(-e)` in `H_j`;
`deg(f_n)<=N+2n` makes all omitted `r` vanish. This is an equivalence, not
the separate coefficient degree bounds. For either cut index `m<=N`,
substituting the forced quotient adds the term

```text
(-1)^(m-j)*binom(m,j)*[s^(2*m+j+e)](F_m/r')
```

to the `P` equation, or the corresponding term with `G_m/r'` to the `Q`
equation, for each `j<=m` and `1<=e<=N-j`. All other terms in `(H-coeff)`
remain. If `m>N`, its support equation `F_m=0` or `G_m=0` replaces that
term. Thus the combined cut-plus-H condition is explicit without fixing any
of the coefficients below or above the cuts.

## Remaining same-array rows and boundary

The remaining ordinary rows, on the same arrays, are explicitly

```text
g_n=ell_n+h*b_0^(h-1)*b_n-k*a_0^(k-1)*a_n,    1<=n<=dhk,
n*(a_0'*b_n-a_n*b_0')+j_n=kappa*[n=1],         1<=n<=p+q,
g_n=0,                                           w<n<=dhk.
```

The power rows are also exactly `B^h-A^k=z^D G`; the Jacobian rows are every
coefficient of

```text
A_s*(w*G-z*G_z)-(p*A-z*A_z)*G_s = h*kappa*z*B^(h-1).
```

Keep these with endpoint identities, support zeros above `p,q`, and
`(H-coeff)` for all rows of `P,Q`. The two cut numerators depend on the entire prior prefix;
`H-coeff` also couples each quotient to coefficients throughout its full
array. Consequently these substitutions alone give neither a common divisor
obstruction nor a free-parameter solution of the combined ideal. The prior
`d=4` example is not specialized or used to reject repairs.

Precise remaining block: eliminate the coefficient ideal consisting of
`(C_(w+2)), (C_(w+3))`, their support equations when an index exceeds `p` or
`q`, every `(H-coeff)` row, and all remaining same-array power/Jacobian rows.
No full-array verdict, all-`d` narrowing, W16, or JC2 conclusion follows.
