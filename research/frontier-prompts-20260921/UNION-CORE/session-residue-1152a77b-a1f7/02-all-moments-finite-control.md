# Finite normalizers with an intersecting nongraph divisor and invisible moments

21 September 2026. AUTHOR-PROOF; independent review pending.
Continuation of the residue packet, not a universal union exclusion.
Source/assignment read: jc2@8b81fcd484c426dd9114731ac6e0c32bcfd0b8d6.
Receipt repair is on main at 5200f0fb79580af5292f7296502306bfac099a7a.

## EXACT TARGET

Test the proposed replacement implication: if a smooth affine normalizer Y
contains the specified source A2, has disjoint missing affine lines, positive
canonical class and exact extended source volume, and is finite over a
polynomial target algebra with complete affine-intersecting nongraph
nonproper divisor, must some target-weighted residue be nonzero?

The answer is NO. The theorem below supplies an all-parameter finite-map
countercontrol with ALL polynomial target moments zero. These maps are
explicitly NON-Keller. Thus the control refutes the listed weakened
implication, not the actual-source statement of C/287 or JC2.

## FIRST UNSUPPORTED BRIDGE

The old packet proves that the actual Keller source kills all target moments.
It does not prove that finiteness of the target algebra forces a nonzero
moment. The present paper falsifies that proposed bridge even after adding
complete intersecting nongraph target geometry. A separate source-faithful
repair is proved in 03-coordinate-power-descent.md; it is not a universal
producer of the repair's additional hypothesis.

## 1. Uniform construction and theorem

Fix m>=2, r>=2, coprime integers 2<=p<q, and distinct nonzero complex
numbers lambda_1,...,lambda_r.
Let A(Z)=product_j(Z-lambda_j), g(Z)=Z^2 A(Z). Define the affine scheme Y by

    y^m w = z A(z),     y^m h = z w,     w^2 = A(z) h.       (1)

It contains the specified open plane X=A2_(x,y) via

    z=x y^m,       w=x A(x y^m),       h=x^2 A(x y^m).       (2)

Put s=y^m, v=s+h and define the actual polynomial source map

    F=(P,Q),       P=z+v^p,       Q=v^q.                    (3)

**Theorem.** For every displayed parameter choice:

(a) Y is smooth integral affine, X is open, and Y minus X is exactly the
    disjoint union of M_j={y=0,z=lambda_j,w=0}, each an affine line with
    coordinate h.
(b) The extension pi:Y->A2_(U,V) given by (3) is finite and dominant and is
    the integral normalization in C(x,y) of its target ring. Its FIELD
    DEGREE is mu=3mq, not the polynomial coordinate degree.
(c) The COMPLETE reduced nonproper divisor of F is

    D=union_j C_j,   C_j: V^p=(U-lambda_j)^q.              (4)

    Each normalization is h -> (lambda_j+h^p,h^q). Distinct components
    intersect in p(q-1) transverse smooth-branch points. Up to q distinct
    components may meet at a point, with pairwise distinct tangents.
    All such multiple contacts and every allowed complex parameter choice
    are included. The choice (p,q)=(3,5) gives nongraph-degree components;
    consecutive-degree graph-dual choices are also allowed but not needed.
(d) Cl(Y)=direct_sum_j Z[M_j], [K_Y]=m sum_j[M_j] is non-torsion, and the
    original source volume omega=dx wedge dy extends as an exact regular
    form on Y, with divisor m sum_j M_j.
(e) For every G in C[U,V] and every j, the residue of every polynomial
    primitive of G(P,Q) omega along M_j is zero.
(f) F is NOT Keller. Precisely,

    J(P,Q)=qm y^(m-1) v^(q-1) (s-2h).                         (5)

    In particular the retained source line y=0 is critical. At a generic
    missing point the normal ramification index is 2m, whereas a Keller
    map with this specified volume would require m+1. No C/287 defect
    values or Keller retained-sheet action may be assigned to this control.

The root-of-unity (3,5) calibration is not replayed. This is a different
all-parameter control of the residue-to-finiteness inference. These particular
complete unions also have the common pure-power projection V=h^q and thus
are within an existing reviewed sufficient-exclusion template for Keller
sources. No new Keller union class is claimed excluded by displaying them.

## 2. Surface, charts, and the actual source embedding

The principal opens D(A(z)) and D(z) cover Y because A(0) is nonzero.
On D(A), setting x=w/A(z) gives the exact ring isomorphism

    O_Y(D(A))=C[x,y,A(x y^m)^(-1)],

with z,h as in (2). On D(z), eliminate w=y^m h/z to obtain

    O_Y(D(z))=C[y,z,z^(-1),h]/(y^(2m)h-g(z)).              (6)

This ring is a domain: the equation is primitive and linear in h, with
coprime coefficients y^(2m) and g(z). If y!=0 its h derivative is nonzero.
If y=0, z is one of the lambda_j and g'(z)=lambda_j^2 A'(lambda_j)!=0.
Thus this chart is smooth; the other chart is smooth by its displayed
localization. They meet in a nonempty dense open, proving smoothness and
integrality of Y, not just of its set of complex points.

The inverse of (2) is x=z/y^m on D(y), and x=w/A(z) on D(A).
These agree on overlap. D(y) union D(A) is exactly Y minus the M_j, proving
the stated open immersion, including the retained line at y=z=0.
The equations at z=lambda_j,y=0 force w=0 and leave h free, so each M_j is
an entire closed affine line and the different M_j are disjoint.

## 3. Finiteness, normalizer identity, and degree

Factor pi into the following concrete maps:

    Y -> A2_(u,v),       u=z, v=s+h;
    A2_(u,v) -> A2_(U,V), U=u+v^p, V=v^q.                (7)

The first map is finite. Indeed its ring has the monic relations

    s^3-v s^2+g(u)=0,    y^m-s=0,    w^2-A(u)h=0,
    h=v-s, z=u.

They make every generator integral over C[u,v]. Dominance follows also from
the field calculation below. The second map is finite because v satisfies
T^q-V=0 and u=U-v^p. Thus pi is finite.

In the common function field L=C(x,y), the elements s=y^m and z=x y^m are
algebraically independent. Set E=C(s,z). Since y^m=s and x=z/s,
[L:E]=m; T^m-s is irreducible over C(z,s) by the s valuation. Further,

    C(u,v)=C(z,s+g(z)/s^2) subset E.

Over k=C(z), the polynomial T^3-v T^2+g(z) is irreducible in k(v)[T].
Regarded as a polynomial in v over k[T], its two coefficients -T^2 and
T^3+g(z) are coprime, and it is linear over k(T); Gauss's lemma gives
irreducibility in k[T,v], then in k(v)[T]. Hence [E:C(u,v)]=3.
Finally [C(u,v):C(U,V)]=q: T^q-V is irreducible by the V valuation,
and u=U-v^p gives C(u,v)=C(U,v).
The tower law gives mu=3mq for every r and every allowed parameter choice.

As Y is normal and finite over C[U,V] with fraction field L, its coordinate
ring is the integral closure: an element of L integral over C[U,V] is also
integral over O(Y) and therefore belongs to O(Y). This proves that the model
is an actual finite normalizer of the displayed NON-Keller polynomial map.

## 4. Complete nonproper divisor and all contacts in this family

For a finite morphism pi:Y->A2 and a dense open X with complement M, the
nonproper locus of pi|X is pi(M) in this example. Outside pi(M), the finite
map has its full source Y=X and is proper. Conversely take any z0 in M_j.
In the smooth chart (6), there are points of X tending to z0 with y tending
to zero, h bounded and z tending to lambda_j!=0. Their source coordinate
x=z/y^m is unbounded while F tends to pi(z0). This proves nonproperness at
every pi(z0), including h=0 and all contact values. No omitted component or
isolated extra nonproper point is being suppressed.

On M_j, (7) gives precisely (4). The polynomial h is integral over
C[h^p,h^q] and their fraction field is C(h), since gcd(p,q)=1. Thus this is
the finite birational A1 normalization. The only intrinsic singularity is
the cusp at (lambda_j,0), which belongs to no other component. For example
(p,q)=(3,5) is a nonconsecutive nongraph degree pair, not the graph-dual
consecutive-degree family. Its components have a (3,5) cusp.

For two parameters lambda!=nu, write a=U-lambda, b=U-nu. At an intersection,
a^q=b^q, a!=b, and a,b,V are nonzero. Thus a=zeta b for a nonidentity qth
root of unity, with

    U=(lambda-zeta nu)/(1-zeta),     V^p=b^q.

The q-1 roots give different U values (the displayed Mobius function is
injective since lambda!=nu); each gives p distinct nonzero V values.
The determinant of the two curve gradients is

    pq V^(p-1)(b^(q-1)-a^(q-1))
       =pq V^(p-1)b^(q-1)(1-zeta^(q-1)) != 0.

This proves p(q-1) transverse contacts for all complex parameters. The
argument includes roots zeta of every nontrivial order dividing q, not only
primitive roots. For r>=3, multiple intersections arise when the parameters
are U minus different qth roots of V^p; at most q components can meet, and
their tangent lines are pairwise distinct. For example, take r=q and all
qth roots of unity as the lambda_j. Then all q components meet at each
(U,V)=(0,V0) satisfying V0^p=(-1)^q. These special complex moduli are
INCLUDED. For (p,q)=(3,5) each pair has twelve contacts and this example
has three ordinary fivefold points.

## 5. Canonical class and exact volume

Surjectivity of the boundary generators in Cl(Y) follows by restricting a
Weil divisor to the factorial X and subtracting a principal divisor there.
If a rational function has divisor supported on the M_j, its restriction to
X is a unit in C[x,y], hence constant. This proves independence and
Cl(Y)=Z^r in the displayed basis.

Near M_j, g'(z) is invertible and differentiating (6) yields

    dx wedge dy = y^m/g'(z) dh wedge dy.                  (8)

Thus omega has order exactly m along each M_j and no zero on X. This is its
entire divisor. The canonical class in the free boundary basis is therefore
m sum_j[M_j], nonzero and non-torsion.

The polynomial one-form on X

    alpha=(m x dy+y dx)/(m-1)

has derivative omega. It is regular along each M_j as well: using (6),

    alpha=(2m y^m h dy+y^(m+1)dh)/((m-1)g'(z)).            (9)

These neighborhoods and X cover Y. Hence omega is globally exact by a
regular one-form, not merely locally exact near its boundary. The condition
m>=2 is essential for this displayed argument and the moment assertion.

## 6. ALL target-weighted residues vanish

All source expressions P,Q in (3) belong to C[x,y^m]. Therefore so does
G(P,Q) for every polynomial G, without a degree bound.

For a monomial x^a y^(mb), choose its polynomial primitive
x^(a+1)y^(mb)dy/(a+1). Near a generic point of M_j hold h fixed in (6).
The implicit equation gives a power series z=lambda_j+O(y^(2m)), with all
powers of y divisible by 2m. With x=z/y^m, the primitive's dy coefficient is

    z^(a+1)y^(m(b-a-1))/(a+1).

Every Laurent exponent is divisible by m, so none is -1 when m>=2.
Consequently its residue is zero. By linearity this proves the assertion
for every G(P,Q), not just finitely many powers. The derivative is regular
because G(P,Q) and omega are regular on Y. The residue is therefore invariant
under local coordinates and independent of the polynomial primitive: the
difference of two primitives on X is an exact polynomial one-form. These
facts are also proved explicitly in proof.md, Lemmas 1.1--1.2.

The obstruction is not that all residues on O(Y) vanish. For instance
eta_(y^(m-1))=x y^(m-1)dy=z dy/y has residue lambda_j!=0.
The finite target algebra sits wholly inside the residue kernels, although
the kernels do not contain the whole normalizer ring.

## 7. Exact failure of the actual Keller hypotheses

Differentiating u=x y^m and v=y^m+x^2 A(x y^m) gives

    J(u,v)=m y^(m-1)(s-2h).

The outer map has Jacobian q v^(q-1). This proves (5), which is nonzero
but not constant. In particular this is a dominant map with genuine source critical
curves, NOT an abstract or localized Keller candidate.

At a generic point of M_j, h!=0 and v=h+O(y^m). The outer map is etale there;
the first map has u-lambda_j a unit times y^(2m), by (6), with tangential
coordinate v. Thus the normal index is 2m and residue degree along M_j is
one (the curve parametrization in section 4 is birational). This is NOT
compatible with the Keller volume relation a_j-1=m for m>=2.

There is also an exact target-polynomial witness of non-Keller behavior:
the irreducible target polynomial V pulls back to the qth power v^q.
Every Keller map pulls square-free target polynomials back to square-free source
polynomials; see the self-contained proof in the companion paper and the
primary-source scope there. All moment tests miss this explicit defect.

## 8. Controls, repair, and actual residual

Negative/mutation controls are: m=1 gives Res_M(x dy)=lambda_j!=0; replacing
a target test by y^(m-1) gives a nonzero residue; repeated lambda values or
lambda=0 destroy the simple-root chart hypotheses; dropping the full source
Jacobian would accept (3) despite its repeated pullback V=v^q. Maximal
multiple-contact parameters are positive coverage controls, not excluded degenerations.

The serious source repair is to retain reduced pullbacks and power descent,
not to add more moments or larger finite enumerations. The companion paper
proves, for an ACTUAL arbitrary Keller source, root closure of C[P,Q] in
C[x,y] and constructive inversion whenever a positive power of any source
polynomial coordinate belongs to C[P,Q]. It provides all four identities at
that precise scope. No such coordinate-power membership has been forced for
arbitrary intersecting nongraph sources.

Universal residual: an actual Keller source satisfying all target moments,
with no proved budget-compatible based core and no source coordinate-power
membership certificate. Its degrees, contact/infinity data and sheet action
remain unrestricted. The present control supplies no new defect slack and
cannot promote the union frontier. A proof must add a genuinely actual-source
geometric implication, not finiteness plus the vanishing moments alone.

## Evidence and provenance

The construction and proofs are author mathematics. The companion checker
uses exact rational/algebraic arithmetic to test charts, monic identities,
Jacobian formulas, moments, multiple-contact controls, and the repaired inverse
construction. Universal parameter coverage comes from the proofs, not the
samples. Independent review and novelty comparison of this explicit combined
family remain pending. Source geometry, finite degree and non-Keller status
must all be checked separately by the reviewer. No claim of a JC2 solution.
