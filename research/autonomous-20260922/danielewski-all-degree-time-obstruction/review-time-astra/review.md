# Independent Astra audit: all-degree rational-time obstruction

22 September 2026. Reviewer is independent of the author. No authoritative
state is changed by this review.

VERDICT: PASS

REVIEWED SCOPE: Theorems A and B, Corollary C (including its sharper actual
root-multiplicity condition), the stated positive-genus conclusions, and
finite-separable-field trace transfer to the displayed original plane map.
These exclude only the specified first-coordinate classes, including after
a polynomial target automorphism of a proposed pair. They do not exclude
arbitrary regular bracket-one pairs on the surface.

FIRST BAD BRIDGE: none.

## Frozen input and provenance

Base commit: `028f36e592eafa998160ecd98f3747bb053f52ce`. Both reviewed files
are committed there and had empty path-scoped diffs against that commit.

| File | SHA-256 |
| --- | --- |
| `proof.md` | `86b744a4437fc41c710b35b360ea06458b8af2e63fb1b0aadd78872e4cfe8f9e` |
| `check_exact.py` | `4f5db5ba72362f9d1f9ef0fdea4d2872ee75122b43edc36641c04e7debe1a334` |

Read root instructions, PLAN, frontier context, proof-audit skill and the
triggered mathematical contract. Compared the exact D0/07 onset proof and
its independent review; consulted the rational-deformation scoped review
for the decoder and the actual C3 control. The D0 onset argument is also
reconstructed here, so no unreviewed D0 extension is imported. No literature
priority determination or new external theorem application is needed.

## Reconstruction of both onset bounds

On a geometric generic component over the algebraic closure of C(T), x is
nonconstant: a constant x would leave only finitely many z values because
the equation is monic. At every place over a finite x value, z is integral
over the valuation ring, hence finite. Generic separability follows from
characteristic zero and the nonconstant rational map F; in particular the
generic equation on x nonzero is reduced, and H_z is nonzero in each
component field. One can also see reducedness by generic smoothness of
this rational function on the smooth chart.

Choose x=tau^(-e) at infinity. Its Laurent expansion has a finite prefix
before the first coefficient c outside C. For that prefix beta and
exponent lambda, expand H_0(x,beta+x^lambda Z) as a finite Laurent
polynomial over C[Z]. Its highest exponent L must equal m: otherwise its
leading coefficient either vanishes at the transcendental c or cannot
supply T*x^m. Thus P_m(c)=T. The derivative P_m'(c) is nonzero, giving
E=m-lambda. The monic Z^N term implies N*lambda<=m, which proves the
infinity estimate without assumptions on earlier clusters or jet length.

At x=0 the constant coefficient of z is a root a_0 of the constant
polynomial H_0(0,z), so it lies in C. There is a first non-C coefficient
at an exponent lambda>0. This time the smallest exponent of the same
finite Taylor polynomial must be m. Its derivative gives E_0=m-lambda.
If a_0 has exact multiplicity s, the Z^s coefficient has order precisely
s*lambda: the Taylor coefficient H_0^(s)(x,beta)/s! is a unit at x=0.
Consequently m<=s*lambda and E_0<=m*(1-1/s). Repeated roots cause no gap.
Discreteness of the Puiseux exponents makes both prefixes finite; neither
argument assumes that the full expansion terminates.

## Exhaustive places and exactness obstruction

Direct differentiation on F=T gives dG=-kappa*eta, with
eta=x^(m-h) dx/H_z. At infinity its order is
e*(E-m+h-1)-1, and at zero it is e*(m-h+1-E_0)-1.
The stated two inequalities give order at least -1 in both cases.

At every other place x has a nonzero finite value and monicity forces z
finite. The generic fibre of the regular function on G_m times A1 is
smooth: each positive-dimensional critical component maps to a constant
in characteristic zero, and there are finitely many such components and
isolated critical points. On this smooth fibre the nonzero Hamiltonian
field has a regular dual time form. Thus apparent H_z denominators at
finite nonzero x are removable. This explicitly accounts for every place;
it does not assume that the x=0 branches remain on the original surface.

The form is nonzero because x is nonconstant in characteristic zero.
A rational primitive with a pole of order r has differential with pole
order r+1>=2. Since eta has only at-most-simple poles, any primitive would
be globally regular on the complete component, hence constant, a
contradiction. Strict inequalities give integral orders >=0, so a nonzero
holomorphic differential and genus at least one. Geometric disconnectedness
does not matter: the contradiction applies componentwise, and a rational
function from the original field restricts to each component field.

## Literal surface and field transfer

For the stated normal form, x^(nM)F is monic of v-degree dM+r after a
constant rescaling. All lower levels have degree at most dM-1. Its
x=0 polynomial is exactly b_M(0,v)*p(v)^M; monicity of b_M in v prevents
degree loss on specialization, and squarefreeness of p bounds each
multiplicity by M+r. Hence m=nM, h=n, N=dM+r give the claimed infinity
inequality and the sufficient finite inequality M>=(n-1)r. The sharper
condition using the actual largest multiplicity follows directly.

For n=d=2 and r=0 or 1 these hypotheses hold for every M>=1. With r=1,
M>=2 makes both inequalities strict; with M=1 strictness follows precisely
in the stated three-distinct-root case. No division by a nonconstant
leading coefficient or unsupported normal-form producer is used.

For the decoder, write p(k)=k(3k-2). The inverse field expressions
s=x/p(k), t=(k-1)*p(k)^2/x^2 give L=C(x,k), whereas K=C(x,v) and
v=k^3-k^2. The polynomial k^3-k^2-v is irreducible over C(x,v) by Gauss's
lemma and its linearity in v, so [L:K]=3. The replayed source Jacobians
identify the restriction of the actual plane Hamiltonian derivation with
the surface derivation. Uniqueness of extending a derivation to a separable
algebraic extension implies commutation with every K-embedding in a normal
closure, hence with trace. Therefore Tr(Q_0)/3 would be a rational mate
in K whenever Q_0 is a plane rational mate. Trace regularity is neither
assumed nor needed. The same proof works for any finite separable extension.

## Computation and hostile controls

The author checker ran successfully under Python 3.14.6 and SymPy 1.14.0,
with the frozen checker hash above. Its identities validate the maps and
examples; they are not evidence of universal nonexistence by finite search.

The separate `independent_oracle.py` uses the Kummer projection to the
v-line for F=v*w^M. Its normalized curve is
x^(2M)=v^(M+1)*(v-a)^M/T. Riemann--Hurwitz gives
g=(M+1-gcd(2M,M+1))/2. Direct ramification orders of the time form give
a simple pole at v=0 when M=1, and regularity for every M>=2. The script
checks M=2 through 30 as calibration only. On the n=3, M=1 countercontrol
the corresponding curve has genus zero and the time form has a double
pole over v=0, exactly permitting the exhibited rational primitive.
This oracle uses normalization ramification and Riemann--Hurwitz, not
the onset inequalities being audited.

The variable-leading-coefficient and M=0 rational mates fall outside the
stated hypotheses. The actual C3 map has two-dimensional level sets, so
the complete-curve pole-order argument does not apply to it. Its replayed
Jacobian and collisions are preserved, not contradicted.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: If a lawful target automorphism puts
either member of a proposed regular pair into Theorem A's class, that
pair is excluded. Existence of such an automorphism is not proved.

UNNECESSARY DEPENDENCIES: The proof needs no trace regularity, surface
Euler characteristic, finite target map, missing-prime marking, universal
integrality, or historical finite-jet computations. The exact K-field and
bracket suffice for the obstruction; the decoder is needed only for the
original plane corollary.

NON-CLAIMS: No unrestricted JC2 conclusion, arbitrary surface-pair
exclusion, universal leading-coefficient normalization, historical novelty
claim, or unconditional source adapter is supplied.

REOPENING CONDITION: A changed onset equation, decisive carrier/bracket,
leading-coefficient guard, or source application requires renewed review.
Extending to arbitrary regular pairs needs additional mathematical input
beyond this valid scoped obstruction.
