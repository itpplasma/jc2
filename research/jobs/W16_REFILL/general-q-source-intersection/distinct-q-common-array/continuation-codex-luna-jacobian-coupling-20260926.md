# Exact-J coupling of the two beta-bearing first rows

Disposition: **new necessary same-source narrowing; no incompatibility proved**.
This uses two actual charts with distinct q values, the same source pair and
arrays, and the reviewed terminal form. It goes beyond the separate shared-rho
top bounds and the first-row diagonal-image condition by combining both
outputs' first beta-bearing rows with the next exact source-Jacobian
coefficient. It does not identify any cover field with the source field.

Write p=d h, s=d k, gcd(h,k)=1, h,k>=2, and

```text
P = a(x)y^p + A(x)y^(p-1) + lower terms,   a=alpha*rho^h,
Q = b(x)y^s + B(x)y^(s-1) + lower terms,   b=gamma*rho^k.
```
Let `U=A/a`, `V=B/b`, and `W=kU-hV` in C(x). The coefficient of
y^(p+s-2) in J(P,Q)=kappa must vanish (p+s-2>0). Direct expansion gives

```text
(s-1)a'B + s A'b - (p-1)A b' - p a B' = 0.
```
After dividing by `ab` and using p=dh, s=dk, this is

```text
d W' + W*rho'/rho = 0,       hence       (rho*W^d)'=0.
```
Thus there is one constant C such that `rho*W^d=C`. In particular, if
C is nonzero, every root multiplicity of rho is divisible by d: rho is a
constant times a d-th power and W is a constant divided by its root. If C=0,
then W=0. This disjunction is exact; the nonzero branch must not be silently
assumed.

Now let actual charts i=1,2 have distinct q_i, n_i=q_i+e_i, and beta_i as
in the packet. Put `rho^h=sum r^h_a x^a`, `rho^k=sum r^k_a x^a`, and
`beta_i(w)=sum_l b_(i,l)w^l`. Define the fully aggregated convolutions

```text
S_i^h(m) = sum_(l congruent n_i mod q_i)
              b_(i,l) r^h_((n_i+q_i*m-l)/q_i),
S_i^k(m) = sum_(l congruent n_i mod q_i)
              b_(i,l) r^k_((n_i+q_i*m-l)/q_i).
```
Terms with a negative or nonintegral subscript are zero. The exact H_(p-1)
and H_(s-1) conditions give, whenever
`m > max(n_i*(p-1)/q_i, n_i*(s-1)/q_i)`,

```text
[x^m]A = p*alpha*S_i^h(m),
[x^m]B = s*gamma*S_i^k(m).
```
For every m above both charts' cutoffs, these are two prescriptions for the
same A_m and B_m. Simultaneously, their complete source arrays must obey
`rho*(k*A/(alpha*rho^h)-h*B/(gamma*rho^k))^d=C` as a rational identity.
This is a beta-bearing joint relation across the two actual distinct-q charts
and both outputs, retaining coincident image sums inside each S_i.

Scope: the rational identity also holds for one chart and is an exact-J
consequence; the two-chart content is that both independently computed beta
convolutions must feed the same A,B that satisfy this identity. The relation
has not been shown to force unequal S_i, or to contradict any admitted
profiles. C=0 and rho constant remain possible at this level. Rows below the
next coefficient, all membership conditions, exact-J coefficients and actual
chart admission remain unresolved. This is a narrowing only, conditional on
the reviewed chart admissions and terminal form; it does not produce or
exclude a Keller pair, establish source coverage, or promote W16.
