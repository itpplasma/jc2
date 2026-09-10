# Counterexample construction and exact sparse search

Original plane JC2 remains OPEN. No polynomial Keller counterexample was
found. This packet records exact construction obstructions and exhaustive
searches of explicitly bounded sparse families, not an exclusion of all
polynomials in a degree sector.

The subsequent [coverage and strategy packet](coverage/README.md) closes
the entire two-lower cluster family mathematically and records cancellation
of those jobs. Its replacement has a proved minimum support shape; the
first 256 cases passed the line and axis gates but were excluded by exact
mate certificates. See [the next search specification](strategy/NEXT-SEARCH.md).
The original manifest remains the frozen first-wave record at commit
0b3f3cd; later integration records pin their own inputs.

Integration base: remote main `182b240`, pulled and read before publication.
Its new boundary analysis rejects identifying the two chart ends with the
removed normalization boundary and proposes constraints on interior
coefficients. Those author conclusions are not dependencies of our proofs.
Its `critical-point-filter.md` independently states the same old-template
exclusion proved here; our multiplicity calculation makes explicit why
denominator roots cannot exhaust the elimination polynomial. The new
diagonal theorem is a separate filter: for a,b>=2 its excluded first
components can have nowhere-vanishing gradient. That necessary condition
alone therefore does not rescue this particular construction family.

The subsequent claimed interior collapse at `5bdc306` has an exact
[counterexample to its classification](interior-correction.md):
P=x^2 y^4+y. More generally x^A y^B+y has nowhere-vanishing gradient
and the required rectangle, extreme rows, and strip for every relevant
A,B>=2. Thus these gradient-only systems have explicit solutions at all
the displayed sector sizes. None of these controls has a polynomial
Keller mate, by the diagonal theorem after exchanging the coordinates.
Remote `182b240` subsequently corrects its original classification to
include the omitted branch. Our counterexample remains pinned to the
earlier incorrect statement; the uniform controls and mate exclusions
remain valid after that correction.

## Construction outcomes

The Laurent control descends to the rational plane pair

    W=(y^2-1)/x,
    P=W^2+y,       Q=W^3+(3/2)yW+(3/8)x,
    [P,Q]=-3/8.

Its inverse-sheet degree in C(x,y) is FOUR. The previously computed degree
eight belongs to C(v,t), with x=v^2 and y=vt, a double cover of this source.
Indeed, writing U=P,V=Q gives

    W^4-6UW^2+8VW-3U^2+3=0,
    y=U-W^2,       x=((U-W^2)^2-1)/W.

The quartic is irreducible: as a polynomial in V over C[U,W], its two
coefficients 8W and W^4-6UW^2-3U^2+3 are coprime. It is primitive and
linear over C(U,W), so Gauss's lemma, applied also in W, proves
irreducibility over C(U,V). The reconstruction proves the claimed degree.
This pair has poles and is not a polynomial counterexample.

[The source-chart obstruction](target/all-monomial-charts.md) excludes
every substitution x=X^r, y=epsilon+X^s Y with positive integers r,s and
epsilon=+1 or -1, followed by ANY rational target modification. Polynomial
descent holds exactly when s>=r, but a nonzero constant Jacobian cannot be
restored. Two valuations above the same target divisor give the obstruction;
both are retained in the same original source field. Independent review
is recorded in [the review](review/report.md).

[The gradient theorem](critical-review.md) excludes every first component
P=(y+x^a F(y))^p+x with a>=1, p>=2 and deg F>=2, at ALL possible degrees
of a polynomial partner Q. Its exact elimination polynomial necessarily
has a root reconstructing P_x=P_y=0. The controller reviewed the degree
and bad-root multiplicity argument; [direct gradient replay](check_critical.py)
independently substitutes into derivatives of the original P in six cases,
including the earlier arbitrary-jet parameters. This is an author proof
with mathematical review and supporting replay, not formal verification.

## Exhaustive finite searches

Both searches allow ALL complex coefficients for Q in the stated rectangle.
They solve [P,Q]=1 exactly; rescaling Q covers every nonzero constant.

The target search now has a stronger mathematical conclusion:
[the one-lower-monomial theorem](sparse/one-lower-theorem.md) excludes its
entire first-component family for EVERY complex lower coefficient and
EVERY degree of polynomial Q. The proof combines critical-point witnesses
with [the diagonal theorem](diagonal.md), which excludes x+F(x^a y^b)
for a>=1, b>=2 and any nonconstant F. The finite search below retains
its original certificates and bounds; it motivated this all-degree repair.

| First-component family | Q support | Cases | Outcome |
| --- | --- | ---: | --- |
| x+x^6 y^12, plus zero, one, or two lower monomials | 0<=i<=9, 0<=j<=18 | 15,665 | All excluded |
| x+x^32 y^40, plus zero or one lower monomial | 0<=i<=48, 0<=j<=60 | 5,401 | All excluded |
| x+x^32 y^40, plus two lower monomials in the small window below | 0<=i<=48, 0<=j<=60 | 15,664 | All excluded |

For the first row the lower exponents range over 0<=r<=6, 0<=s<=12,
excluding (0,0),(1,0),(6,12). One-term coefficients range over {-2,-1,1,2};
two distinct lower terms independently have coefficients in {-1,1}.
There are 88 allowed lower exponents, hence 1+4*88+4*binom(88,2) cases.
The baseline is the zero-term case.

For the second row, lower exponents range over 0<=r<=32, 0<=s<=40,
excluding (0,0),(1,0),(32,40), with coefficient in {-2,-1,1,2}.
These are the rectangles for (alpha,beta,p,q)=(4,5,8,12), giving total
degrees (72,108). Of the 5,401 cases, 5,248 have explicit torus critical
points, 124 have axis critical points, and the remaining 29 are excluded
by exact linear certificates within the stated Q rectangle.

For the third row the two distinct lower exponents range over
0<=r<=6, 0<=s<=12, excluding (0,0) and (1,0). Each coefficient is
independently +1 or -1. There are 89 allowed lower exponents, giving
4*binom(89,2)=15,664 cases. The compiled exact search took 192.846
seconds. Independent sparse dual replay verifies all 46,819,696
monomial identities and cross-checks the lookup with direct symbolic
differentiation. No candidate survived. This result retains both its
finite coefficient alphabet and its Q rectangle; it is not covered by
the unrestricted one-lower theorem.

The torus filter for P=x+x^A y^B+c x^r y^s sets

    u=x^(A-1)y^B=s/(rB-sA),
    v=x^(r-1)y^s=-B/(c(rB-sA)).

When both denominators and (A-1)s-B(r-1) are nonzero, the monomial map
on (C*)^2 is surjective, so these nonzero values are attained. They give
1+Au+crv=0 and Bu+csv=0, proving both gradient entries vanish.
For s=0,r>=2, use y=0 and x^(r-1)=-1/(cr).

The small rectangle is a computational calibration family, not a claim
that its degrees survive every literature filter. The second rectangle
is one sparse family at the repository's proposed smallest remaining
degree pair. Neither searching it nor excluding it decides unrestricted
JC2. In particular, the remote assertion that the entire search space
has collapsed to one degree pair is too strong: a smallest surviving
pair does not exclude higher degrees. No such implication is used here.

## Computation, certificates, and reproduction

Python orchestrates sparse elimination; FLINT performs exact rational
arithmetic through python-flint 0.9.0. On this run, replacing Python
Fraction by FLINT reduced the identical 15,665-case search from 35.163
seconds to 9.837 seconds. The second search took 0.377 seconds because
the mathematical prefilter left only 29 linear systems. Timings are
single runs, not hardware-independent benchmarks.

Every linear exclusion carries a rational functional lambda with
lambda([P,x^i y^j])=0 for all allowed monomials and lambda(1)=1.
An independent verifier differentiates the original monomials, without
importing the solver, and checks those identities. The first search
passes 2,976,350 monomial pairings, including the constant Q monomial.
Positive and deliberately corrupted-certificate controls are included.
Compressed JSON files retain the actual certificates, not just counts.

From the repository root, use the local uv environment:

    uv pip install --python research/cx-20260910/two-ended-falsify/.venv/bin/python sympy==1.14.0 python-flint==0.9.0
    research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/sparse/search.py
    research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/sparse/target_search.py
    research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/review/verify_independent.py
    research/cx-20260910/two-ended-falsify/.venv/bin/python research/cx-20260910/two-ended-falsify/counterexample-attack/review/verify_target.py

Re-running searches regenerates compressed files and timing records;
the audit hashes identify the committed evidence, not a claim that gzip
timestamps or execution times are deterministic.

All new proof text and code were derived locally. No external proof or
implementation was copied. The repository dashboard and other workers'
files are preserved under the user's write-directory restriction.

[The prior-art comparison](novelty.md) establishes no historical novelty
claim for either the degree target or our newly derived lemmas.
