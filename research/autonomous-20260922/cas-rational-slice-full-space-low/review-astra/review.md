# Independent review of the full rational-slice logarithmic space

22 September 2026. Fresh Astra Low proof and exact-computation audit.

VERDICT: PASS.

REVIEWED SCOPE: For every integer g>=1, the displayed nonsingular polynomial
u, rational bracket-minus-one slice q, complete genus-g generic curve,
complete q-polar marking, entire logarithmic coefficient space, its full
polynomial saturation and proper source ideal, and nonexistence of a polynomial
mate. This is a source-plane carrier control, not an actual Keller source.

FIRST BAD BRIDGE: none.

## Frozen evidence

Base: `bd4c254e5d3f308c486f79cba26493db8985df54`.
Candidate patch SHA-256:
`0135466caeaabae49826bb96c344e3350d31475947d5983e2b11e78a671022ef`.
Proof SHA-256:
`ba57c639349948f3d640ca97039c29adacdbf9ee0bd5d9765482e53bfd78610e`.
All four hashes in ../freeze.json were recomputed. The patch replayed in an
empty temporary directory and reproduced proof.md, check.py and results.json
byte for byte. The original checker passed (exit 0). The independent oracle
also passed (exit 0), with results retained in oracle-results.json.
It checks exact discriminants, curve-coordinate differentiation modulo the
curve equation, both zero-fibre component residues, and both infinity branches
for g=1,...,5. It rejects a sign-mutated derivative. This independently checks
geometric formulas rather than only duplicating ambient Jacobian differentiation;
finite cases do not establish the universal theorem.

## Independent reconstruction

The critical equation u_y=2*x^(g+2)*z gives x=0 or z=0. The corresponding
u_x values are 1 and j*x^(j-1), respectively, proving nonsingularity everywhere.
With u fixed, differentiating z^2=u/x-x^(2g) gives
(d/dx)(z*x^(-g))=-j*u/(2*z*x^(g+2)). Since Jac(u,x)=-u_y,
the stated q has bracket -1. These are rational identities; evaluating them
on their dense domain suffices.

The generic affine source equals the indicated ring in x,x^-1,Y: the formula
x*(z^2+x^(2g))=u inverts x, and y=(Y+x)/x^(g+2) gives the inverse map.
The polynomial f=x*(u-x^j) is squarefree even over the algebraic closure of
K, hence the smooth double cover is geometrically integral. Its 2g+2 branch
points and two unramified infinity points give genus g. Exactly p0 and the
two infinities are removed. At p0, x,Y have orders 2,1, so q has order -j.
At infinity put r=1/x and V=Y/x^(g+1). Then
V^2=u*r^j-1 and q=-V/(j*u). The two branches V=+i and V=-i are smooth,
and both q-values are finite nonzero. All other finite branch points have
x a unit and Y a simple zero, giving precisely j simple zeros of q.
This also independently balances its zero and pole divisors.

A differential with a sole allowed simple pole at the K-rational p0 has
zero residue by the residue theorem, so is regular. For x^i*dx/Y the
orders are 2i at p0, zero at other finite branch points, and g-1-i at each
infinity; thus i=0,...,g-1 gives g independent regular sections. The genus
calculation proves completeness of this basis, including g=1. Wedge with
du sends these to -2*x^(g+1+i); this verifies the coefficient sign directly
from du wedge dx=-u_y*dx wedge dy.

For every scalar c, any nonzero multiple of u-c in C[x,y] has y-degree
at least two: its y-leading coefficient is x^(2g+3) times a nonzero
polynomial. Thus C[x] injects into the entire ring S/(u-c), not merely a
chosen component. This proves independence of all displayed generator
specializations, including the reducible c=0 fibre. Reduction and cancellation
in the domain S prove (u-c)-saturation; iteration through the linear factors
of an arbitrary base denominator proves full B-saturation. Conversely each
member of W has a common B-denominator, so this saturation establishes
M=W intersect S with equality. Independence over B follows from algebraic
independence of x and u. The source ideal is exactly (x^(g+1)), since every
generator is its multiple and the first generator generates that ideal.

For clarity, the three components of u=0 are distinct and reduced generically:
u=x*(z-i*x^g)*(z+i*x^g). Each latter factor is primitive linear in y and
irreducible (its y-coefficient x^(g+1) is coprime to its constant term).
Neither has x=0, and the opposite factor is generically nonzero there.
Consequently ord_E(u)=1 on each of these two components. The residues
of u*q are exactly -i/j and +i/j.

The derivation D=Jac(u,-) is nonzero on the geometrically integral generic
function field. If a D-constant were transcendental over K, the whole
one-variable function field would be finite separable over the resulting
constant rational field; uniqueness of derivation extension would force
D=0. All D-constants are therefore algebraic over K, and geometric
integrality gives exactly K. A polynomial mate v would consequently satisfy
v+q=h(u). For a pole of order m of h at zero, its order on either E is -m.
Cancellation against q requires m=1, and then demands two different leading
coefficients for the same h. This proves the optional all-degree mate exclusion.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: The actual-Keller unit-section consumer
is untouched. This full generic logarithmic space has a proper source ideal,
so it cannot satisfy the actual module's source-unit-ideal hypothesis.

UNNECESSARY DEPENDENCIES: Neither the earlier selected-module control nor
any finite CAS sweep is needed for the universal proof. The saturation proof
requires no smoothness or irreducibility of special fibres.

NON-CLAIMS: No universal producer, new genus exclusion, novelty assertion,
polynomial Keller counterexample, or unrestricted inverse identity. No
uniform special-fibre cohomological injection is proved. The complete-curve
pole argument is not an argument about surface fibres in dimension three.

REOPENING CONDITION: A changed curve, polar marking, coefficient convention,
or saturation claim requires fresh review. Using this carrier for an actual
Keller source requires a new adapter preserving its entire source module.

Only this review and its independent oracle/output were written. No authority
file, index, commit, or push was changed.
