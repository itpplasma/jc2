# A nonmonic g=n=1 control for retained-curve compatibility

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
Initial synchronized base: `bce2bf64920803dd1346d0237c5a8e0d857d9037`.
Before writing, main was synchronized to
`9b3ed3380140fe2a10e8de64225b71eb356ed5ca` and its new reviews, Euler
identity, and central-curve collision note were read. No CAS or gate was
executed by this frontier author. This note has no dependency on the new
Euler identity or on a generic-to-special Kummer adapter.

## 1. Scope audit and fixed object

The monic theorem and reviews 163--164 remain valid at their recorded
scopes. Monicity, coprime negative coordinate orders and a nonconstant
leading residue are simultaneous premises. They do not cover a polynomial
whose leading coefficient in y is x, or a monic polynomial with constant
leading residue. Review164 conditionally passes notes02--04, retaining the
generic-form-to-algebraic d=1 Kummer adapter as an explicit dependency.

We examine precisely the nonmonic survivor from the monic note, in ONE
original polynomial ring B=C[x,y]:

    x=z^-2,  y=z^-3+z+z^6 w,  v=ord_z,
    H=y^2-x^3-2x,  K=xH-1,  T=H^2 y,
    A_v={f in B:v(f)>=0}.

Then

    H=z^2+2z^3w+2z^7w+z^12w^2,
    K=2zw+2z^5w+z^10w^2,
    v(H)=2, v(K)=1, v(T)=1.

The primitive jet has m=2, M=6, g=1 and volume exponent e=4:
dx wedge dy=-2z^3 dz wedge dw. In a non-Keller control this e is NOT
automatically a target ramification index. We do not substitute it for one.

Use the genuine irreducible source curve

    R: K=xy^2-(x^2+1)^2=0.

Its normalization is C*, with x=z^-2, y=z^-3+z. Its two source nodes
are (x,y)=(i,0),(-i,0); normalization pairs are z,-z with z^4=-1.
In the root chart its strict transform near (0,0) is w=0, since
K=zw(2+2z^4+z^9w). This is an explicit source curve; it is NOT asserted
to be the retained prime selected by a hypothetical Keller normalizer.

## 2. Three mechanisms

### A. Source-node action values, beyond principal parts

For any actual Keller pair and any normalized source curve, let p,q be
the restrictions of P,Q. The global polynomial primitive implies

    nu^*(Q dP+x dy)=d(nu^*R_0).

Besides vanishing residues, a primitive must take equal values at the two
normalization points of EVERY finite source node. This is an additional
test relative to merely matching polar parts at z=0. It is an application
of the existing primitive identity, not a new abstract exactness theorem.

On this R, take p=z^2 and q=z(1+z^4)b(z^2). The simpler choice b=-1
fails the node-value test: a primitive is

    (3/5)z^-5-z^-1-(2/3)z^3-(2/7)z^7,

whose value at z^4=-1 is -(128/105)z^-1. Opposite points give different
values. That attempted restriction cannot come from a polynomial Keller
pair. However the repair

    b(H)=-(27+22H^2)/5                                    (1)

kills the discrepancy at BOTH nodes. Its full Laurent primitive is

    (3/5)z^-5-z^-1-(18/5)z^3-(14/5)z^7-(4/5)z^11,

and is the restriction of the single source polynomial

    R_0=(3/5)xy-(8/5)yH-2yH^3-(4/5)yH^5.                 (2)

Thus node-action constraints are real, but they can be satisfied by this
nonmonic g=1 curve. Verdict: the proposed period-only exclusion fails.

### B. The complete first normal derivative along R

Prescribing p,q does not prescribe J(P,Q) on R. For arbitrary source
polynomials A,B_1, replacing P_0,Q_0 by P_0+KA,Q_0+KB_1 gives

    J(P,Q) = J(P_0,Q_0)+A J(K,Q_0)+B_1 J(P_0,K) mod K.   (3)

This tests the conormal data, including both finite source nodes, rather
than only the tangent map on a smooth retained branch. With P_0=H,
Q_0=T b(H), the polynomial choices

    A=-(8/5)H,  B_1=T c(H),
    c(H)=(298+792H^2)/25                                 (4)

make (3) identically 1 in B/(K). All these corrections remain in A_v.
Thus exact Jacobian one on the ENTIRE source curve is compatible with
the corrected node actions. Verdict: the first-normal-order exclusion fails.

### C. Simultaneous source membership and a finite escaping end

The expressions in A and B alone contract z=0. One can make its image
nonconstant while preserving (2)--(4), using a source polynomial in
K^2 B intersect A_v:

    xK^2|_(z=0)=4w^2.

For any lambda in C*, define the actual polynomial pair

    P_lambda=H(1-8K/5)+lambda xK^2,
    Q_lambda=T[b(H)+K c(H)].                             (5)

Both lie in A_v. The axis z=0 maps to (4lambda w^2,0), and the source
curve R maps to (z^2,z(1+z^4)b(z^2)). These image germs meet transversely
at the origin. The root-chart map is finite locally at (z,w)=(0,0).
This gives a finite escaping end with source-polynomial membership, rather
than an arbitrary formal cover. It still has a decisive transverse defect:

    J(P_lambda,Q_lambda)(0,0)=0.                         (6)

Verdict: these three compatibility tests together do not force J=1.
No whole-source quasi-finiteness or actual multibranch NONPROPER divisor
is claimed for (5). In particular the second image germ above has not
been identified as another component of the nonproper divisor.

## 3. Strongest proved statement and derivation

**Countercontrol theorem.** For every lambda!=0, (5) has all the following
properties: P_lambda,Q_lambda belong to the fixed A_v; J=1 modulo K;
both polynomial primitive identities hold after pullback to the normalization
of R; the axis has nonconstant image and the root-chart fiber at (0,0)
has local length two; generic horizontal degree n and central degree n_0
are both one. Yet (6) holds, so none is a Keller pair.

The primitive assertions mean equality of differentials on the normalization.
They do not silently assert equality of conormal forms or remove possible
torsion in the singular curve's differential module.

**Proof.** Membership follows directly from the displayed valuations and
v(xK^2)=0. On R set s=xH=1. Direct polynomial differentiation gives

    J(H,K)=-2T/H,
    J(H,T)=-3s^2-2H^2,
    J(K,T)=s^3/H+6Hs+5H^3,
    T^2/H=s^3+2H^2s+H^4.                                (7)

The divisions in (7) are polynomial identities after multiplication by H;
their use modulo K is legitimate because xH=1 there. Put u=H^2.
The initial determinant and the correction from (3) are respectively

    -b(H)(3+2u),
    (1+u){alpha[b(H)(1+5u)+2H(1+u)b'(H)]-2(1+u)c(H)},
    alpha=-8/5.

The expression in braces equals -(4/5)(19+11u), while
1+b(H)(3+2u)=-(4/5)(1+u)(19+11u). Their sum is 1.
The additional lambda xK^2 changes no derivative modulo K. This proves
J=1 on R, including its two nodes.

On the normalization of R, p=z^2 and q=z(1+z^4)b(z^2).
Differentiating (2) gives exactly q dp+x dy. The companion primitive
is P_lambda Q_lambda+xy-R_0, since d(PQ+xy) is the sum of the two
primitive left sides. These statements involve ONE polynomial R_0.

At (z,w)=(0,0), Q_lambda=z times a unit with constant coefficient
-27/5. Modulo z, P_lambda=4lambda w^2. Thus the completed local fiber
ring is C[[w]]/(w^2), and the local fiber has length two. The central
image is smooth there, with tangent (0,-27/5); the axis image is Q=0.
The actual source points on R escape as z->0.

Over C(w), the z-degrees of the two substituted polynomials are 22 and
64. A common polynomial normalization parameter has degree dividing their
gcd, hence n is 1 or 2. A quadratic parameter would give a reflection
symmetry z->a(w)-z. The z^21 coefficient of P_lambda is zero and its
z^22 coefficient is nonzero, forcing a=0. But its z^3 coefficient is
-6w/5, so P_lambda is not even. Therefore n=1. On the central slice,
p=z^2 and q=z times a nonzero polynomial in z^2 give C(p,q)=C(z), so
n_0=1. This respects the concurrent source-collision restriction.

At the original source origin H=T=0,K=-1. Every first derivative of
Q_lambda vanishes, which proves (6). More strongly, on the auxiliary
axis one computes

    J_(z,w)(G_1,G_2)|_(z=0)=(216lambda/5)w.

Hence J(P_lambda,Q_lambda) has valuation -3 at the chosen divisor.
The exact Keller volume equation fails generically transversely even
though its restriction to R is exact. QED.

## 4. Controls, exceptions and first gap

| Mandatory control | Tests A--C and exact scope |
| --- | --- |
| Note156 positive polynomial control | Already compatible with positive jets and retained-curve primitive data; its nonconstant Jacobian remains essential. The new control treats the specific nonmonic g=n=1 class. |
| Localized J=1 node family; B_* | Exact local coframes can pass; localization does not establish membership in the fixed whole polynomial source. No extra source-unit inference is used. |
| Coherent x^r y^s-y shadows | Arbitrary finite depth does not imply an exact mate. Here only first normal order is claimed; no all-depth construction is inferred. |
| F_m and G_N | Non-Keller controls; G_N also permits contraction. No Keller consequence is imposed on either. |
| Root-cover/torsor controls of notes02--03 | Membership is checked by literal substitution. Finite normalizer, actual boundary disjointness and target incidence are not fabricated. |
| Cyclic and separate-cyclic nodes | Local equations do not produce a source polynomial primitive; the control above supplies one only on the stated curve. |
| Cubic and unibranch cusps | A cusp creates no source-node pair automatically. All node tests use actual equal source points, never target-only identifications. |
| Boundary-unit surface | Class-group or constant-unit data alone supply none of the missing transverse equations. |
| Triangular automorphisms | Preserve the primitive and Jacobian laws; no missing valuation satisfying the full hypotheses is claimed. |

The chosen outcome is the combined countercontrol, because it keeps a
single source, a nonmonic key, g=n=n_0=1, source collisions, primitive
values, normal derivative data and a finite escaping end explicit.
It does not impose all missing primes, actual retained ideals from a
Keller normalizer, target-infinity relations, or SG05--SG07 data.

**FIRST UNSUPPORTED IMPLICATION:** the reviewed actual retained ideal and
all other boundary records force an incompatibility with
J(P,Q)=1 on the whole polynomial source when g=n=1 and no qualifying
monic key exists.

The stronger premise J=1 is exactly what (5) fails; its failure does not
falsify that open implication. It falsifies the weaker proposed replacement
of that premise by membership, retained-curve actions, first normal order
and endpoint incidence. A fully source-faithful countercontrol would also
need the actual nonproper multibranch record; none was obtained.

Nonnegative companion orders, multiple Puiseux pairs, other nonmonic keys,
special Kummer places, rank changes away from R, all other missing
components and infinity remain uncovered. No fixed-N finiteness assertion,
universal trace regularity, polynomial Keller counterexample or JC2 proof
is claimed.

## 5. Finite Luna handoff

1. Independently divide J(P_lambda,Q_lambda)-1 by K in Q[lambda,x,y].
2. Check the two normalized primitive identities and both source-node pairs;
   separately decide whether any nodal differential torsion survives.
3. Expand the substitution, the degrees 22 and 64, the z^3 coefficient,
   the local fiber ideal and the generic transverse Jacobian defect.
4. If useful, test global quasi-finiteness and the complete nonproper set
   of (5); the present theorem does not depend on either unproved property.

**Verdict: CENTRAL IDEA FALSIFIED, WITH USEFUL SURVIVOR CLASS.**
