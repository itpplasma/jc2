# Degree-one cusp components and the cross-component unit lattice

20 September 2026. **PASS-WITH-SCOPE / REPAIRED** after Luna review.
Reasoning reference: `5432d8dcd7e2e6313d13c041fba8ef25544c1b3e`.
Note-creation base: `99edcce99c29e7af2cfe9267b5eafb8775aed4b8`.
No CAS replay or JC2 closure accompanies this note. The review repairs the
wording in Section 4 to refer to the level curve `V(T_i-eta)`.

This attacks the all-f_i=1 branch of B0/29. It gives an exact unit lattice
and a lower bound on finite missing punctures, not the upper ramification/
contact inequality rejected by B0/30. The source-specific step uses polynomial
factor degrees and the finite critical locus of the pulled-back cusp.

Reviewed inputs are B0/29 and its Luna review, and
`30-luna-review-contact-comparison.md`, at their centered-origin scopes.
In particular the identity ord_t(h_alpha(P,Q))=e_p I_y(D_alpha,C_beta) is
retained; no unweighted upper bound on e_p or total ramification is inferred.

## 1. Statement

Let P,Q in B=C[x,y] satisfy J(P,Q)=1. Fix coprime r,s>1 and beta!=0, and
assume the target origin lies in the finite-etale open. Put

    gamma(z)=(z^r,beta z^s),
    T=Q^r-beta^r P^s=c product_(i=1)^N T_i,   c in C*,

with distinct irreducible polynomial factors T_i. Suppose every component
C_i={T_i=0} has normalization degree f_i=1 over A1_z. Then N=mu by B0/29.

Write A_i=B/(T_i), and let M_i be the finite set of nonzero z-values missing
from its affine normalization. Thus

    C_i^nu=P1 minus ({infinity} union M_i).

Define the numerical semigroup and its finite gap set by

    Gamma=<r,s>,   G=Z_(>0) minus Gamma,   m=min(r,s).

Define an integer lattice using the ACTUAL puncture positions:

    L_i={ (n_lambda) in Z^(M_i) :
          sum_(lambda in M_i) n_lambda lambda^(-k)=0 for every k in G }.
                                                               (1)

**Theorem U.** Under these hypotheses:

1. A_i^*/C^* is isomorphic to L_i, by the finite-boundary divisor of a unit.
2. If |M_i|<m, then A_i^*=C^*.
3. If mu>1, EVERY factor T_i of maximal total source degree has L_i!=0.
   More precisely, some j!=i gives a nonconstant unit T_j|_(C_i), whose
   nonzero valuation vector belongs to L_i.

Consequently every maximal-degree component has at least m finite missing
punctures. In particular

    #(A_F intersect C_beta) >= m                         (2)

in the nontrivial all-degree-one branch. The target cusp is injectively
parametrized, and none of these points is its origin.

This is a classification constraint on that branch. Its Hurwitz ramification
budget remains R_fin,total=0, so (2) produces no contradiction by itself.

## 2. Affine component geometry

Away from the target cusp origin, etaleness makes the pullback cusp smooth.
At each point above the origin its completed local equation is the irreducible
branch Q^r-beta^r P^s. Thus distinct C_i are disjoint in the affine source.
Every T_j|_(C_i), j!=i, is therefore a unit in A_i.

Degree f_i=1 identifies the smooth projective normalization with P1_z.
There is exactly one point over zero, and it is affine. Its completed local
ring, inside C[[z]], is

    completed (A_i)_0 = C[[z^r,z^s]].                    (3)

Every other affine point is smooth. The point z=infinity is missing because
P=z^r has a pole there. All other missing points form M_i; none equals zero
by the centered-origin hypothesis. These statements use the actual
normalization, not a proposed source chart.

## 3. Exact unit classification

For u in A_i^*, its rational function on P1_z has divisor supported on
M_i union {infinity}. Up to a nonzero constant it therefore has the form

    u(z)/u(0)=product_(lambda in M_i) (1-z/lambda)^(n_lambda),
    n_lambda=ord_lambda(u) in Z,
    ord_infinity(u)=-sum_lambda n_lambda.                (4)

Both signs of n_lambda are allowed. Infinity is included by the last equality.
In characteristic zero the formal logarithm is

    log(u(z)/u(0))
      =-sum_(k>=1) (z^k/k) sum_lambda n_lambda lambda^(-k). (5)

The ring in (3) consists exactly of the series supported on Gamma. Its
maximal ideal is closed under formal log and exp. Thus u and its inverse
belong to (3) precisely when the coefficients indexed by G in (5) vanish.
This proves necessity of (1).

Conversely a vector in (1) defines the rational function (4). It and its
inverse are regular at all smooth affine points. Equation (5) puts both in
the completed cusp local ring. Membership descends to the actual local ring:
write a rational function as a/b in its fraction field and use faithful
flatness of completion on a in b times the completed local ring. Regularity
in every affine local ring then gives u,u^(-1) in A_i. This proves statement 1.

The integers 1,...,m-1 are gaps. If k_i=|M_i|<=m-1, the first k_i equations
have matrix (lambda^(-k)) with rows k=1,...,k_i. Its determinant is a nonzero
Vandermonde determinant times product_lambda lambda^(-1), since the punctures
are distinct and nonzero. Hence every n_lambda is zero. This proves statement 2.

## 4. The whole-plane cross-component argument

Fix i with deg(T_i) maximal. Suppose every T_j|_(C_i), j!=i, is constant.
The constants c_j are nonzero because the affine components are disjoint.
Then

    T_j-c_j in (T_i).

The degree inequality deg(T_j)<=deg(T_i) forces

    T_j=a_j T_i+c_j,   a_j in C*.

It follows that T=Phi(T_i), where Phi is a polynomial of degree N=mu.
If mu>1, characteristic zero gives a root eta of Phi'. The nonconstant
polynomial T_i takes the value eta on an affine curve, and along that curve

    dT=Phi'(T_i)dT_i=0.                                 (6)

But the Keller frame gives

    dT=r Q^(r-1)dQ-beta^r s P^(s-1)dP,
    dT=0 iff P=Q=0.                                    (7)

The last set is finite, since the centered origin is in the finite-etale
open. Equations (6)--(7) contradict each other. Hence some cross-component
unit is nonconstant. Its valuation vector in (4) is nonzero and lies in L_i.
Statements 2 and 3, and consequently (2), follow. QED.

Polynomiality enters through factorization in C[x,y], its constant units,
and its total-degree divisibility rule. J=1 enters through the invertible
coframe in (7). Neither argument works by replacing the source with an
arbitrary localized or formal algebra.

## 5. Controls

### Polynomial non-Keller controls

For F_m=(x,xy^m+y), the full Jacobian is 1+mxy^(m-1), not constant. No Keller
ramification or finite-critical-locus conclusion is imported into this family.
The member F_1=(x,(1+x)y) gives a direct test of the unit lattice. Its pulled-
back cusp is parametrized by

    x=z^r,   y=beta z^s/(1+z^r).

The r finite punctures satisfy lambda^r=-1. The unit 1+x restricts to
1+z^r, with valuation vector (1,...,1). All gap moments in (1) vanish: the
root sum is zero unless r divides k, and a multiple of r is not a gap.
For r<s this realizes the bound |M_i|=m. It is a degree-one non-Keller
control, not a multi-component Keller survivor.

### Localized Jacobian-one, all-degree-one control

In B*=C[x,x^(-1),y], set

    P=-y/(2x),   Q=x^2-P^3-1.                           (8)

Direct differentiation gives J(P,Q)=1. The finite normalization is the
plane with coordinates (P,x), mapping by Q=x^2-P^3-1; B* is its open x!=0.
The field degree is two and the missing target curve is

    D: Q+P^3+1=0.

For gamma(z)=(z^2,2z^3), the origin is in the finite-etale open and the two
lifted components have

    x=epsilon (z^3+1),
    y=-2 epsilon z^2(z^3+1),   epsilon=+1 or -1.

Both have f_i=1, three finite punctures lambda^3=-1, and R_fin,i=0. The unit
x has vector (1,1,1), whose gap moment for <2,3> vanishes. The target contact
is also exact: (Q+P^3+1) composed with gamma=(z^3+1)^2.

Thus centered finite fibres, J=1, all f_i=1 and nonzero unit lattices coexist
on a localized source. Here P,Q are not polynomials in the original plane
coordinates x,y, and B* has nonconstant units. This is not a JC2 candidate.

### Remaining mandatory controls

- Automorphisms have mu=N=1 and no finite missing punctures; statement 3 has
  no hypothesis there, while statements 1--2 correctly give constant units.
- The finite-normalizer model (s,t)->(s^e,t) still has arbitrary e over
  transverse target contact one. This note places no bound on e. Its ramified
  curve restriction is not an all-f_i=1 global plane component as above.
- Local cyclic-node and multiple-branch models are not excluded by a unit
  lattice computed without the global cusp point and polynomial factors.

## 6. Exceptional strata and exact remaining gap

The theorem is over C, so closed-point residue degrees are one. It does not
identify the component degree f_i with a missing divisor's residue degree.
Several missing divisors, including e=1 divisors, may meet at a boundary
point; (4) uses its actual valuation on C_i. Different source components have
separate puncture sets even when their images coincide. No such contribution
is canceled across components, and no target intersection multiplicity is
replaced by a ramification index.

The cusp origin must remain outside A_F. Otherwise zero may be missing and
(3)--(5) no longer give these constraints. The assumptions r,s>1 and beta!=0
are explicit. Infinity is the single point above z=infinity together with
all source-infinity points at the finite values in M_i; none is discarded.

**FIRST UNSUPPORTED IMPLICATION:**

> The literal RNS/Keller equations in the all-f_i=1 branch force L_i={0}
> for at least one maximal-total-degree factor T_i.

The theorem proves that such a factor would be contradictory, not that it
exists. Neither generic-position reasoning nor the contact identity of B0/30
supplies it. The root-of-unity controls show that the integer gap moments can
have nonzero solutions. No upper finite contact budget has been proved.

## 7. Finite Luna checks

1. Audit the completed cusp ring, the log/exp gap criterion, and descent from
   completed local membership to the actual affine component ring.
2. Check the maximal-degree divisibility argument and the critical-curve
   contradiction against (7), including N=1 and all scalar factors.
3. Verify (8), its normalization, both degree-one branches, their punctures,
   and the F_1 root-sum control. No degree sweep or theorem search is needed.

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
