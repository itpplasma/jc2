# Fresh review of repaired CUBIC-cascade Theorem 2

Reviewer: Luna, clean-room reconstruction, 21 September 2026. This is a
review artifact only; no author, PLAN, graph, or route-ledger file was edited.

## Frozen input

The shared checkout advanced once while this audit was running. I therefore
use the final current revision, not the earlier transient freeze:

```text
HEAD: 2f9565ce843a27eae555068e7afa0e1cc72ea7b0
candidate: CUBIC-cascade/02-result.md
candidate git blob: 14f5a75549f070e4a694fa276ec166d99a3d50e8
worktree patch against HEAD: empty
empty-patch SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

I read `AGENTS.md`, `PLAN.md`, `docs/agent/research-workflow.md`, the CUBIC
README and target note, repaired §2.6, and both prior reviews:
`review-fable-cubic-cascade-20260921.md` and
`review-luna-20260921/review.md`.

## Verdict

**REPAIR (small, exact scope).**

For `d >= 2`, the repaired §2.6 proof of Theorem 2 is correct at its stated
algebraic scope:

```text
A = Z^d + sum_(i<d) a_i(u) Z^i,  a_(d-1)=0,
B in C[Z,u], deg_Z B=N, gcd(d,N)=1,
J(A,B) in C[u]\{0}  ==>  u integral over C[A,B].
```

The first remaining defect is the unhandled `d=1` edge in the written
induction. The text says only at the end that `d=1` is direct, but before
that it asserts `w > 0` with a maximum over the nonzero `a_i`. For `d=1`,
depression gives `a_0=0`, so this maximum is empty, and the sentence that
constant `a_i` force `J=0` is false: `A=Z`, `B=Z^N+u^2` has `J=2u`.
This is a presentation/coverage gap, not a counterexample to the theorem.

The exact repair is:

```text
If d=1, then a_0=0 and A=Z. Since J=B_u=rho(u), b_k'=0 for k>=1
and b_0'=rho != 0. Thus b_k in C for k>=1, b_0 is nonconstant, and
b_0(u)=B-(Z^N+sum_(k=1)^(N-1)b_k Z^k) gives a monic equation for u
after scaling by the leading coefficient of b_0. Hence u is integral over
C[A,B]. In the remainder assume d>=2.
```

The phrase “monic equation” means after scaling; `b_0` need not already be
monic.

## Independent reconstruction

### Formula and downward induction

Directly expanding `A_Z B_u-A_u B_Z` gives exactly (2.6.1):

```text
d b_(m-d+1)'
+ sum_(i<d) i a_i b_(m-i+1)'
- sum_(i<d) (m-i+1) a_i' b_(m-i+1).
```

The top row gives `b_N'=0`. For `d>=2`, if all `a_i` are constant then
`A_Z` has positive Z-degree and `A_Z B_u` can be Z-free only when `B_u=0`,
contrary to `J != 0`; hence `w>0`.

Set `j=m-d+1`. For `j=N-1,...,0`, `m=j+d-1>=1`, so the coefficient is zero
because `J` is Z-free. Since `a_(d-1)=0`, every nonzero coefficient used on
the right has index `j+d-i>j`. If the higher coefficients already satisfy
`deg b_k <= (N-k)w`, then

```text
deg(a_i) + deg(b_(j+d-i)') <= (d-i)w + (N-j-d+i)w - 1
                         = (N-j)w - 1,
```

and the terms with `a_i'` satisfy the same bound. Integration gives
`deg b_j <= (N-j)w`; a zero derivative only contributes an allowed constant.
This covers `j=0` because `d-1>=1`, and it also covers `N<d` and `N=1`.

### Integer weights and UFD

Choose `D` divisible by the denominators of all ratios
`deg(a_i)/(d-i)` (for example `lcm(1,...,d)`), put `wt(u)=D`, and set
`W=wt(Z)=Dw`. Then `W` is a positive integer. The degree bound makes the top
forms weighted homogeneous of weights `dW,NW`, monic in Z, and
`A_0 != Z^d`; a coefficient attaining the maximum defining `w` supplies
the nonzero top term. The depressed `Z^(d-1)` coefficient remains zero.

If `J(A_0,B_0)=0`, weighted Euler and logarithmic differentiation give
`B_0^d=c A_0^N`. In the UFD `C[Z,u]`, the prime-factor multiplicity equation
is `d m=N e`; coprimality gives `d|e`, hence `A_0=c'H^d`. Monicity makes
`H=Z+h(u)` after constant normalization, and the zero `Z^(d-1)` coefficient
gives `h=0`, contradicting `A_0 != Z^d`. No squarefreeness is used.

### Resultant monicity

The radial weighted-orbit argument is valid. A common zero with `u != 0`
has a nonzero radial tangent, so both gradients annihilate it and the top
Jacobian vanishes. Thus `A_0,B_0` have no common zero off `u=0`; at `u=0`
their top forms are `Z^d,Z^N`. The resultant is a nonzero one-variable
weighted-homogeneous polynomial, so

```text
Res_Z(A_0,B_0) = c u^K,  K=d*N*w,
```

when `K` is integral. If `K` is not integral, existence of this nonzero
weighted-homogeneous polynomial is itself impossible, so that case is
vacuous. This explicit sentence should be added; it is the arbitrary-d
analogue of the parity caveat in the cubic proof.

Giving `X,Y` weights `dW,NW`, isobaricity gives total resultant weight at
most `dNW`. A term with u-degree `K` already has weight `dNW`, so it cannot
contain `X` or `Y` and must come from the top resultant. Its coefficient is
the nonzero constant `c`; all other terms have lower u-degree. Substituting
`X=A,Y=B` gives the literal common-root identity and hence a monic equation
for `u` over `C[A,B]`. This part is sound; only the exponent/vacuity wording
is missing from the current text.

## Literal RL consequence

The source handoff passes at its restricted scope. If one chart component has
constant nonzero leading coefficient, scale it and use the polynomial
triangular change `Z=c+a_(d-1)(u)/(d a_d)` (with sign chosen to remove the
next coefficient) to obtain the monic depressed form. It fixes `u` and has
Jacobian one; applying its inverse transfers integrality back to the original
`C[A,B]`. If the other component is monic, swap the components.

The reviewed RL normality obstruction then applies to the literal Laurent
substitution: the image of `C[x,y]` is normal, `u^q` lies in its fraction
field, and integrality of `u` over the pulled-back subring would put `u^q`
in that image, hence `1/x` in `C[x,y]`. The coordinator should phrase this
as RL's reviewed normality lemma, rather than silently enlarging the named
CI theorem to every source of integrality.

The handoff does not cover nonconstant leading factors, the nondividing
`gcd(d,N)>1` residual, singular normalizers, multiple primes, or chart
production coverage.

## Independent behavioral oracle

The clean-room oracle does not import packet code. It checks (2.6.1) for
several `(d,N)`, the `d=1` direct equation, valid coprime `(2,3)`, `(3,4)`
and `(4,5)` members, their constant-leading resultants, and the literal
common-root substitution.

```text
source SHA-256: 5d222ecdbce23d5f3d4ddbf1e700ba3d6782ee97f6f41795a91e99a2dc9169c7
command: python3 independent_oracle.py
output: PASS: clean-room repaired Theorem 2 oracle; assertion_groups=4
output SHA-256: aa53d9899a7e0ae673143052cbc05dd208619e55d32d832fa286277182997012
```

This is bounded behavioral evidence only; it does not replace the universal
induction or source adapter. Novelty remains unresolved.

## Review result

```text
Theorem 1/1' and the repaired cubic suffix: unchanged prior scoped PASS.
Theorem 2, d>=2: PASS at the constant-leading depressed scope.
Theorem 2, d=1 as written: REPAIR, direct paragraph required.
Resultant monicity: PASS, with explicit K/vacuity wording recommended.
Literal RL consequence: PASS-WITH-SCOPE via the reviewed normality lemma.
Nonconstant leading, gcd>1 nondividing, singular/multi-prime coverage: OPEN.
```

The exact first bad bridge is the missing `d=1` branch, not formula (2.6.1),
the downward induction, integer weights, UFD step, or resultant argument.
