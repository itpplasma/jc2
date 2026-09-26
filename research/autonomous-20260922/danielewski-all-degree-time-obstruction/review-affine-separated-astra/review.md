# Independent Astra Low review: affine-separated exclusion

22 September 2026. Frozen commit:
`cd1b355c3e5e07d2a31a5aa32e3d9f6e195b5506`.
The worktree diff against this commit for the proof, checker, and two
boundary dependency files listed below was empty. Author and reviewer are
independent; this review edits no author files or authoritative state.

VERDICT: PASS

REVIEWED SCOPE: For every complex a != 0, every regular F in
B_a = C[x,v,w]/(x^2w-v(v-a)) expressible in its displayed function field as
A(x)H(v)+B(x), with rational A,B,H, has no regular mate with nonzero
constant bracket. More precisely, if both retained-line restrictions have
degree at least two, F has a critical point. Polynomial target changes
preserve the resulting exclusion when they actually produce such an output.

FIRST BAD BRIDGE: none.

## Validity and exceptional cases

On D(x), regularity places F in C[x,x^-1,v]. Linear independence of a
nonconstant H and 1 rules out finite poles of H, and nonzero finite poles
of A or B. Equivalently, after H is polynomial, any nonconstant v
coefficient recovers A as a Laurent polynomial, and then its constant
coefficient recovers B. A=0 and constant H reduce to a function of x;
regularity forces that function to be polynomial and its boundary values
constant. If A has no zero-fibre pole, B cannot have one either.

For a genuine pole m, restriction to the actual curves v=0,w=0 and
v=a,w=0 forces H(0)=H(a); subtracting this value makes B polynomial.
At the generic point of either retained line, x is a uniformizer and
v-r=x^2w/(v-r') has order two. No polynomial B can cancel a negative
order in the separated term. Thus 2s_r >= m. A nonconstant restriction
requires equality, and the two degree bounds force m=2s and equal exact
root multiplicities s >= 2. This accounts for odd m, unequal
multiplicities, and constant restrictions rather than discarding them.
The formula w^s times a unit is also valid locally at (0,r,0): the other
root factor and the remaining factor of H are units there.

Assuming submersivity, along v=w=0 with x != 0 the derivative is B'(x)dx.
At its endpoint x=0 the separated term has zero differential because
s >= 2. Hence B' has no complex zero and B=bx+d with b != 0. A simple
nonzero root of C=x^m A yields a critical point by surjectivity of H.
This includes all finite roots because C(0) != 0.

If H has d degree and r >= 2 distinct roots, H' has precisely d-r zeros
counted with multiplicity at those roots, leaving r-1 derivative zeros
elsewhere. Thus a nonzero critical value t exists; no classification of
critical-value polynomials is needed. At its critical abscissa v=beta,
submersivity requires b+tA' to have no zero in C*. A nonzero Laurent
polynomial with that property is a Laurent monomial: multiply by its
lowest power to obtain a polynomial with nonzero constant term and use
algebraic closedness. The lowest exponent is -m-1 with nonzero
coefficient -mtC(0), so

    A'= -m C(0)x^(-m-1) - b/t.

Its Laurent primitives are exactly C(0)x^-m-(b/t)x+e: differentiation
in characteristic zero has only constants in its kernel, and no x^-1
term requires a logarithmic primitive. This is a univariate identity,
not a change of function field or an integration parameter depending on v.

The forced C has degree m+1 and nonzero constant term. Its derivative has
at most one nonzero root, simple when present. If all C roots were
multiple, C would therefore have at most one root of multiplicity at most
two, contradicting m+1 >= 5. This also handles constant C, e=0, and every
higher root multiplicity. Every critical point constructed off x=0 is an
actual surface point via w=v(v-a)/x^2. Smoothness follows directly from
the hypersurface gradient, and a nonzero bracket cannot occur at a
critical point of F.

## Dependency closure and source applicability

The sole imported exclusion is the unchanged boundary-line theorem and
its independent scoped review. Its exact conclusion supplies the two
degree bounds for any regular bracket pair, after rescaling its nonzero
constant bracket. I read and reused that review, including its actual
plane-chart adapter and checked Gwozdziewicz theorem; I did not repeat its
primary-source audit. The new critical-point theorem itself uses only
univariate polynomial algebra and the literal local rings of this surface.
The variable-leading and rational-time theorems, cubic decoder, and any
universal source-normalization claim are unnecessary dependencies.

The carrier is this exact B_a with its displayed generators. A is a
rational coefficient, not a new source coordinate. No transfer from a
hypothetical arbitrary Keller source into this separated class is proved.
The field pair x,v/x^2 has bracket one and a pole on the other retained
line; consequently regular-mate exclusion cannot be used as rational-mate
exclusion or as a trace-regularity assertion. General mixed outputs remain
outside the theorem.

## Computation and novelty

The author checker passed on replay under Python 3.14.6 / SymPy 1.14.0.
The independent oracle uses direct ordinary gradients in the plane chart
v=x^2u, w=x^2u^2-2u and Groebner ideals over QQ, localized by zx-1.
It obtains proper critical ideals for additive, simple-coefficient,
high-multiplicity-coefficient, and constant-coefficient examples. The
one-root submersion and the mutation deleting the nonlinear term have
unit critical ideals. It returned:

    PASS: four proper localized gradient ideals; one-root and deletion controls are unit ideals

This independently tests critical-point existence without reproducing the
author's bracket formula or chosen remainder polynomial. It is not the
all-degree proof. No new literature novelty judgment is supplied; the
surface's known literature identification does not affect proof validity.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the stated application to a target-changed
pair requires an actual target automorphism producing separation. No
producer is established.

UNNECESSARY DEPENDENCIES: all time-form, trace, decoder and leading-degree
results; only the reviewed retained-line exclusion is imported.

NON-CLAIMS: no exclusion of arbitrary mixed regular pairs, no rational-mate
exclusion, no unrestricted JC2 conclusion, and no novelty certification.

REOPENING CONDITION: changed carrier, changed separation variables, or
changed boundary theorem hypotheses require renewed review. No Max
escalation was needed.

## Frozen file hashes (SHA-256)

- affine-separated-exclusion.md: `8de48d8dd87602c83bc1f0c410e5dce2ff4ecdf454987923d8b1ba4a4730015b`
- check_affine_separated.py: `00c9d58351ded51a965ab65992e1e3ad732dbedbf93e2573ca096424e2439e3b`
- boundary-line-obstruction.md: `1306f08e862c8dee911dbbd1d982d11145351a12ec76be799a83a066357b621d`
- review-boundary-astra/review.md: `afed61bacddfd7d3089039a135f868bbf608ec05b8b5a19f919f3552420e8368`
- independent oracle.py: `c138ab3ebf94d4c6a5b61da1c583932c8d90dd3d4c9288f22b70e3a7e22b52d5`
