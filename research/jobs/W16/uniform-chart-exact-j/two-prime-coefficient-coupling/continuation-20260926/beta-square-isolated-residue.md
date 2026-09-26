# Isolated beta-square term in the next lower membership row

26 September 2026. Conditional narrowing for the `Source AND r>=2` branch.
This tests one beta-bearing higher row on the same source arrays at every actual
prime. The result is a new conditional coefficient bound; it is not a chart
exclusion and it does not cover mixed residue support without the isolation
hypothesis.

## Scope

Assume one unchanged hypothetical source pair `P,Q in C[x,y]` with nonzero
constant Jacobian, its complete actual set of missing primes `i`, and the
reviewed common source frame/Kummer normalization from the parent packet. Keep
`L=Frac(C[x,y])` as the source field. For each actual prime retain its own
`q_i,e_i,n_i=q_i+e_i,beta_i,w_i`, and do not identify an auxiliary cover with
`L` when `q_i>1`. Assume `r>=2` only as the conditional branch scope; no
universal prime-count assertion is used.

Use the existing common leading coefficient `a(X)=alpha*rho(X)^h` for
`P=sum_j f_j(X)y^j`, with `p=deg_y(P)>=2` and `r0=deg_X(rho)`. (Here `r0`
avoids confusion with the number of actual primes.) The complete actual-prime
membership rows include

```text
H_(i,p-2,P) = binom(p,2)*a(w_i^q_i)*beta_i(w_i)^2
               -(p-1)*f_(p-1)(w_i^q_i)*beta_i(w_i)*w_i^n_i
               +f_(p-2)(w_i^q_i)*w_i^(2*n_i),
deg H_(i,p-2,P) <= n_i*p.
```

This is the exact `ell=p-2` row, including its finite endpoint; it is imposed
on the same coefficient polynomials `f_(p-1), f_(p-2)` for every actual `i`.

## Isolated-residue consequence

Fix an actual prime `i` with `q_i>1`. Decompose
`beta_i=sum_(s mod q_i) beta_(i,s)`, where each component has exponents
congruent to `s` modulo `q_i`; let `B_i` be the residues with nonzero
components. Suppose there is an `s in B_i` such that

```text
if a,b in B_i and a+b=2s mod q_i, then a=b=s,
2s is not in {n_i+t mod q_i : t in B_i},
2s != 2*n_i mod q_i.
```

The first condition says that `beta_(i,s)^2` is the only contribution to
residue `2s` from the beta-square term. The latter two conditions exclude the
`f_(p-1)*beta_i` term and the `f_(p-2)` term from that residue. Since
`a(w_i^q_i)` and both `f_j(w_i^q_i)` have exponents divisible by `q_i`, the
residue-`2s` component of the displayed full row is therefore exactly

```text
binom(p,2)*a(w_i^q_i)*beta_(i,s)(w_i)^2.
```

It is nonzero, with degree `q_i*h*r0 + 2*deg(beta_(i,s))`. Projection to one
residue cannot increase degree, so the complete row ceiling forces the new
conditional bound

```text
q_i*h*r0 + 2*deg(beta_(i,s)) <= n_i*p.                 (BS)
```

This uses the whole polynomial row, rather than subtracting the beta-free
shared-rho quotient. It can sharpen the known off-residue next-row bound
`q_i*h*r0+deg(beta_(i,s))<=n_i*p` whenever that weaker bound is not already
strictly stronger due to a separate coefficient (the factor two makes (BS)
strictly stronger for positive component degree, when both apply).

The claim is simultaneous over the actual set: for every actual `i` meeting
the stated isolation condition, (BS) holds for that `i` with the same `a` and
same source `P` array. Coincident target image curves do not merge these rows.
No relation between distinct `beta_i` is assumed or inferred.

## q=1 and failure of isolation

For `q_i=1` there is only one residue, so the conditions cannot isolate the
square term: the three displayed summands occupy the same residue and may
cancel. No (BS) conclusion is made there. For `q_i>1` with mixed residues
whose pair sums hit `2s`, or with `n_i+t=2s` or `2n_i=2s`, other terms may
cancel the square contribution; again no bound follows from this argument.
If `p<2`, the row does not exist and this result makes no assertion.

## Disposition and falsifier

This is a conditional narrowing of the actual chart data, not a contradiction:
the isolated components may satisfy (BS). It adds no universal entrance
condition on `q_i,e_i,beta_i` and proves no universal `r>=2` theorem. It does
not replace the full lower-row/exact-J elimination. A falsifier is a source
system in the stated scope with an isolated nonzero component violating (BS),
or a missed same-residue summand in the expansion above. The next useful
discriminator is whether the actual `q_i>1` admission/profile conditions force
an isolated positive-degree residue, or whether the full row can be projected
onto a different residue with uniquely determined beta monomials.
