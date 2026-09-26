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
A_l(u) = u^(nD) H_(l,F)(u^(-1)),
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

## Refined generic-q discriminator in the retained source arrays

There is an exact way to state the first lower chart test without treating
any cover coefficient as a source coefficient. For one actual chart let
`n=q+e`; for the unchanged terminal source outputs of y-degrees `p,s`, put

```text
U_l(w)=w^(-n*p) H_(l,P)(w),   V_l(w)=w^(-n*s) H_(l,Q)(w),  l=0,1.
```

These are simply `A_l(1/w), B_l(1/w)` as Laurent polynomials. Substituting
`u=1/w` in the actual lowest determinant row and using
`d/du=-w^2 d/dw` gives the necessary source-array identity

```text
U_0'(w) V_1(w) - U_1(w) V_0'(w) = q*kappa*w^(-(e+1)).   (G_q)
```

Here `U_l,V_l` are explicitly the binomial beta-mixtures of the *same* source
arrays in the displayed H formula, with `f_j(w^q)` and the actual `n`; the
prime in (G_q) is `d/dw`. The complete discriminator is (G_q), all higher
`D_m=0` rows, all bounds `deg H_(l,F)<=n deg_y(F)`, and the source lower row
`L_source`. Thus an incompatibility proof can work wholly in the source
coefficient arrays while retaining the actual chart conditions. The pole
order `e+1` and factor `q` in (G_q) make explicit why even this first test is
not the selected q=1, e=1 recurrence unless those parameters and its other
hypotheses are separately established.

Explicitly, the first two normalized chart coefficients are

```text
U_0(w) = sum_(j=0)^p f_j(w^q) (-beta(w))^j w^(-n*j),
U_1(w) = sum_(j=1)^p j f_j(w^q) (-beta(w))^(j-1) w^(-n*j),
```

with the analogous formulas for `V_0,V_1` from Q and degree `s`. Hence (G_q)
contains derivatives of every source y-row: terms with `j>=2` enter both
coefficients, with different beta powers and weights `w^(-n*j)`. The source
row (L_source), by contrast, couples the top two source coefficients near
the top y-degree. It cannot be renamed as this chart lower-row relation or
discard the intervening source rows. These are the exact extra terms a
compressed q=1 recurrence would have to control.

This refines the next test, but does not yet solve it: no contradiction from
the full system (G_q), higher rows, H bounds, and source Jacobian has been
derived for arbitrary admitted q,e,beta. Accordingly the exact conclusion
remains a scoped no-go for the q=1 adapter, with a source-array discriminator
for the independent generic-q route; the surviving system is open rather than
a compatible-pair witness.
