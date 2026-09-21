# Actual-source residue obstruction and exact-volume canonical controls

**Date:** 21 September 2026.  
**Lane:** UNION-CORE/session-residue-1152a77b-a1f7.  
**Evidence:** AUTHOR-PROOF; fresh independent review pending.  
**Delivery:** COMMITTED TO MAIN at `1403081c3cb071174b49b557b6588bf06676b487`; AUTHOR-PROOF, not an integrated/promoted theorem.

## 0. Claim, scope, and the remaining frontier

This packet proves a necessary differential-residue condition for **every actual
polynomial Keller source and its actual finite normalizer**, with no assumption
on the finite singularities, intersections, graph structure, degrees, or
monodromy of its complete nonproper divisor. It does not construct a generating
based core and does not prove the universal intersecting-nongraph exclusion.

It also gives an explicit all-parameter control: for arbitrarily many missing
affine lines and arbitrarily large positive canonical coefficients, a smooth
affine surface can contain the specified source plane, admit an **exact**
extension of its volume form, and still have a positive, non-torsion canonical
class. Thus adding exactness to the canonical-class shortcut does not repair it.
A hierarchy of target-polynomial-weighted residues is the stronger replacement
proved here; a finite non-Keller normalization demonstrates that the hierarchy
can detect an obstruction invisible to the unweighted residue.

The distinction throughout is between:

* an actual source, to which the necessary theorem applies;
* explicitly constructed smooth affine models, which are NOT claimed to arise
  from Keller maps;
* a missing universal implication: some residue must be nonzero on the actual
  target subalgebra, or a different invariant must finish the based-core route.

The mathematical proofs below are self-contained. C/287--288 supplies the
consumer context, not an unproved premise of the residue theorem. Its reviewed
weighted-core consumer remains conditional on actual joint generation and its
budget. No parent is promoted by this packet.

## 1. Elementary residue and polynomial primitive lemmas

All fields are over C. Differentials are algebraic, or their analytifications
when using a local smooth coordinate. A residue along an irreducible divisor
means a residue at a general smooth point, away from other polar divisors.

### Lemma 1.1: residues of a meromorphic one-form with regular derivative

Let M be a prime divisor on a normal complex surface Y. Let theta be a rational
one-form for which d theta is regular near the generic point of M. Then theta
has a well-defined constant residue Res_M(theta). Regular one-forms and exact
rational one-forms have zero residue.

**Proof.** Normality makes Y smooth in codimension one. On a small smooth
coordinate neighborhood use (u,v), with M={u=0}. Write

    theta = A(u,v) du + B(u,v) dv,
    A = sum_n a_n(v) u^n,   B = sum_n b_n(v) u^n,

with finitely many negative powers. The coefficient of u^(-1) du wedge dv in
d theta = (partial_u B - partial_v A) du wedge dv is -a'_{-1}(v): differentiation
of B in u has no u^(-1) term. Regularity of d theta therefore gives a'_{-1}=0.

Subtract the meromorphic exact differential

    d H_-,  H_- = sum_(n<-1) a_n(v) u^(n+1)/(n+1).

The remaining du coefficient has only a possible r/u pole, with r constant.
Subtract r du/u. Its du coefficient is now regular. Regularity of its derivative
forces its dv coefficient to be regular too, since a negative Laurent term in
that coefficient would have a nonzero negative u derivative. Consequently

    theta = d H_- + r du/u + (regular one-form).

Exact meromorphic differentials have zero u^(-1) du coefficient by Laurent
differentiation. If u'=g u is another local defining equation, g is a unit and

du'/u' - du/u = dg/g

is regular. This decomposition proves invariance under coordinate changes,
and proves the assertions for exact and regular forms. The constants agree
on overlapping generic neighborhoods, defining a constant on the irreducible
M. No global smoothness or Cartier condition at singular points is needed. QED.

### Lemma 1.2: polynomial one-form primitives

If A(x,y) dx+B(x,y) dy is a closed polynomial one-form on A2, it is dH for a
polynomial H. One explicit formula is

    H(x,y) = integral_0^x A(s,y) ds + integral_0^y B(0,t) dt.

The integrals are termwise polynomial antiderivatives. The x derivative is A;
closedness A_y=B_x makes the y derivative equal to B. Characteristic zero is
used to divide by positive integers. QED.

For any f in C[x,y], choose the polynomial primitive

    eta_f = I_x(f) dy,   partial_x I_x(f)=f.

Then d eta_f=f dx wedge dy. Any two polynomial one-form primitives of that
same two-form differ by an exact polynomial form, by Lemma 1.2.

## 2. Universal actual-source obstruction

### Theorem 2.1: unweighted and target-weighted source residues

Let F=(P,Q):X=A2_(x,y) -> A2_(U,V) be an actual polynomial Keller map with
J(P,Q)=c in C*. Let

    X --j--> Y --pi--> A2

be its actual finite normalization factorization. In particular Y is normal,
j is an open immersion, and P,Q are the restrictions of the regular coordinate
functions of pi. Let M_1,...,M_r be any missing prime divisors of Y\X. Then

    Res_(M_j)(x dy) = 0                                     (2.1)

for every j. More strongly, for every polynomial G(U,V),

    Res_(M_j)(eta_(G(P,Q))) = 0                             (2.2)

for every j, where eta is any polynomial primitive on X of
G(P,Q) dx wedge dy.

**Proof.** In the common function field,

    omega := dx wedge dy = c^(-1) dP wedge dQ.

The right side extends regularly on Y_smooth. In the unweighted case,

    beta = c^(-1) P dQ

is regular there and d beta=omega. On X the polynomial form x dy-beta is
closed, hence equals dH for some H in C[x,y]. This identity of rational forms
holds on Y. Its regular summand and its exact rational summand both have zero
residue, proving (2.1).

For arbitrary G choose R(U,V) in C[U,V] with R_U=G. Then

    beta_G = c^(-1) R(P,Q) dQ

is regular on Y_smooth and d beta_G=G(P,Q) omega. On X,
eta_(G(P,Q))-beta_G is a closed polynomial form. Lemmas 1.2 and 1.1 again
prove (2.2). QED.

This proof uses the ACTUAL source coordinates and ACTUAL extensions P,Q. It
neither assigns free defect values nor replaces the action on sheets. It
needs no conjugation or connector choice. It does not infer any normal or
subgroup generation statement. Field degree and coordinate degrees play no
role, so there is no degree substitution.

### Corollary 2.2: a residue functional on the normalizer ring

Suppose generally that Y is a normal surface with the specified open plane X,
and omega=dx wedge dy extends regularly on Y_smooth. Put

    N_Y = Gamma(Y,O_Y) subset C[x,y].

For b in N_Y define

    L_j(b)=Res_(M_j)(eta_b).

This is a well-defined C-linear functional, independent of the polynomial
primitive: b omega is regular, so Lemma 1.1 applies, and Lemma 1.2 removes
primitive ambiguity. Every extending Keller pair must satisfy

    C[P,Q] subset intersection_j ker L_j.                  (2.3)

Thus one b=G(P,Q) with L_j(b) nonzero rules out that particular actual pair.
The kernels need not be rings; (2.3) is an inclusion of a subalgebra in a
linear subspace. Surjectivity of L on all of N_Y alone does NOT contradict (2.3).

The vanishing condition is not an artifact of a polynomial coordinate choice.
Under a genuine polynomial source automorphism (x,y)->(x',y') of constant
Jacobian a, the corresponding two-form is a omega. Polynomial primitives of
b a omega differ from a eta_b by a closed polynomial form, hence by an exact
one. Thus every L_j scales by the same nonzero a. A genuine polynomial target
automorphism leaves C[P,Q] unchanged, so (2.3) is unchanged. No unproved Keller
pair is treated as an automorphism in this argument.

## 3. A uniform explicit family of exact controls

Choose integers

    r>=1,   m>=k>=1,

and pairwise distinct nonzero complex numbers lambda_1,...,lambda_r. Put

    A(z)=product_j (z-lambda_j),   g(z)=z^2 A(z).

Let Y_(m,k,A) be the affine scheme in coordinates y,z,w,h with equations

    y^m w = z A(z),                                        (3.1)
    y^k h = z w,                                           (3.2)
    y^(m-k) w^2 = A(z) h.                                  (3.3)

These equations, and not an informal gluing, specify the scheme. The condition
m>=k makes every displayed expression polynomial.

### Proposition 3.1: smoothness, integrality, and the specified open plane

Y_(m,k,A) is a smooth integral affine surface. Its missing boundary relative
to the open immersion

    j(x,y)=(y, z=x y^m, w=x A(x y^m),
                h=y^(m-k) x^2 A(x y^m))                   (3.4)

is precisely the disjoint union of the r affine lines

    M_j={y=0, z=lambda_j, w=0},  h arbitrary.               (3.5)

**Proof.** Since A(0) is nonzero, the principal opens D(A(z)) and D(z) cover
Y. This is an algebraic cover: z and A(z) generate the unit ideal.

On D(A(z)), set x=w/A(z). Equations (3.1) and (3.3) give

    z=x y^m,  h=y^(m-k) x^2 A(z).

Equation (3.2) then follows identically. This gives the exact coordinate-ring
isomorphism

    O(D(A)) = C[x,y,A(x y^m)^(-1)].

On D(z), equation (3.2) gives w=y^k h/z. Substitution gives

    O(D(z)) = C[y,z,z^(-1),h]/(y^(m+k)h-g(z)).               (3.6)

Equation (3.3) is a consequence of this equation. The hypersurface (3.6) is
integral: its defining polynomial is primitive and linear in h over the UFD
C[y,z,z^(-1)], hence is irreducible and prime. It is smooth where y!=0, since
its h derivative is y^(m+k). Where y=0, its z coordinate is a simple nonzero
root lambda_j of A, and its z derivative is

    -g'(lambda_j)=-lambda_j^2 A'(lambda_j) != 0.

Both charts are smooth integral surfaces and their intersection is nonempty.
They cover the scheme, so there are neither nilpotents nor extra components:
Y is smooth and integral.

On D(y), set x=z/y^m. This agrees with x=w/A(z) on the intersection. These
inverses identify D(y) union D(A(z)) with A2 via (3.4). The complement has
y=0 and A(z)=0. Since each lambda_j is nonzero, (3.2) forces w=0; all equations
then vanish with h arbitrary. Distinct z values separate the lines. QED.

In particular the ring in (3.1)--(3.3) has the same fraction field C(x,y) as
the source chart. This is an actual open plane in an affine surface, not a
rational parametrization claimed to be an open immersion without proof.

### Proposition 3.2: canonical class and exact volume

For this family,

    Cl(Y)=Pic(Y)=direct_sum_j Z[M_j],                       (3.7)
    div_Y(omega)=k sum_j M_j,                              (3.8)
    [K_Y]=k sum_j[M_j] != 0, of infinite order.             (3.9)

If m>=2, the same omega nevertheless has a GLOBAL REGULAR primitive

    alpha = (m x dy + y dx)/(m-1) on X,   d alpha=omega.    (3.10)

**Proof of the class group statement.** Every Weil divisor restricts on the
factorial open X to a principal divisor. Subtracting that principal divisor
leaves a divisor supported on the M_j, so their classes generate Cl(Y). If
sum n_j M_j=div(f), the rational function f restricts to a function with no
zeros or poles along any prime of A2. Unique factorization in C[x,y] forces
f to be a nonzero constant. Hence all n_j=0. Smoothness identifies Cartier
and Weil divisor classes, giving (3.7).

**Proof of the form statements.** On D(y), z=x y^m, whence

    omega=y^(-m) dz wedge dy.

Near M_j, equation (3.6) and g'(lambda_j)!=0 give the regular coordinate
system (y,h) and

    g'(z) dz=(m+k)y^(m+k-1)h dy+y^(m+k)dh,
    omega= y^k/g'(z) dh wedge dy.                          (3.11)

Thus omega extends, vanishes to exact order k on each M_j, and has no other
zero or pole because it is the nowhere-vanishing source volume on X. This
proves (3.8)--(3.9).

For m>=2, (3.10) is polynomial on X. On D(y) it simplifies to

    alpha=y^(1-m) dz/(m-1).

Near M_j it equals

    ((m+k)y^k h dy+y^(k+1) dh)/((m-1)g'(z)),               (3.12)

which is regular since g'(z) is a unit there. X and these neighborhoods cover
Y, so the rational form alpha is globally regular. Differentiation on the
dense open X gives d alpha=omega, hence gives the identity globally. QED.

For every r>=1 and k>=1, choose any m>=max(2,k). These surfaces simultaneously
have an open A2, r disjoint missing A1s, an extendible EXACT source volume,
and positive non-torsion canonical class k sum[M_j]. The parameters lambda_j
range over all distinct nonzero complex values; no reality, numerical spacing,
or finite enumeration is used in the proof.

This disproves the implication from those particular geometric/differential
premises to canonical torsion. It does NOT disprove torsion under the full
actual-Keller-source premises, which these models have not been shown to
satisfy. Their missing lines are not asserted to map to any prescribed
intersecting nongraph target divisor.

## 4. The residue hierarchy is explicit and stronger than exactness

### Proposition 4.1: all coefficients and all complex parameters

For b in N_Y=O(Y_(m,k,A)), viewed through (3.4) as a polynomial in x,y, the
functionals of Corollary 2.2 are

    L_j(b) = sum_(a>=0) lambda_j^(a+1)/(a+1)
                  * [x^a y^(m(a+1)-1)] b.                (4.1)

The sum is finite for each b. In particular

    L_j(1) = lambda_j if m=1, and 0 if m>=2,               (4.2)
    L_j(z^b y^(m-1)) = lambda_j^(b+1)/(b+1), b>=0.         (4.3)

The C-linear map L=(L_1,...,L_r):N_Y -> C^r is surjective. Every extending
Keller pair must obey L(G(P,Q))=0 for EVERY polynomial G.

**Proof.** In the coordinates (y,h) near M_j, the transverse curve h=0,
z=lambda_j, w=0 is an actual smooth curve in Y. On its punctured part,

    x=lambda_j y^(-m).

By Proposition 3.2, d eta_b=b omega is regular. Lemma 1.1 says the residue is
constant along M_j, so it can be evaluated on this transverse curve. Termwise
integration in x gives a contribution

    c_(a,b) x^(a+1)y^b/(a+1) dy

from c_(a,b)x^a y^b. Substitution has y^(-1) coefficient exactly when
b=m(a+1)-1, proving (4.1). The integration constant is polynomial in y and
has no residue.

Equations (4.2)--(4.3) follow. For b=0,...,r-1 the matrix of residues in (4.3)
has determinant

    (product_j lambda_j)/r! * product_(i<j)(lambda_j-lambda_i),

which is nonzero under the stated hypotheses. This proves surjectivity. The
Keller assertion is Theorem 2.1. QED.

### Consequences and exact stopping point

1. When m=1 (necessarily k=1 here), these specified open-plane embeddings
   admit NO extending Keller pair at all: already L_j(1)=lambda_j!=0.
   This conclusion does not even require the extending morphism to be finite.
2. When m>=2, the unweighted obstruction vanishes and omega is exact. Neither
   fact makes all weighted obstructions vanish. Put

       W=span_C{y^(m-1), z y^(m-1),...,z^(r-1)y^(m-1)}.

   The residue matrix is injective on W, so any extending Keller target algebra
   must satisfy C[P,Q] intersection W={0}. In particular y^(m-1) cannot belong
   to that target algebra.
3. No theorem here forces that intersection to be nonzero for an arbitrary
   finite target subalgebra, or forces a nonzero residue on every possible
   actual finite normalizer. N_Y having nonzero residues does not suffice:
   the required witness must lie in the ACTUAL C[P,Q]. This is the first
   unresolved application of this replacement mechanism.

These statements are uniform proofs, not extrapolations from the checker.
The checker samples only explicitly labelled algebraic identities and controls.

## 5. Finite-normalization controls: not merely open-surface pictures

The singleton specialization A(z)=z-1 has another explicit chart A2_(y,t):

    z=1+y^(m+k)t,  w=y^k t z,  h=t z^2,
    x=y^(-m)+y^k t on the overlap y!=0.                    (5.1)

This chart is Y minus the retained line {y=z=0}. The missing line is {y=0}.
Both chart maps satisfy (3.1)--(3.3), and their inverses follow from (3.6).
The volume is y^k dt wedge dy. Formula (5.1) provides particularly short
exact checks of the preceding all-parameter calculations.

### Control 5.1: finite map on the non-exact m=k=1 model

On Y_(1,1,z-1) consider pi_1=(y,h). The equations imply

    z^3-z^2-y^2 h=0,  w^2-(z-1)h=0.

Thus z and then w are integral over C[y,h], so pi_1 is finite. Its source
restriction is

    F_1(x,y)=(y, x^2(xy-1)),
    J(F_1)=-x(3xy-2),

which is not a nonzero constant. The function field degree is three: over
C(y), z satisfies z^3-z^2-y^2 h, irreducible over C(y,h) because the quotient
of C(y)[z,h] by this polynomial is C(y)[z]. Gauss's lemma then applies to the
monic polynomial in z. Y is normal, so this finite extension is precisely
the integral normalization of the target in C(x,y).

This is an actual finite normalizer of a NON-Keller polynomial map. It is not
an example of the actual source required by the frontier.

### Control 5.2: a finite degree-three model invisible to the first residue

On Y_(2,1,z-1), put target coordinates

    U=w,   V=h+y.

The ring satisfies the monic identity

    y^3-2V y^2+(V^2+U-U^3)y-UV=0.                         (5.2)

Indeed U z=y(V-y), z^2-z-y^2 U=0. Substituting the first equation into the
second after multiplying by U^2 gives y times the left side of (5.2).
The ring is a domain and y is nonzero, so (5.2) follows without localizing the
conclusion. Now y is integral over C[U,V], z is integral over that extension
by z^2-z-y^2 U=0, and w=U, h=V-y. The map pi_2=(U,V) is finite.

Its source restriction is

    P=x^2 y^2-x,
    Q=y+x^3 y^3-x^2 y,
    J(P,Q)=-x^3 y^2+x^2+2xy^2-1.                          (5.3)

The Jacobian is nonzero but not constant, establishing dominance and explicitly
failing the Keller premise.

For completeness, (5.2) is irreducible over C(U,V). If its monic cubic had a
root in C(U,V), integral closedness of C[U,V] would place the root in C[U,V].
Comparison of degrees in V bounds its V degree by one. Write the root as
a(U)V+b(U). Its cubic V coefficient is a(a-1)^2, so a is 0 or 1. If a=0,
the V^2 coefficient gives b=0, and then the V coefficient -U is impossible.
If a=1, substitution gives V(b^2-U^3)+b^3+(U-U^3)b; hence b^2=U^3,
impossible in C[U] by the odd U valuation. Thus the cubic is irreducible.
For generic U, z=y(V-y)/U, so y generates the whole function field extension.
The field degree is exactly three. As above, smooth normal Y is the actual
integral normalization for this non-Keller polynomial map.

For this same surface and map,

    L_1(1)=0,   omega=d alpha,   [K_Y]=[M] non-torsion,
    L_1(P)=0,   L_1(Q)=1.                                 (5.4)

The last value follows directly from the y term of Q in (4.1), with m=2 and
lambda_1=1. Thus the target-weighted test detects this particular finite map
at G(U,V)=V, while the unweighted residue and exact volume do not.

The missing M maps by pi_2 to (0,h), with residue degree one. Nevertheless
pi_2 is generically unramified on M: in chart (y,t), its determinant at y=0
is t. Therefore this model does NOT satisfy the Keller ramification formula
with its source volume, or the source Euler/missing-index ledger. It cannot
falsify a theorem whose hypotheses include those additional source facts.
No hypothetical source defects or sheet actions are assigned to it.

## 6. Relation to the weighted based-core consumer

C/287 section 4 and its C/288 review use actual same-connector groups K_y,
actual fixed source sheets, and the inequality

    sum_i(c_i-1)e_i <= sum_(y in S\T) Delta_y.

This packet has not produced those groups or paid for repeated components.
In particular it contributes no new slack in an immersed zero-defect case.
The residue theorem is a genuinely different necessary source implication,
not a proof of based generation or of the budget under a new name.

The canonical alternative cannot be completed by asserting any of:

    smooth + open plane + disjoint affine-line boundary -> torsion K;
    the same + regular extension of dx wedge dy -> torsion K;
    the same + exact regular extension of dx wedge dy -> torsion K.

Proposition 3.2 disproves the third, strongest listed statement for every
number of boundary components and every positive common canonical coefficient.
It leaves intact the possibility of a concrete additional implication from
the full actual Keller source. Theorem 2.1 supplies one such implication,
stronger than unweighted exactness, but its universal nonvanishing consumer
has not been proved.

## 7. Evidence, external inputs, and review request

The exact checker validates source equations, charts, differential identities,
residue formulas against direct Laurent calculation, finite-map identities,
non-Keller Jacobians, and deliberate mutations. It does not prove smoothness,
class-group completeness, arbitrary-parameter coverage, irreducibility by
itself, or any universal source-to-model assertion. Those are paper arguments
above, pending an independent mathematical and specification-to-code review.

The only general algebraic facts used are characteristic-zero polynomial
integration, normal surfaces being smooth at generic divisor points, elementary
smooth coordinate calculus, unique factorization/Gauss's lemma, and the
Cartier--Weil identification on a smooth surface. The class-group and chart
arguments are supplied explicitly. No external classification theorem for
Danielewski--Fieseler surfaces is imported. Literature novelty is unresolved.

Related primary literature checked at abstract level only: Adrien Dubouloz,
*Danielewski-Fieseler surfaces*, arXiv:math/0401225. That abstract discusses
normal affine surfaces and labelled-tree constructions; it is not used to
certify this packet or a source applicability claim. The new formulas require
comparison with the full literature before any novelty claim.

Frozen repository context: source/consumer read at
`1152a77be530d514fde106d032ce84d59143a93a`; the delivery base is recorded in
`checkpoint.md`. Exact proof/checker hashes are in `review-manifest.json`.
A fresh review must check Lemma 1.1's coordinate invariance, the exact source
subalgebra in (2.3), both localizations proving Proposition 3.1, the canonical
and exactness calculations, the scope of all controls, and that no universal
frontier has been promoted. No independent review is claimed here.
