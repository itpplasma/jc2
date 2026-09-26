# Generic-q lower-row identity in source coordinates

Disposition: **SCOPED NO-GO for importing the selected q=1 R/J recurrence**.
The universal first lower source row and the exact chart coefficient equations
are given below. They do not close to the selected q=1 recurrence for arbitrary
admitted q,e,beta. No chart admission or source-wide exclusion is claimed.

## Source terminal pair and first lower row

Keep one source pair and the exact source frame from the terminal adapter.
After its finite target shears write

```text
P = a(x)y^p + A(x)y^(p-1) + lower y powers,
Q = b(x)y^s + B(x)y^(s-1) + lower y powers,
p=d h, s=d k, gcd(h,k)=1, h,k>=2,
a=alpha rho^h, b=gamma rho^k.
```

The coefficient of `y^(p+s-1)` in `J_(x,y)(P,Q)` is
`s a' b - p a b' = 0`; this is the leading relation already used by the
terminal adapter. The next coefficient, at `y^(p+s-2)`, is

```text
(s-1) a' B + s A' b - p a B' - (p-1) A b' = 0.       (L_source)
```

It is forced because `p+s-2>0` and the source Jacobian is constant. This is
the first lower-row identity in source coordinates. It is independent of
q,e,beta and of how many actual charts exist. It involves the same source
coefficient arrays; no coefficient is replaced by a cover-coordinate
coefficient. (Primes here mean `d/dx`.)

## Exact transformed determinant and coefficient rows

For any actual admitted chart set `n=q+e`, `x=u^(-q)`,
`y=u^n(c-beta(u^(-1)))`, and `Ahat=P(x,y)`, `Bhat=Q(x,y)`. The chain
rule gives the full identity

```text
J_(u,c)(Ahat,Bhat) = -q*kappa*u^(e-1).                 (D)
```

Indeed `x_u=-q*u^(-q-1)`, `x_c=0`, `y_c=u^n`, and
`y_u=n*u^(n-1)(c-beta(u^(-1))) + u^(n-2) beta'(u^(-1))`.
Thus `x_u*y_c=-q*u^(n-q-1)=-q*u^(e-1)`. The beta-derivative terms cancel
in the chain determinant, but they remain inside each individual lower
coefficient of `Ahat,Bhat`.

Expand the *actual pullbacks* as `Ahat=sum_i A_i(u)c^i` and
`Bhat=sum_j B_j(u)c^j`. Their exact determinant rows are, for every `m>=0`,

```text
sum_(i+j=m+1) [ j*A_i'(u)*B_j(u) - i*A_i(u)*B_j'(u) ]
    = -q*kappa*u^(e-1)  if m=0,
    = 0                  if m>=1.                       (D_m)
```

Here primes mean `d/du`. In particular the lowest row is
`A_0' B_1 - A_1 B_0' = -q*kappa*u^(e-1)`, not a constant unless `e=1`
(and even then its value is `-q*kappa`). This is the first chart-coordinate
lower determinant row, with the full right-hand side retained.

The source membership coefficients feeding these rows, for an output
`F=sum_(j=0)^D f_j(x)y^j`, are exactly

```text
A_l(u) = u^(-nD) H_(l,F)(u^(-1)),
H_(l,F)(w) = sum_(j=l)^D binom(j,l) f_j(w^q)
                     (-beta(w))^(j-l) w^(n*(D-j)),
0<=l<=D.
```

Consequently `A_0,A_1` (and likewise the Q rows) are beta-dependent
combinations of *all* source y-coefficients, evaluated at `u^(-q)`, with
row weights involving the actual `n`. They are not obtained by relabeling
source `y`-rows as cover `c`-rows.

## Exact obstruction to the selected q=1 recurrence

Three pieces needed by a q=1 recurrence do not transfer uniformly:

1. The derivative of the source x coordinate is `-q*u^(-q-1)`, while
   `y_c=u^(q+e)`. Their product gives `-q*u^(e-1)`. Replacing (D) by a
   nonzero constant discards both the q factor and, when `e>1`, the u power.
2. The cover lower rows use `f_j(u^(-q))` and the binomial mixtures
   `(-beta)^(j-l)` above. For q>1 these are source-image rows in
   `C[w^q,y]` inside the strictly larger cover field; they are not q=1
   Laurent rows in the source field. Even at q=1, arbitrary beta and e
   leave the displayed beta mixtures and `u^(e-1)` factor.
3. Terminal reduction proves the source identity `L_source`; it does not
   imply the selected q=1 coefficient restrictions on `A_i,B_j`. The
   precise missing implication would be a proof that the actual source
   arrays satisfying all `H_(i,l,F)` membership bounds and (D_m) also
   satisfy the q=1 recurrence's hypotheses. No such implication follows
   from the terminal top-row bound or from `L_source`.

Thus the lower source identity is uniformly forced, but importing the
selected q=1 R/J recurrence for arbitrary admitted q,e,beta is unjustified.
The remaining task for this consumer is to use the full source arrays and all
actual `H` rows to prove incompatibility or exhibit a compatible pair. No
source-wide q>1 conclusion follows here.
