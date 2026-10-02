# Q1 source coefficient curve and complete root restrictions

The investigation produces a reviewed unbounded necessary root condition
from the actual source coefficient row. It also identifies precisely why
cyclic character and exactness do not remove the first q1 resonance.
No additional condition from finite support of both P,Q was produced.
Two Sol workers were reused without grandchildren or shared-state edits.
There were no commits, pushes, remote hosts, or cluster operations.

## Source and frozen evidence

The source is the actual q1 RNS pair with d=rg, e=sg, g>=3, p>=2,
leading y coefficients A(x)^r and beta A(x)^s, deg A=gp, and nonzero
constant Jacobian kappa. The reviewed both-output finite residue row is

    B'-(A'/gA)B=c,       c=-kappa/(rg)!=0, B in C[x].

The coefficient curve a^g=A is auxiliary, not the original Keller field.
The character worker derives rational B by a finite coefficient residue
before adjoining a, then excludes every finite pole by the exact row.
Its final packet is `sol-20261002-q1-cyclic-character-continuation.md`,
SHA-256 `befc0490ddd4b502eb5ac0b996e76711280c256e3c3d6d70fc1eae27ec69168c`.
Its initial freeze is HEAD `0834ff993c8a30b2fb00f1ac793e3b362bb98c1e`,
full staged-plus-unstaged patch digest
`699432be495b692e5a01b51a02fbe8b8e9ccc51fbe7f0560c84a69fd1de8ade7`.
The packet records exact input hashes. Concurrent controller commits
were preserved and did not change worker ownership.

The root classification packet is `sol-20261002-q1-global-root-continuation.md`,
SHA-256 `3204bb67d37dc9d0b42d8f77c0a84dce754406ef394b2b838957669d831dc656`.
Author and reviewer observed HEAD `a85f42fba21617d29fa86724766b9cb65f26665a`
with empty full tracked patch, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Fresh independent Sol review `sol-20261002-q1-global-root-independent-review.md`
passes the exact necessary-row scope; SHA-256
`fb9c8e97d843ac59475b47c6fe4d7fd7d28dc1e71df31954752509afe06507d1`.
Controller alone decides admission and promotion.

## New source necessary producer

Every polynomial solution has deg B equal to 1 or p. Degree one forces
A=a0(x-alpha)^(gp). In the degree-p branch B is squarefree, every root
of A is a root of B, and at EVERY root alpha of B its A-multiplicity is

    m_alpha=g(1-c/B'(alpha)) in Z>=0, m_alpha!=g.

Roots with m_alpha=0 are retained; the sum of all multiplicities is gp.
These conditions are also sufficient for the coefficient row.

Put h=gcd(g, all positive m_alpha) and n=g/h. The minimal cyclic degree
is n, rather than automatically g. The rational function B^n/(A^(1/h))
has pole degree

    M=sum_(m_alpha>g)(m_alpha-g)/h.

Its logarithmic derivative is n c/B. At infinity it has a finite nonzero
value and local degree p-1, so M>=p-1. This is an exact unbounded source
restriction including every finite pole and infinity. In particular,
if n=1, then M=p-number_of_distinct_roots(A), forcing one distinct root.
Thus a g-th-power A must have the form a0(x-alpha)^(gp), with the full
solution family B=c(x-alpha)/(1-p)+C(x-alpha)^p.

## Sharp controls and first resonance

For every g>=3 and p>=2, the coefficient-row control

    A=x^(g+p-1)(x^(p-1)-1)^(g-1),
    B=-kappa/[r(p-1)]*(x^p-x)

has minimal cyclic degree g and attains M=p-1. Its complete normalized
coefficient curve has

    2 Genus-2=(p-2)g-p+1-gcd(g,p-1).

Genus is unbounded with p for each fixed g>=3. All infinity branches
are unramified over x-infinity and are retained. These controls satisfy
only the source necessary row; they do not construct a Keller pair.

The source coefficient b=B/a transforms by the inverse character of
mu_n. At infinity its possibly nonzero limits transform with the chosen
branch, so character does not force a chosen b_infinity to vanish.
The actual Q coefficient b at exponent 1-d differs from the scalar
common-Phi coefficient b_infinity at that exponent. Constant-character
divisibility n|j applies only to independently constant actual coefficients
strictly above that first resonance. It cannot be used to manufacture
the missing strict q1 y-gap.

## Remaining full-source obligation

The descent lead owns the complete formal common-gap adapter and its
first-resonance strip. The remaining producer must use actual finite
support of both outputs beyond the row to constrain or exclude the
nontrivial cyclic-degree controls. Exactness, character, curve genus,
and finiteness of the existing residue expression do not supply that
extra condition. The new root inequality and trivial-cyclic classification
are source narrowing; they do not prove degree one or an inverse identity.
