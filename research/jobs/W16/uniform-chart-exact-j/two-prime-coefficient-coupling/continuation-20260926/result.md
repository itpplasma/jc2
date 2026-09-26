# Beta-bearing next-row coupling on one source array

26 September 2026. Conditional narrowing for the branch `Source AND r>=2`.
The actual-prime chart adapter supplies a simultaneous system on one unchanged
pair and its complete coefficient arrays. The beta-bearing next rows do give
an exact shared-rational-function compatibility across all actual primes.
This is a reformulation of those rows; it yields no contradiction beyond the
known common-leading-factor and top/off-residue degree bounds.

## Scope and source/cover fields

Fix one hypothetical `P,Q in S=C[x,y]` with `J_(x,y)(P,Q)=kappa in C*`,
literal ring `R=C[P,Q]`, source field `L=Frac(S)`, and its actual finite
normalization. Assume its complete nonempty missing boundary has `r>=2`
distinct actual primes `M_i`. Use only the reviewed per-prime admissions and
common-frame theorem. Retain each prime's actual `q_i,e_i>=1`,
`n_i=q_i+e_i`, `beta_i in w_i*C[w_i]`, endpoints, and source/cover maps.
If `m=lcm_i(q_i)`, put `E=L(z)`, `z^m=x`, and `w_i=z^(m/q_i)`.
For `q_i>1`, `E` is an auxiliary Kummer extension and is not identified with
`L`. The index `i` ranges over distinct actual primes even when their target
image curves coincide.

For one unchanged output `F=sum_(j=0)^D f_j(x)y^j`, every actual prime imposes
the full reviewed source-image rows on the same `f_j`:

```text
H_(i,l,F)(w_i) = sum_(j=l)^D binom(j,l) f_j(w_i^q_i)
                   (-beta_i(w_i))^(j-l) w_i^(n_i*(D-j)),
deg H_(i,l,F) <= n_i*D,                    0 <= l <= D.
```

These are necessary source membership conditions, not merely membership in a
cover chart ring. They accompany the exact nonzero source Jacobian and finite
polynomial termination.

## Shared beta-bearing identity

Write `p=deg_y(P)>0`, `q=deg_y(Q)>0`, and
`P=a(x)y^p+b(x)y^(p-1)+...`, `Q=c(x)y^q+d(x)y^(q-1)+...`. The reviewed
source-Jacobian leading-form argument gives

```text
a=alpha*rho^h, c=gamma*rho^k,
p=g*h, q=g*k, gcd(h,k)=1,
alpha,gamma in C*, 0!=rho in C[x].
```

Define common source rational functions
`g_P=b/(p*a)` and `g_Q=d/(q*c)` in `C(x)`. For each actual prime, its two
beta-bearing next rows are exactly

```text
H_(i,p-1,P) = p*a(w_i^q_i) * (w_i^n_i*g_P(w_i^q_i)-beta_i(w_i)),
H_(i,q-1,Q) = q*c(w_i^q_i) * (w_i^n_i*g_Q(w_i^q_i)-beta_i(w_i)).
```

Consequently, for every `i`, the same source functions must satisfy

```text
g_P(z^m) = [beta_i(z^(m/q_i))
            + H_(i,p-1,P)(z^(m/q_i))/(p*a(z^m))] / z^(m*n_i/q_i),
g_Q(z^m) = [beta_i(z^(m/q_i))
            + H_(i,q-1,Q)(z^(m/q_i))/(q*c(z^m))] / z^(m*n_i/q_i).
```

Thus each displayed right side, across all distinct actual `i`, must equal
the same element of `C(x)` embedded into `E`; the `P` and `Q` sides also
differ by the common
`phi=g_P-g_Q`. This is an exact beta-bearing cross-prime compatibility on
the same complete arrays. It retains each `beta_i`; it does not identify
different `beta_i` or different chart variables. The row ceilings remain
`deg H_(i,p-1,P)<=n_i*p` and `deg H_(i,q-1,Q)<=n_i*q`.

## Disposition

This compatibility is precisely the simultaneous next-row system rewritten
after division by the already-known leading coefficients. It does not
eliminate the row polynomials or yield a new restriction on the chart data
alone. Its immediate degree consequences are the existing top bounds
`q_i*deg(rho)<=n_i*g` and the existing off-residue beta bounds: a nonzero
residue component `beta_(i,s)` with `s != n_i mod q_i` obeys

```text
deg(beta_(i,s))+q_i*h*deg(rho) <= n_i*p,
deg(beta_(i,s))+q_i*k*deg(rho) <= n_i*q.
```

The residue `s=n_i mod q_i` remains coupled to the shared `b,d` through the
exact identities above. No argument here proves its inconsistency, nor shows
that it sharpens those bounds. The beta-free quotient of the two rows is not
used as a discriminator.

Coincident target images do not merge the coefficient rows: the rows belong
to distinct actual source primes and are all retained. In any target-DVR
degree sum, however, all actual missing primes over a fixed target curve must
be aggregated in that one fibre sum, along with retained primes. No assertion
that actual primes have distinct images is needed for these identities.

**Outcome:** exact cross-prime next-row compatibility, with a scoped no-go
for deriving an additional chart-only or contradictory consequence from it.
The conditional `r>=2` branch remains open at the complete lower rows and
remaining exact-J coefficient equations. This does not require a realization
of an abstract tuple to be tested, and it proves no universal `r>=2`
admission theorem. It excludes neither a pair nor a source profile and does
not promote W16.

**Falsifier:** a source-admitted system violating either shared-function
identity, or a derivation that the displayed full rows force a restriction
outside the listed degree bounds without retaining its hypotheses.
