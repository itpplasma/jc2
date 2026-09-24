# Uniform trigonal nodal deformation and marked quotient

24 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Base `f7189dd71842ae24c41d488acf0598599ed95c19`. Isolated worker packet.
No authoritative state, commit, or push. Mode: REPAIR of the coefficient-space
producer in `bp1-r7-trigonal-nodal-quotient-idea/report.md`.

## Claim and exact source scope

Let p=t^3+t^2, and let q have degree s>3 coprime to 3. Suppose the two
critical image points are isolated unibranch A_(2a), A_(2b), a,b>=1,
with no other normalization preimage, and there are no finite triple points.
Then q has arbitrarily close degree-s deformations preserving those exact
cusp types for which every other singularity is an ordinary node.
The deformation lies in the original degree-bounded linear cusp-jet space.

Moreover, on one common generic-fibre frame the deformed full affine
complement is the quotient of the original full affine complement by the
commutators of the two branch meridians at every original higher contact.
Both cusp subgroup images and the generic meridian are preserved.
Consequently the reviewed sole-active trigonal actual-source contract
contradicts the reviewed nodal all-action FF theorem, in all q-degrees and
at every covering index. This is a candidate closure of that sector only;
multiple active components, projection degree >=4, and unrestricted JC2
are not settled here.

Exact imports: CB §2 and its Opus review in
`research/coord-20260922/bm2-r7v-sole-active-r3-mu7/`; the nodal theorem and
Luna Max review in `research/coord-20260922/bp1-ff-trigonal-unbounded/`;
C/258--259 for the fixed jet criterion and marked nodal transport;
`research/connector-20260923/multi-active-saturation/` proof and Luna review
and `multi-active-fixed-core/` proof and Luna review for arbitrary-contact
branch separation and zero smooth-branch defect. The bounded antecedent of
the quotient argument is §4 and the Astra review of
`research/autonomous-20260923/r7-trigonal-degree11-low/`.

## 1. Collision space and a polynomial Wronskian

Subtract A(p), writing uniquely q=t B(p)+t^2 C(p) modulo C[p].
Put x=p(t), v=4/27, Delta=x(4-27x). Write s=3m+1 or 3m+2.
The coefficient space E has dimensions and bounds

    s=3m+1: deg B<=m, deg C<=m-1, N=2m+1;
    s=3m+2: deg B<=m, deg C<=m,   N=2m+2.

For distinct t,z with p(t)=p(z), u=t+z gives

    tz=u(u+1), x=-u(u+1)^2, (t-z)^2=-u(3u+4),
    H(u)=(q(t)-q(z))/(t-z)=B(x)+u C(x).

Thus cusp orders at least A_(2a), A_(2b) are the linear conditions
u^a(3u+4)^b | H. They are a+b linear equations, not asserted independent.
Near a diagonal endpoint t-z is a local square-root parameter, while
u-u_endpoint has order two, proving equivalence with the odd-jet criterion.

For B,C define the polynomial

    J=2B^2-(9x+2)BC+6x C^2+Delta*(B C'-B' C).             (1)

Here primes mean differentiation in x. Direct degree counting gives

    deg J <= N-1.                                       (2)

For the second row, the highest coefficient in BC'-B'C cancels, so its
degree is at most 2m-2; the other terms have degree at most 2m+1.

Here is the geometric identity underlying (1). Over a simply connected
regular x-domain let t1,t2,t3 be the roots of t^3+t^2-x, qi=q(ti),
f=q1-q2 and g=q2-q3. Put D=det[1,ti,ti^2], with columns indexed by i.
Then D^2=Delta, and up to the fixed determinant sign

    D*(f g'-f' g)=J.                                    (3)

Indeed qi'=q'(ti)/(3ti^2+2ti). Reducing this modulo t^3+t^2-x gives
qi'=Atilde+Btilde ti+Ctilde ti^2, and the determinant is
D*(B Ctilde-C Btilde). Multiplication by D and simplification gives (1).
This also proves polynomiality without relying on a removable-pole claim.

**Nonvanishing.** J is not identically zero for any nonzero (B,C).
The cubic cover has monodromy S3: its two finite simple branch values give
distinct transpositions, and the connected degree-three cover is transitive.
The differences (f,g) carry its irreducible two-dimensional standard
representation. If their Wronskian vanished identically, f,g would be
constant-linearly dependent on a regular domain. Continuing that relation
around every loop gives an invariant proper subspace of the standard
representation unless f=g=0. In the latter case q takes the same value
on all three roots, so B=C=0. Both alternatives contradict nonzero (B,C).

At x=0 the colliding difference is O(x^(a+1/2)). The other difference
has a bounded Puiseux series, while D has order 1/2. Hence (3) gives
ord_0 J>=a. The same argument at v gives ord_v J>=b. Therefore

    x^a(x-v)^b | J, and any nonzero member requires a+b<=N-1. (4)

No assumption about residual singularities was used here.

## 2. Saturate the cusp budget to construct an auxiliary nodal member

Starting with the given a,b, choose a*>=a, b*>=b with a*+b*=N-1.
There are N unknown coefficients and N-1 homogeneous linear jet equations,
so there exists a nonzero q* in E satisfying these higher vanishing orders.
By (2)--(4) and nonvanishing,

    J(q*)=c x^a*(x-v)^b*, c!=0.                         (5)

This q* has exact degree s. Otherwise removing C[p] terms lowers the
available dimension to at most N-1, so the degree bound for J would be
at most N-2, contradicting (5).

Its endpoint cusp orders are exact and its endpoint images have no extra
preimage. To see the latter assertion explicitly, write at zero the
colliding difference f=x^(k+1/2) times a unit, k>=a*, and
h=(q1+q2)/2-q3, an analytic function of x. Replacing g by h changes the
Wronskian by a nonzero constant only. If the third image met the cusp,
h(0)=0 and ord h>=1 (h cannot vanish identically, since that would make
J identically zero). Then ord_0 J>=k+1>a*, impossible. Thus h(0)!=0,
ord_0 J=k, and k=a*. The argument at v is identical.

At an ordinary x-value, a contact of two smooth branches of order >=2
has f=f'=0 and hence J=0. A triple image has f=g=0 and also J=0.
Equation (5) excludes both. All individual branches there are smooth
because p' is nonzero. Hence every residual singularity of q* is a node.

This construction deliberately raises cusp orders only in the auxiliary
member. It does not claim that q* already has the original exact orders.

## 3. Return to the original cusp profile by a generic pencil

Let F=u^a(3u+4)^b and V={H_q/F:q satisfies the original linear jets}.
The auxiliary member has only simple residual collision roots away from
u=0,-4/3. Thus no root away from these endpoints can be a repeated common
factor of V. At the endpoints the original q has exact cusp orders, so
its residual polynomial is nonzero there. Consequently gcd(V) is squarefree.
This proves the requested uniform algebraic checkpoint.

In fact the pencil q_e=q+e q* suffices. Its two residual polynomials have
squarefree gcd: q* has no repeated root off the diagonal endpoints, and q
has no residual root at those endpoints. In characteristic zero a pencil
of polynomials with squarefree gcd has squarefree general member. Divide
by the gcd: the remaining coprime pencil defines a nonconstant rational
function, whose critical values are finite. The proportional/constant
case also has squarefree general member. This proves the assertion without
an appeal to Bertini. Nonzero roots of the gcd acquire multiplicity >1 only
at finitely many parameter values, which are excluded as well.

The original exact cusp coefficients, degree-s leading coefficient, and
endpoint separation remain nonzero for sufficiently small e. Triple-point
absence is open near q: the proper residual incidence argument of C/258
§2 applies, using the fixed nonzero cusp jets and the coprime degree to
exclude escape into the endpoints or infinity. Choose arbitrarily small e
outside these bad loci and the finite pencil discriminant. Then every
residual collision is a transverse two-branch node, as required.
The exceptional collision parameters u=-1,-1/3 describe extra endpoint
branches; these are excluded by the maintained endpoint separation.

## 4. Full marked quotient for arbitrary contact orders

At the original curve all remaining singularities are contacts of two
smooth branches, graphs over x. Distinct singular points have distinct
x-values: two two-branch collisions in a three-root fibre would share a
root, giving a triple point; a collision on an endpoint fibre would add a
third preimage to its cusp image. Thus choose disjoint small x-disks around
all higher contacts, disjoint from both cusp values and the other nodes.

Over each disk the three normalization parameters are analytic branches.
Choose a vertical pair disk enclosing the two colliding values and avoiding
the third, uniformly for all sufficiently small e. It trivializes over the
small parameter/base product. Fix one external connector and the same
reference fibre F3 for the special and nearby curves. A contact of order n
has braid gamma sigma^(2n) gamma^-1; after the nodal perturbation its n
simple zeros give gamma sigma^2 gamma^-1, up to internal B2 conjugation.
B2 is cyclic, so this does not change the braid or introduce third-strand
conjugation. The boundary braid is unchanged.

The Artin action of sigma^2 on the pair generators r,s is conjugation by
(rs)^(-1), fixing the third generator. Its fixed relations are precisely
[r,s]=1 and imply the fixed relations of sigma^(2n). Thus replacement of
this contact disk imposes just [r,s]=1 in addition to the old relations.
Outside the disks the discriminant and chosen stems deform without
crossings; both fixed-type cusp local braids and their meridian subgroup
inclusions transport unchanged. The fixed coprime degree precludes escape
at infinity. Affine van Kampen for the monic projection uses all finite
braid relations on F3, with no extra projective infinity relation. Hence

    G_near = G_original / <<[r_j,s_j]: higher contacts j>>. (6)

This is induced by identity on the common F3. It preserves both cusp
subgroup images and a positive generic meridian. It is the reviewed A3
argument with the exponent 4 replaced by 2n; no new connector is chosen
after quotienting.

## 5. Actual-source admission and contradiction

Assume an original plane Keller source has exactly one active component W
whose normalization projection has degree three. Reviewed CB §2 excludes a
single order-three critical parameter, smooth vertical tangencies, every
extra branch at a critical endpoint, and every finite triple point. The
last assertion uses its same §2(b): three strands entering a multibranch
point generate the global transitive image, whereas the actual branch
factors have disjoint nonempty supports. The remaining two simple critical
images are isolated multiplicity-two unibranch cusps. All other branches
are smooth, since projection is unramified on their normalization.

Normalize the cubic to p=t^3+t^2. Subtract powers of p from q until its
highest degree s is not divisible by three. The normalization remains
finite birational; q mod C[p] is nonzero. The reviewed meridian-generation
bound in every polynomial target coordinate excludes s<3. Thus s>3 and
coprime to three, giving precisely the carrier of §§1--4.

In the original source action every two-branch contact has commuting
meridians, indeed disjoint branch-factor supports, by the reviewed arbitrary-
contact source contract. Therefore its action factors through (6), with
unchanged image, transitivity, generic support w and cusp supports. Apply
the reviewed nodal all-action theorem to obtain

    D_FF=(mu-w)-delta_0-delta_1 <= 0.

In the ORIGINAL finite normalizer, keep the etale saturation U and all u
index-one missing primes. Smooth branch factors have zero defect even at
higher contacts, so the reviewed saturated budget is

    w+delta_0+delta_1=mu-1-u, hence D_FF=1+u>0.

This contradiction excludes the stated sole-active trigonal source sector,
conditional only on the already reviewed project source contracts. No
polynomial Keller source is claimed for the deformed curve, and its Euler
characteristic is never used.

## Evidence and boundaries

The new load-bearing ingredient is §§1--3, especially the nonzero polynomial
Wronskian and the saturated cusp-jet auxiliary member. §4 generalizes the
reviewed fixed-degree tacnode quotient by the explicit same-pair B2 argument.
No unsupported bridge has been identified by the author; independent review
must check these steps before promotion.

`scan.py` was exploratory exact rational arithmetic at degrees 13,14,16,17;
it found no repeated residual common factor on endpoint-admissible spaces.
It is not an all-degree proof. An initial API misuse of SymPy gcd_list with
Poly arguments exited 1; the corrected reduce(gcd) run exited 0.
`oracle.py` independently derives (1) by quotient-ring differentiation and
checks raw pair equations, a positive nodal example and a mutated formula.
The scan's basis equations are not used as an independent jet oracle.
The oracle first exited 1 because a manually typed example factor was
3u+1 instead of 3u+2; the raw pair reduction identified the error, and the
corrected exact polynomial equality passes. This changed no proof formula.

The Artin-four witness r=(12), s=(13)(24) remains a hostile control: it
satisfies the contact relation without commuting and therefore cannot pass
through (6). Abstract local or neighbourhood-group models do not replace
the full affine van Kampen presentation. The plane-specific inputs are the
three-strand cubic pencil and the saturated plane-source branch/Euler
contract. The three-dimensional normalization control has neither interface.
