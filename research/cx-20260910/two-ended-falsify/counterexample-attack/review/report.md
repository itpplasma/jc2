# Independent target-obstruction and finite-search review

VERDICT: PASS within the explicit scopes below.

Frozen base: `f136afd39398ff2b65e0129edf8b905e650141c1`.
The independently checked uncommitted inputs are identified by SHA256:

- `target/obstruction.md`:
  `dddd027f395e2238d0b74e75aa42af8f13036b591dc4efeff2656187d28a18df`.
- `sparse/search.py`:
  `0119d5c8b7179339dd18d949d0a3bd622ae85bcd2e0c0a7bbb67e7dcb8f63607`.
- `sparse/certificates.json.gz`:
  `414f460f893b1d08ee717844342307e366842c1a61d547155e49a9a44b779cba`.

The certificate replay was repeated after the producer's exact-rational
backend changed from Fraction to FLINT. The frozen hashes above and
`verification.json` describe that final replay; every input was also
checked for stability throughout verification.

The remote advancement mentioned by the controller is not incorporated
or assessed by this audit. No git operation was performed.

## Target parity obstruction

The statement passes. The polynomial D is irreducible because its
quadratic splitting would require U-1 to be a square in C(U), which its
odd valuation at U=1 rules out. The source line x=0 maps dominantly to
this irreducible curve; its nonconstant parametrization and rational
inverse are correctly stated. The factorization has order exactly two
along that source line because E(0,y)=24y^2+9 is not identically zero.

Consequently any target polynomial not divisible by D has generic order
zero on the source line, and factoring arbitrary rational numerators and
denominators proves ord_x h(P,Q)=2 ord_D h. The substitution into rational
functions is injective: the source Jacobian is nonzero as a polynomial,
so P,Q are algebraically independent. The chain rule therefore gives odd
order 1+2 ord_D h for every nonzero rational target Jacobian determinant.
It cannot produce a nonzero constant composed Jacobian. The h=0 case
also cannot do so. Polynomiality of the final compositions does not
remove this obstruction.

The auxiliary divisor E is primitive linear in x with coprime coefficient
and constant term, hence irreducible. Its parametrized P is nonconstant,
so it too dominates D. The multiplicity-one factor and generic x!=0
give the additional pole obstruction as claimed. This is valid but not
needed for the primary parity argument.

Independent direct differentiation verified the Jacobian -3x/8, the
factorization D(P,Q)=x^2 E/16, and both displayed parametrizations.
The first bad bridge is none. This excludes rational target repairs of
this exact source construction; it says nothing about a different source
map or an algebraic extension of the target field.

## Exhaustive finite-family certificates

The frozen expanded family has 15,665 distinct first components:

- the baseline x+x^6*y^12;
- one of 88 allowed lower monomials with coefficient in {-2,-1,1,2};
- two distinct allowed lower monomials, each with coefficient in {-1,1}.

The count is 1+88*4+binom(88,2)*4=15,665. Independent enumeration verified
exact equality of the supplied family and this declared set, with no
duplicates. This coverage check is separate from mathematical verification
of the exclusion certificates.

The verifier imports no search implementation and performs no Gaussian
elimination. It differentiates every possible source monomial and each
of the 190 Q monomials x^i*y^j, 0<=i<=9, 0<=j<=18, with SymPy, and stores
the resulting polynomial coefficients. For each P it combines these
direct derivatives by linearity and pairs them with the supplied rational
functional. All 2,976,350 pairings are zero, and all 15,665 functionals
take value one on the constant polynomial one. The constant Q monomial,
omitted harmlessly from the search matrix, is included in the independent
verification.

By linearity over C, each verified functional annihilates [P,Q] for every
complex-coefficient Q in the rectangle, while taking value one on 1.
Thus no such Q has [P,Q]=1. Rescaling Q shows that no nonzero constant
Jacobian is possible within the same rectangle. This conclusion does
not depend on trusting the search solver's internal elimination.

The positive sanity oracle P=x,Q=y has Jacobian one in this rectangle.
The verifier correctly rejects the candidate excluding functional
lambda(1)=1 for that positive case. A corrupted baseline certificate,
altered at the nonconstant monomial x^5*y^12 while preserving lambda(1)=1,
is also correctly rejected.

## Reproducibility and scope

From the repository root run:

    research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/review/verify_independent.py

`verification.json` records input and verifier hashes, counts, SymPy
version and successful sanity controls. No external code or proof prose
was imported.

The search does not exclude arbitrary coefficients of P, additional lower
monomials, or Q outside the stated rectangle. No theorem bounding every
possible mate into this rectangle is asserted or checked. It therefore
does not establish that every searched P has no polynomial mate of any
degree, and it does not exclude a general residual JC2 sector.

REPLACEMENT ARGUMENT: none needed. There is no unsupported bridge in the
reviewed target proof or the certificate-based finite search at this scope.

REOPENING CONDITION: A larger finite search needs new certificates and
independent replay; an unrestricted mate exclusion needs an additional
mathematical argument rather than an unstated degree cutoff.
