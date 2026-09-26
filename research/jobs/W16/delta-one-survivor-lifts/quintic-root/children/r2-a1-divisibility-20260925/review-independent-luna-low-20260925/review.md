# Independent review: R2 quintic-root valuation continuation

**VERDICT: PASS WITH SCOPE.** The R2 calculation correctly forces the stated
orders of vanishing of A1 in the two specified exponent ranges. It is a
necessary same-array narrowing only; it does not decide whether the full
nonzero-J system has a solution.

## Frozen scope and inputs

The candidate result SHA-256 is
`8c8215b135f3be8cc64e816adaa593994e3518409c39bcbe18e490c16827ff05` and its
patch SHA-256 is
`b4f713b28c25595d9c344cc0ddbade29fa9fcdaa61fac6ef18d4c479175ba19d`.
Both match the child freeze. The base commit is
`6e35546e9a7f8ddf790db44a454f2db52398d515`, also the current HEAD. The
parent result, prior G1-polynomiality child, parent freeze, and applicable
mathematical contract/rules match the hashes in the child freeze.

Scope is the selected `q_chart=1,n=3,beta=s` carrier and the frozen
quintic-root profile: `A0=alpha*x^(5p/2)`, `B0=beta*x^(5q/2)`,
`p=dh`, `q=dk`, even `d>=6`, coprime `h,k>=2`, and nonzero leading scalars.
All coefficient polynomials are in the same marked coordinate `s` (so
translation to `x=s-a` preserves polynomiality), and all rows concern the
same unchanged arrays. No source admission or transfer beyond this profile
is assumed.

## Independent R2 reconstruction

Starting from the parent's exact zero coefficient row

```text
h*B0^(h-1)*B2 + binom(h,2)*B0^(h-2)*B1^2
 - lambda*(k*A0^(k-1)*A2 + binom(k,2)*A0^(k-2)*A1^2) = 0,
```
substitute `B1=(k/h)(B0/A0)A1` and `B0^h=lambda*A0^k`. Solving in
the rational function field gives exactly

```text
B2 = (k/h)(B0/A0)A2
   + k(k-h)/(2h^2) (B0/A0^2)A1^2.
```

The coefficient of the quadratic term is nonzero: `h=k` is impossible
because `h,k>=2` and `gcd(h,k)=1`. With `v=ord_x(A1)` (and `v=+infinity`
when `A1=0`), the two summands have orders

```text
first:    at least 5d(k-h)/2, since A2 is polynomial;
quadratic: 5d(k-2h)/2 + 2v.
```

For `k<h`, if `2v<5dh/2`, the quadratic order is strictly less than the
first summand's lower bound and is negative: indeed it is then less than
`5d(k-h)/2<0`. It is the unique lowest-order term, so it cannot be canceled
by any polynomial `A2` contribution. Polynomiality of `B2` therefore
requires `2v>=5dh/2`, or
`v>=ceil(5p/4)` because `p=dh`.

For `h<k<2h`, the first summand has nonnegative order, while a negative
quadratic order cannot be canceled by it. Thus polynomiality requires
`2v+5d(k-2h)/2>=0`, equivalently
`v>=ceil(5d(2h-k)/4)`. These ceilings correctly convert the rational
thresholds to integer orders; evenness of `d` makes the displayed leading
orders of `A0,B0` integral, but does not require the threshold itself to be
integral.

For `k>=2h`, both prefactor orders are nonnegative, so this R2 argument
alone gives no order condition. The `k=h` boundary is excluded as above.
For `h<k<2h`, R1 has nonnegative prefactor order and the prior G1 argument
has a negative-power case only at `(h,k)=(2,3)`; the candidate correctly
does not present this R2 condition as new in that exception. For `k<h`,
R1 and the prior G1 condition may already impose orders; the candidate says
to combine them and only calls the R2 bound additional when it is stronger.
No overclaim was found in these comparisons.

## First unresolved gap and boundaries

The calculation uses R1/R2 and polynomiality of A1, A2, B2 in one array.
It neither uses nor settles E2, the remaining R/E rows, every literal
`H^P_j,H^Q_j` membership condition, or the lowest-t endpoint equations.
The first unresolved step is compatibility of this local order with E2 and
the membership rows for the same coefficients, followed by the full finite
arrays and endpoints for arbitrary source-admissible parameters. There is
no full compatible witness and no nonzero-kappa obstruction here.

**CONDITIONAL SUFFIX THAT SURVIVES:** Both divisibility implications hold
under the stated profile and polynomial same-array assumptions, exactly for
`k<h` and `h<k<2h`. No new bound is asserted at `k>=2h`.

**NON-CLAIMS:** No conclusion on full-array solvability, chart admission,
other charts, literal target integrality, or JC2.
