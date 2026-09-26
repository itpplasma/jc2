# Two cuts after the first support row

26 September 2026. This capsule keeps the selected `[3,1]`, `delta=1`,
`c2!=0`, even-`d>=4` carrier and the exact same-array notation of the
inherited packets. It gives the exact triangular compatibility locus at
`n=w+2,w+3`, with every lower `a_i,b_i` retained. It finds no general
incompatibility and does not classify that locus after imposing all reversed
membership rows.

## Exact two-cut elimination

Use

```text
p=dh, q=dk, w=d(hk-h-k)+2,
P=sum_(i=0)^p a_i(s)t^i, Q=sum_(i=0)^q b_i(s)t^i,
W=Q^h-P^k=sum_(i=0)^w g_i(s)t^i,
r=b_0^h-a_0^k, r'!=0,
```

with the endpoint identities and `c2!=0` hypotheses from the inherited
`c2-nonzero-full-array` result. For every `m>w`, `g_m=0`. Define from the
actual lower rows (not from a frozen control)

```text
ell_m = [t^m](sum_(i=0)^(m-1)b_i*t^i)^h
        -[t^m](sum_(i=0)^(m-1)a_i*t^i)^k,
j_m   = sum_(i=1)^(m-1)((m-i)*a_i'*b_(m-i)-i*a_i*b_(m-i)').
```

Since `m>=w+2>=8`, the Jacobian coefficient is `m(a_0'b_m-a_m b_0')=-j_m`.
The power row is `-ell_m=h*b_0^(h-1)b_m-k*a_0^(k-1)a_m`. Eliminating the
same `a_m,b_m` using `r'=h*b_0^(h-1)b_0'-k*a_0^(k-1)a_0'` gives the two
forced numerators

```text
F_m = -a_0'*ell_m + (h/m)*b_0^(h-1)*j_m,
G_m = -b_0'*ell_m + (k/m)*a_0^(k-1)*j_m,
r'*a_m=F_m,                    r'*b_m=G_m.       (C_m)
```

Apply this separately at `m=w+2` and `m=w+3`, recomputing `ell_m,j_m`
from all coefficients below that row. Thus the second cut includes the free
coefficients from the first cut, as well as every earlier coefficient. The
exact remaining freedom of these two ordinary power/Jacobian rows is:

* Choose any preceding coefficients that satisfy the inherited rows through
  `w+1`, including the passing `C_(w+1)` cut.
* At `m=w+2`, require `F_m,G_m` to be divisible by the same polynomial
  `r'`. Their quotients uniquely force `a_m,b_m`. If `m>p` or `m>q`, the
  corresponding coefficient is zero, so require its numerator to be zero.
* Recompute `ell,j` with those forced values included and apply the same rule
  at `m=w+3`.

This is a necessary and sufficient description for these two eliminated
ordinary rows conditional on the preceding rows; it is not a solution of the
full system. In particular, it does not permit setting `a_(w+1),b_(w+1)`
to the old control values: those entries remain free subject to the first cut
and the other exact constraints.

## Reversed membership constraints retained

For each candidate array, impose all original rows, with no degree-bound
replacement. For `F=P` with `N=p` and `F=Q` with `N=q`, write its coefficients
as `f_n` (`a_n` or `b_n`) and require, for every `0<=j<=N`,

```text
H_j^F(u)=sum_(n=j)^N (-1)^(n-j)*binom(n,j)
                    *u^(2*n+j)*f_n(1/u) in C[u].
```

These constraints involve the full coefficient arrays, including the
post-cut entries, so the divisibility locus from `(C_m)` alone is not the
remaining freedom for literal membership. Also retain every coefficient of
`B^h-A^k=z^D G`, every coefficient of the exact reversed Jacobian equation,
the actual `deg_t(W)=w` condition, and the endpoint equations. I did not
eliminate this combined ideal in arbitrary `d,h,k`.

## Disposition

The two-row elimination supplies explicit shared-recurrence numerators and a
triangular parameterization of the coefficients forced at `w+2,w+3`. It
does not yield a parameter-independent contradiction: the divisibility
conditions still depend on all prior free coefficients, and the literal
`H` constraints couple them to the rest of both arrays. No conclusion is
drawn from the old `d=4` control's failure at `w+2`; that only rejects those
particular frozen coefficients.

Disposition: scoped algebraic characterization; no uniform narrowing or
full-array verdict. No independent verifier or fresh review was run for this
generic characterization. The inherited exact checker verifies only its
finite `d=4` control, not the arbitrary-parameter formulas above.

Next falsifier: eliminate the two divisibility conditions at `w+2,w+3`
against the full reversed `H` rows and the remaining reversed `R/J` rows,
while treating every coefficient below and above these cuts as a variable.
Any claimed contradiction must survive those variables and the support
conditions `a_n=0` for `n>p`, `b_n=0` for `n>q`.
