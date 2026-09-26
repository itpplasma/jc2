# Independent audit of Hamiltonian nonstability

22 September 2026. Fresh independent Astra Low audit using proof-audit.

VERDICT: PASS.

REVIEWED SCOPE: On a smooth projective geometrically integral curve over
any characteristic-zero field K, for a nonconstant rational v, its complete
reduced polar marking D, alpha=dv, and delta(v)=1, the space
W=H0(omega(D))/dv satisfies {a in W:delta(a) in W}=0 and
W intersect delta(W)=0. The defect description, transfer to the normalized
actual plane Keller source, full-space rational-primitive control, and
conditional finite-dimensional stability theorem pass. The displayed
transverse local expression passes; epsilon-stability remains OPEN.

FIRST BAD BRIDGE: none.

## Frozen evidence and review scope

Frozen base: 28f19566fb3eeab8d2a34c99e74668c6b950328e.
Proof SHA-256:
7bf3d1ea5dab39a0b950048896abc3715d3b755468cdb1e25ecf21fde8ace905.
Patch SHA-256:
379df5102451369b44d78659c19d74204ba2d82bf4331a85008372b24c28a0f9.
Both and all eight dependency hashes in freeze.json were independently
recomputed and match. Hash verification is provenance, not a behavioral
test. Read the candidate, refreshed plan/frontier, cached carrier contract
and unchanged source reviews, and the exact rational-slice control and
review. No new external result, CAS run, formal verification, or historical
novelty determination is claimed. This is the elementary exact-differential
versus logarithmic-differential pole argument in the stated coefficient
frame, not a claim of a new general curve theorem.

## Independent reconstruction

Since K(C) is finite separable over K(v), the derivation d/dv extends
uniquely and da=delta(a)dv. Extend constants to an algebraic closure when
checking valuations. If delta(a) belongs to W, da has at most simple poles
at D and is regular elsewhere. A pole of a of order n>0 produces a pole
of da of order n+1 with nonzero leading coefficient in characteristic zero.
Hence a has no poles and is a global constant. Geometric integrality makes
this constant belong to K. A nonconstant rational function on a proper
curve has a pole; at a pole of v of order m, dv has order -m-1. Thus a
nonzero constant cannot itself belong to W. This proves (1). Taking
delta(a)=0 proves injectivity on W, and writing an element of
W intersect delta(W) as delta(a) proves the equivalent assertion.

This reasoning covers nonsplit marks and ramification points: valuation
checking after extension is faithful. The finite principal-part space can
be defined over K as the sections of O(E)/O, where E is the finite-v
ramification divisor with coefficients e_p-1. This gives precisely the
K-linear interpretation of the candidate's geometric-point description.
Every a in W vanishes to order at least m at each v-pole and has finite
poles bounded by E. Zero finite polar parts therefore force a to be a
constant vanishing at a mark, hence zero. The principal-part map is
injective and finite-dimensional.

At a mark, for ord(a)=n>=m, ord(da)=n-1 and
ord(delta(a))=n+m. At a finite ramification point, take the formal local
coordinate with v-b=z^e. A leading term c z^(-n), 1<=n<=e-1, gives
 da=-n c z^(-n-1)dz+..., delta(a)=-(n/e)c z^(-n-e)+... .
These signs and exponents are correct. If a is regular there, da is
regular there, even though its coefficient relative to dv may have an
allowed pole. Thus the only defect modulo logarithmic differentials is
the differentiated finite polar part. For any nonzero a in W some such
polar part exists; the conclusion is stronger than a possible failure of
stability on one sampled element.

For a plane Keller pair normalized to Jac(u,v)=1, the relative identities
are exactly alpha=dv and dh=Jac(u,h)dv. On the retained generic affine
curve, the Keller equality makes dv a nonvanishing relative differential.
Its finite ramification is therefore outside that retained curve. The
polynomial derivation does preserve S, but preservation of S says nothing
about regularity at these missing points. Consequently the theorem applies
to the entire actual geometric W without borrowing a deficient hypothesis
from the control. It does not assert existence of a positive-rank Keller
example; conditionally on such W, stability is impossible. Neither the
unit-ideal property nor constant residue theorem is needed for this step.
In particular zero residues of da do not remove its higher poles.

For the reviewed control set j=2g+1 and z=x^(g+1)y-1. Directly
Jac(u,x)=-2x^(g+2)z, hence Jac(u,x^n)=-2n x^(n+g+1)z, as claimed.
The reviewed full coefficient space is unchanged when the reviewed
bracket-minus-one slice is negated to v. At either infinity, r=1/x and
V=z/x^g give V^2=u r^j-1. As V(0)=+i or -i, the first nonconstant term
of V has exact order j, so v=V/(ju) has ramification index j. Its
coefficient x^n has pole n<=2g=j-1 and differential
-n r^(-n-1)dr. This is an all-g symbolic verification of the exhibited
defect, independently of any finite CAS run. The rational mate and proper
source ideal (x^(g+1)) prevent using this control as a Keller counterexample.

For the transverse expression, extend the base derivation to the algebraic
coefficient field and choose v=b(u)+z^e. Conditions epsilon(u)=1 and
epsilon(v)=0 give epsilon(z)=-b'(u)/(e z^(e-1)). On c(u)z^(-n), the
ramification term is +(n/e)b'c z^(-n-e), with the displayed positive sign.
If b' and c are nonzero it is more singular than the permitted order;
coefficient differentiation has order -n and cannot cancel this leading
term. If b'=0 this obstruction disappears. The proof correctly leaves
actual branch motion and epsilon-stability unresolved, and derives neither
from constant residues at the distinct polar marking.

Finally, for any nonzero finite-dimensional delta-stable K-space V, extend
to Kbar and take an eigenvector f. At a v-pole of order m, df/f has at
worst a simple pole, while dv has pole order m+1. Their quotient has
positive order (at least m), so it cannot equal a nonzero scalar eigenvalue.
Thus zero is an eigenvalue. Matrix rank descends the nonzero kernel to K.
The differential constants in K(C) are K: a transcendental differential
constant would make the whole field finite separable over a constant
rational subfield and force delta=0, contradicting delta(v)=1; geometric
integrality excludes additional algebraic constants. Hence V meets K
nontrivially. This conditional suffix is valid but cannot be applied to
nonzero W, whose required stability premise has just been disproved.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: Finite-dimensional delta-stability implies
a nonzero horizontal element. The actual W cannot satisfy that premise
when nonzero. The finite missing principal-part carrier remains available
for a different argument with additional source constraints.

UNNECESSARY DEPENDENCIES: Constant adjoint descent, source-unit-ideal
generation, and constant residues are not premises of the curve theorem.
They only identify the previously considered source module and explain
why known results do not repair raw derivative stability.

NON-CLAIMS: No epsilon-stability verdict, novelty, excluded Keller class,
unit producer, inverse identity, or polynomial counterexample. The result
obstructs a proposed mechanism; it does not invert a map. Its pole-order
proof is on complete curves and supplies no inverse criterion for the
three-dimensional control with surface fibres.

REOPENING CONDITION: A changed derivative, corrected connection, or
principal-part constraint needs its own exact carrier and proof. Constant
residues alone cannot reopen raw delta-stability for nonzero W.

Only this review file was written; candidate, authority, index, commits,
and pushes were unchanged.
