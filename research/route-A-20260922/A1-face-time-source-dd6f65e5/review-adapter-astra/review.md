# Independent audit of the A1 face-time source adapter

22 September 2026. Fresh Astra Low proof-audit. This review is separate
from the ST valuation review and treats ST as an explicit conditional input.

VERDICT: PASS WITH SCOPE, CONDITIONAL ON ST.

REVIEWED SCOPE: Section 3's implication from the reviewed actual W16
common-face data and the stated single-output ST theorem to CF, including
compatibility with the reviewed singular-source chart adapter. The
multiplicity filter is an all-degree necessary condition for this exact
source data. The explicit family verifies infinitely many first-output
instances, but does not establish a new Keller class beyond the previously
reviewed affine-line exclusions. Historical novelty is unresolved.

FIRST BAD BRIDGE: none in ST plus actual reviewed common-face data implies
CF. An assertion that the displayed family proves strict enlargement of
previous Keller exclusions would be unsupported; the packet supplies no
such separation witness.

## Frozen inputs

Review freeze: commit 3cde172f4439a4173be68883776205a3f7114d8c.
The packet arrived in be68686ffc03d2acb42e447422ebb05849866d98.
The following SHA-256 values were independently recomputed:

- proof-1.md: 10d911c5878716496fe7c67a2069c7eea09d7c40cddfabc3b2a36a1966d21bb1
- proof-2.md: 9f26ac98796a43f5b5019e980d38cedfe06d180e2262a67dc94285de6e727ae3
- proof-3.md: 1f5b603ae7b9bb0c8650c80735b0819c29f657b69e9723eeb3b89c062bbaeb5a
- research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md:
  a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d
- its review-luna-20260922/review.md:
  57e92fecc1c7bd5befe424cd92933c05cfa4109594daa2b5d2da1bb89dd151a7
- research/autonomous-20260922/singular-chart/review-luna/review.md:
  47f7cad698f8624ea6aaac36a771c5a85c89bab709a188e052a8819d88516a27

Read the scoped graph slice, exact common-face source and review, repaired
singular-chart review, candidate, and the previously reviewed affine-line
consumer in danielewski-all-degree-time-obstruction/review-boundary-astra.
The latter reuses its checked Gwozdziewicz Theorem 1.1. No external theorem
was newly imported or independently re-proved here; in particular the BGV
premise retains its existing QUOTED-CHECKED status. Hashes are provenance
checks. No CAS run, ST valuation audit, or formal verification is claimed.

## Exact source-to-ST map

The W16 source normalization uses a linear change of ORIGINAL source
coordinates and constant target rescalings. Hence P remains an actual
polynomial on the unchanged plane, monic of y-degree d equal to its ordinary
total degree. The chosen x has actual missing-prime pole order q>=1.
Its admitted chart satisfies x=u^(-q), y=u^n c-L(u), n=q+e, with e the
normal ramification index and L a Laurent polynomial. The chart is a cover
chart, not a new source plane; neither u nor L is asserted to lie in the
literal target algebra.

Put z=u^n c only on the Laurent overlap. The reviewed definition of eta
by all coefficient valuations gives eta rational and positive, eta<=q,
and EVERY monomial of Abar=P(u^(-q),z-L(u)) has weight at least -eta*d.
The leading z coefficient is exactly one. These are exactly ST's hypotheses;
no finite truncation, chart-only polynomial replacement, or regularity of
L at zero is added. With ell clearing eta, multiplying the substituted
polynomial by t^(ell*eta*d) gives ST's polynomial K. Terms above the first
face have strictly positive t exponent and disappear at t=0.

The reviewed common face is F=H^a, d=a*g, with
H=u^(-eta*g)h(u^eta*z). Thus the exact t=0 polynomial is f=h^a.
If h has distinct roots r_i with multiplicities m_i, ALL roots of f are
these same roots with multiplicities s_i=a*m_i. This includes zero: W16
specifically forces a nontrivial zero-root multiplicity between 1 and g-1.
Monicity leaves no omitted root at infinity in f. Clearing fractional
weights changes neither h nor its root multiplicities. Therefore

    (q+eta)*s_i <= eta*d
       iff (q+eta)*m_i <= eta*g.

The cancellation uses a positive integer and preserves equality. Assuming
ST, the actual polynomial Q is in particular a rational mate with the
same nonzero constant bracket, so CF follows. The identical computation
for the other output introduces no different marking or field. It is
unnecessary for the contradiction.

Here g denotes gcd(d,N); it must not be confused with the deck-stabilizer
integer called g in the singular-chart packet. Nor are q, e, eta, residue
degree, and root multiplicity interchangeable. The ST adapter itself needs
q and the actual weight eta, but no residue-degree-one hypothesis and no
normalizer smoothness.

## Singular-source applicability and source limits

The older common-face review is explicitly scoped to an admitted smooth
partial open. The later singular-chart review repairs and supplies the
actual chart on a connected affine normal V=X union M, M_red=A1, retaining
the quoted BGV source-admission input. Its generic linear pole coordinate,
monic source frame, and beta reduction are independently recorded there.
Its tame normal-direction calculation supplies n=q+e without residue
degree one. The Laurent coefficient support and weighted-face arguments
in the common-face packet then use only those chart identities and actual
source polynomiality, not smoothness of V at closed points. This is the
precise extension of the old smooth scope; it does not reclassify V as
smooth or the Kummer cover as globally etale.

Thus CF applies whenever this reviewed actual-source chart has been
supplied, including the singular adapter at its quoted-input scope. The
candidate does not newly prove BGV or source admission. A selected chart
that fails CF is simply outside this exclusion. No argument forces every
choice or every source into CF, and no integrality conclusion in C[A,B]
is obtained. ST's treatment of retained x=0 points uses ORIGINAL-source
monicity; polynomiality merely in (c,u) would not replace it.

## Comparison with prior exclusions and controls

The conditions describe an unbounded numerical/support class: no bound on
d,N,q,e or lower layers enters the adapter. This is a valid conditional
all-degree filter. It does not by itself prove strict enlargement of all
previously excluded Keller classes.

In particular the displayed P_a(s,t)=(st)^a-s already has the affine line
s=0 in its zero fibre. More directly, P_a restricted to t=0 is -s, so any
polynomial Keller pair (P_a,Q) is injective on that literal source line.
The existing reviewed injective-line theorem makes such a pair an
automorphism. But P_a=s*(s^(a-1)t^a-1) has a reducible zero fibre for a>=2,
whereas a coordinate of an automorphism has irreducible affine-line fibres.
This excludes polynomial mates before using ST. Linear source changes and
nonzero target rescaling preserve that conclusion. The family's separate
rational-primitive obstruction is stronger in mate scope; it remains a
useful test of the equality case, not evidence of a newly removed Keller
class. No proof that every CF first output has this affine-line property
is supplied here either. The general filter's strict novelty relative to
all prior exclusions remains unresolved, rather than being declared false.

The (8,12) hostile control has h=Z*(Z-1)^3, g=4, eta=q=1. The zero root
passes 2*1<=4, but the other root fails 2*3<=4. Thus it survives the filter
exactly as claimed. Testing only the zero root would be a false adapter.
Its nonconstant source Jacobian and nonmonomial chart Jacobian are already
reviewed; none is silently repaired by the common face.

For the actual automorphism P=x+y^r, Q=y, q=r, eta=1 and L=u^(-1), the
initial polynomial is (Z-1)^r+1 with r simple roots. ST demands r+1<=r,
which fails. This checks why the exact q+eta factor cannot be replaced by
a weight-independent half-degree bound. The retained-pole rational mate
control has the advertised oversized root and is likewise not excluded.
These are exact algebraic scope checks, not a new execution of the author
checker. The three-dimensional control supplies no curve-valued ST adapter.

REPLACEMENT ARGUMENT: none for CF. The affine-line comparison above is a
scope clarification necessary before describing new classes removed.

CONDITIONAL SUFFIX THAT SURVIVES: If ST passes its separate audit, every
actual reviewed W16 source has some root m_i>eta*g/(q+eta). At eta=q this
is a unique strict majority root. The oversized-root residual, full coupled
corrections, and literal integrality remain open.

UNNECESSARY DEPENDENCIES: The second output's common face, nonlinear gap
inequality, smoothness of the partial normalizer, residue degree one, and
any eliminant calculation are unnecessary once ST's exact first-output
hypotheses are available. The common face only translates their threshold.

NON-CLAIMS: No independent ST verdict, historical novelty, demonstrated
strict enlargement over prior affine-line exclusions, universal A1 result,
unit leading eliminant, inverse identity, or Keller counterexample.

REOPENING CONDITION: A change in ST or source admission, altered support
or root convention, or an explicit claimed new class outside prior reviewed
exclusions. Such a novelty/class-separation assertion needs its own evidence.

Only this review file was written. No authoritative state, shared index,
commit, or push was changed.
