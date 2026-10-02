# Primary scope audit: projective saddles and pencil spectra

2 October 2026. Exact historical scope and a falsified citation transfer.
No arbitrary-source contradiction or controller promotion is claimed.

## Frozen input, versions, and read depth

Base: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full staged-plus-unstaged `git diff --binary HEAD` at this audit freeze:
zero bytes, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
No repository proof input was needed beyond the previously frozen source
contract; its SHA-256 is
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
All downloaded sources and extracted text are in /tmp, per task instruction.
A preceding `rg --files literature` filename search found no matching
Bostan, Cheze, Cluzeau, Weil, Poincare, or first-integral filename.

1. Bostan, Cheze, Cluzeau, Weil, *Efficient algorithms for computing rational
   first integrals and Darboux polynomials of planar polynomial vector fields*.
   Author PDF dated 10 October 2013, 32 pages:
   https://www.math.univ-toulouse.fr/~cheze/BoChClWe13_web.pdf
   Local /tmp/jc2-BoChClWe13_web.pdf; SHA-256
   `70bdc450ef5a5556d308d7d7f0bbcb8c5d0e959b787b072b8febcb0191b48180`.
   Read printed pp3,5-7 and bibliography pp30-31, including Definitions
   8 and 12, Theorem 10, Theorem 13, and the Poincare attribution.
2. Poincare, *Sur l'integration algebrique des equations differentielles du
   premier ordre et du premier degre*, Rendiconti del Circolo Matematico
   di Palermo 5 (1891), 161-191. Original 31-page scan:
   https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1891rp.pdf
   Local /tmp/jc2-hp1891rp.pdf; SHA-256
   `42cab7b403d9dd71f944225421d8a5bfc7a9cf563fb8e8a80c604edbeae777a8`.
   Printed page n is PDF page n-160. Read pp163-167 and pp184-188:
   homogeneous setup, globally distinct singularities, local terminology,
   the intersection argument, classification, and both counting conclusions.
   PDF26/printed186 was visually inspected; PDF3-7 and27-28 were OCR-read.
3. Same Poincare article reprinted in *Oeuvres*, tome III (1934), pp35-58:
   https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1934oe.pdf
   Local /tmp/jc2-hp1934oe.pdf; SHA-256
   `3abc0152fe412f33d7f07bf28b95b2934ebe5a46372740eda624bff2518b51bf`.
   Read pp37-40,47-56; printed page n is PDF page n+10. The relevant
   intersection/counting proof is pp50-56. This readable reprint supplied
   the proof text; the original scan confirmed the principal definitions
   and statements. No reliance on a secondary theorem summary alone.

## 1. Modern theorem: exact lawful bound

The 2013 paper assumes coprime vector-field coefficients A,B, with
d=max(deg A,deg B). For a reduced F/G of degree N=max(deg F,deg G),
Definition 12, p7, includes target values where aF+bG is reducible over
the algebraic closure OR has degree below N. Powers are reducible here.
Theorem 13, p7, bounds this spectrum by d(d+1)/2+1 when F/G is
non-composite. It has no saddle hypothesis and concludes no zero bound.
The immediately preceding paragraph attributes a d^2 bound to Poincare
under distinct singularities; that unqualified transfer fails the control
below. The theorem's d(d+1)/2+1 bound remains consistent.

## 2. Original Poincare statement, including the missing exceptions

Poincare works HOMOGENEOUSLY on the projective plane (original p163;
reprint p37), with a homogeneous rational pencil f+Cg of equal degree.
Its generic member is assumed irreducible. The foliation dimension is m.
Original pp165-166/reprint pp38-39 impose that ALL m^2+m+1 projective
singular points are distinct. This is a global simplicity condition,
not merely nondegeneracy of the singularities in one affine chart.

The five remarkable-member classes (original p186/reprint pp54-55) are:

1. At least two distinct irreducible factors, each with exponent one.
2. At least two distinct factors with exponents of gcd one, some above one.
3. Unequal exponents with gcd above one.
4. Several distinct factors with one common exponent above one.
5. A power, exponent above one, of ONE irreducible factor.

Under the preceding global assumptions, his intersection argument proves
that any partition of the factors of a member in classes 1-4 into two
nonempty groups has a projective intersection outside the nodes. Such an
intersection is a saddle. In particular the number of remarkable target
values in classes 1-4 is at most the number of PROJECTIVE saddles
(original p186/reprint p55). Class 5 is expressly excluded from this
saddle count; it cannot be silently reintroduced as a repeated component.

Separately, the number of remarkable values in classes 3-5 is at most two
(original pp187-188/reprint pp55-56). These are exactly the homogeneous
members whose COMPLETE exponent gcd exceeds one. This uses a further
Halphen argument followed by contradiction to generic irreducibility;
it is a different conclusion from the classes-1-4 saddle count.

Original pp166-167/reprint pp39-40 define a node by a positive real
eigenvalue ratio and a saddle by a negative real ratio. Algebraic
integrability forces rational ratios and excludes logarithmic/irregular
cases under his simple-singularity assumptions. For transverse components
of multiplicities a,b the saddle ratio is negative a/b; equality of
multiplicities is not required. All infinity singularities enter these
definitions and counts on the same footing as affine singularities.

Historical terminology must not be transferred blindly. Poincare calls
the nonlogarithmic equal-eigenvalue case dicritique and discusses unequal
positive rational nodes separately as monocritiques. Modern dicritical
means infinitely many local invariant branches, or equivalently a
transverse exceptional divisor after resolution. An actual Keller base
with local coordinates P,Q and weighted Euler eigenvalues r,s has the
infinitely many branches Q^r-cP^s=0, c nonzero; it is modern dicritical
even though r/s differs from one. No modern nondicritical hypothesis is
supplied by positive unequal eigenvalues. Thus a nondicritical global
degree theorem cannot be imported merely by changing the historical word.

## 3. Exact falsifier of the unqualified d^2/empty-spectrum transfer

Take the actual polynomial Keller pair P=x,Q=y with Jacobian one and

    E=2x partial_x+3y partial_y,
    I=y^2/x^3.

The rational invariant field is C(I): a unimodular Laurent monomial
change supplies I and a monomial of Euler weight one. The complete
generic affine member y^2-tx^3 is irreducible for t nonzero, since 2,3
are coprime. E has only the positive nondegenerate zero (0,0), divergence
five, and degree d=1. Every affine member except the two marked values
is irreducible and of maximal degree three. The modern spectrum is
EXACTLY {0,infinity}, because y^2 and x^3 are repeated (and y^2 also
drops degree). Its cardinality two exceeds d^2=1.

For the PROJECTIVE pencil the coprime homogeneous generators are

    f=Y^2 Z,       g=X^3.

The zero member has two factors of multiplicities 2,1, hence class 2;
the infinity member is one factor of multiplicity 3, hence class 5.
The affine node persists. At [1:0:0], coordinates u=Z/X,v=Y/X give
the local foliation -2u partial_u+v partial_v, a saddle. At [0:1:0],
coordinates u=X/Y,v=Z/Y give -u partial_u-3v partial_v, a node.
All three projective singularities are simple and distinct. Thus even
the historical simplicity premise holds for this control, and the
class-2 member is accounted for by the infinity saddle. Poincare's
actual separate counting statements survive unchanged.

This same-source control decisively refutes BOTH shortcuts:

    no affine saddles => empty modern spectrum;
    the cited d^2 bound applies to ALL values of modern Definition 12.

It does not refute Theorem 13 or Poincare's original classes-1-4 statement.
It makes no assertion about the authors' intended historical convention
beyond the explicit mismatch demonstrated here.

## 4. Actual-source adapter and the precise no-go

Accept the task's established actual-source premises: Keller P,Q with
nonzero constant Jacobian; I=Q^r/P^s primitive, ker(E)=C(I), geometrically
integral generic fibers; and exactly mu positive affine base zeros.
F=Q^r,G=P^s are coprime. Finiteness of Z(E) makes the coefficients of
the actual polynomial E coprime, so modern Theorem 13 applies lawfully.
It only bounds the exceptional target-value count in terms of field
degree. Since the two marked repeated members already belong to the
spectrum, its inequality gives no affine-zero bound from these facts.

Let p=deg P,q=deg Q,N=max(rq,sp), with P_h,Q_h their usual
homogenizations. The COMPLETE projective generators are

    F_h=Z^(N-rq) Q_h^r,
    G_h=Z^(N-sp) P_h^s.

They are coprime, and every irreducible factor INCLUDING Z and its
multiplicity must be retained. A marked affine whole-power member can
therefore become a partially repeated homogeneous member when N differs
from its affine degree. It may require an infinity saddle under Poincare's
global-simple premise. This is allowed by the source, not a contradiction.

The first missing input for the primary saddle theorem is global
distinctness of ALL projective singularities; the affine ALL-node premise
does not prove it. Even if global distinctness is separately supplied,
the resulting obligation is to account for the relevant members by
infinity saddles. Their absence or an incompatible infinity budget has
not been proved. Pure-power class-5 members still require no saddle count.
Neither primary theorem produces mu<=1 or excludes partial repetition
on the arbitrary all-positive source.

EXACT GAIN: fixes which complete members the primary theorem counts,
retains degree-drop factors and infinity, and supplies a full actual
Keller control falsifying the stronger historical-citation transfer.
FIRST FALSIFIER of a renewed route: an unverified or multiple infinity
singularity, an allowed infinity saddle, or a class-5 member silently
counted as classes 1-4. RESIDUAL: a genuine projective boundary theorem,
with verified simplicity or a replacement for that hypothesis, and a
same-source infinity-saddle constraint. Fresh review pending; no promotion.
