# Two singular missing primes: an L-space filling obstruction

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: r5_two_singular_trace_low. Base and exact source hashes: freeze.json.

## Claim and first checkpoint

Let X=C^2 -> Y -> C^2 be the actual finite normalization of a polynomial
Keller pair. Assume the complete nonproper curve is irreducible, with
birational polynomial parametrization of coprime degrees 2<=r<s and the
non-special marked T(r,s) infinity end. Suppose Y minus X consists of
exactly two missing primes, both singular in Y. Then no such source exists.
There is no degree, ramification, quotient-order, or Seifert-pattern bound.

The reviewed BGV/ADM input makes each missing prime M_i an A1, the two
primes disjoint, with exactly one cyclic quotient point on each. Theorem R
supplies residue degree one and identity action of the actual marked outer
fibre. The new argument uses the WHOLE outer boundary of the normalizer
core, not the surgery boundary of an embedded subtrace. That whole boundary
is a lens space. A differentiably trivial Stein deformation of its minimal
resolution preserves this boundary and a positive-square trace class.
Ozsvath--Szabo's L-space filling theorem gives the contradiction.

The original t=0 checkpoint survives the individual knot Floer tests at
equality. Its two-component linking form has a positive direction, however.
The same mechanism works for t=1,2, so the statement covers all t.

This is a two-dimensional argument: a source B4, Seifert fibrations of S3,
and symplectic fillings in real dimension four. The C3 control supplies
none of these. More than two missing primes, special or reducible ends,
and unrestricted JC2 are not asserted to be excluded by this packet.

## 1. One actual source, two quotient caps

Use the exact reviewed inputs pinned in freeze.json:

* Theorem R in connector-20260923/y-normalizer-constraints, with its Opus
  review: the complete coprime irreducible marked end, singular Y allowed.
* r5-hm2-t0-stein-low/proof.md and fresh Luna review: the simultaneous
  source-boundary construction with one quotient cap, regular normal
  handles, and the common marked corner frame.
* BB1 r5ii-multiprime-singular Lemma S and its scoped review: signed
  quotient cap slope, rederived below at both disjoint primes.
* r5-positive-loss-max/proof.md Section 3 and Luna review: the WHOLE
  resolved normalizer core admits a same-boundary Stein deformation.

We extend the mixed-prime source construction only by replacing the second
smooth cap with its actual quotient cap. At each finite quotient point
z_i the pair is 1/g_i(1,-e_i), g_i>=2 and gcd(g_i,e_i)=1. The two local
resolutions are disjoint from each other and from every infinity collar.
They do not alter the marked original plane. The common compactification
with the source P2 still supplies its core W_X=B4 and boundary S3.

Theorem R identifies one positive outer fibre h at BOTH corners. In the
fixed-eta collar eta=u_i^{k_i}w_i^{e_i}, the negative u_i-turn has closed
lift because rho(h)=id. Thus e_i divides k_i and

    h=(k_i/e_i)m_i-d0_i,       Delta(m_i,h)=1.                (1)

No extra longitude twist is introduced: the single marked target isotopy
fixes eta, and its lift is performed in disjoint corner patches. This is
the reviewed mixed-prime adapter, which is smooth at infinity regardless
of the finite quotient points.

At z_i the invariant coordinate-torus splitting of its lens link gives a
solid torus P_i complementary to the missing-axis neighborhood. Let beta_i
be its meridian, and K_i its core as embedded in the actual source S3.
The quotient-axis computation gives Delta(beta_i,m_i)=g_i. Cut the original
source boundary along both collars; retained fillings are included in V0:

    S3=V0 union P1 union P2.                                (2)

There is a second, different filling on the same V0:

    boundary W_Y=V0(m1,m2).                                 (3)

Here W_Y is a compact normalizer core whose boundary is the lift of a large
target sphere. Restoring each missing prime fills its boundary torus along
its normal meridian m_i. The quotient point lies INSIDE W_Y; its local lens
link is not an additional component of boundary W_Y. Formula (3) is the
disjoint two-prime version of the one-prime boundary comparison, performed
at both corners simultaneously. Resolving the finite points does not
change this outer boundary.

Put L=r+s. Per-prime quotient adjunction and the corner Jacobian order give

    beta_i=a_i*m_i-g_i*h,       a_i*e_i=g_i*L-1,   a_i>0.     (4)

For completeness, if Mbar_i^2=-b_i, Q-adjunction with different 1-1/g_i
gives e_i*b_i=A_i+1+1/g_i. The corner Jacobian gives
A_i=k_i-L-1. The quotient cap meridian is g_i*d0_i-g_i*b_i*m_i.
Substitution of (1) gives (4), with the same sign as BB1 Lemma S.
Disjointness of the two missing closures means no other missing curve
contributes to this local adjunction calculation.

## 2. The outer boundary is a lens space

Let A_1,...,A_t>=2 be the genuine cone orders of V0, set D=product A_l,
and Pi=D*a1*a2. Filling (2) extends the fibration over the original S3,
so the base is S2 and

    t+[a1>1]+[a2>1]<=2.                                    (5)

Each filling in (3) has distance one from h by (1). Hence it adds a REGULAR
fibre, not a cone point. Thus boundary W_Y is Seifert over S2 with only
the original t<=2 cone points. Such a manifold is a union of two solid
tori: split its base sphere into disks, putting at most one cone point in
each disk. It is consequently a lens space or S1 x S2.

The signed Euler number for filling by all normal meridians is, up to an
overall convention irrelevant here,

    E_Y=mu/(r*s) != 0.                                     (6)

This is the same fibre-degree-one pullback of the target torus-knot end
used in the reviewed one-prime and mixed-prime Euler equations. Equivalently,
start from E_source=mu/(r*s)-g1/a1-g2/a2 and undo its two cap contributions.
The Seifert homology order is D*abs(E_Y), so H1(boundary W_Y;Q)=0. This
excludes S1 x S2. Therefore boundary W_Y is a lens space, with S3 allowed.
No choice of contact structure is made or needed in this identification.

Here is a check of the Euler sign needed in the trace below. The base
orbifold equation with d=mu-e1-e2 gives

    mu*L/(r*s)=e1+e2-t+sum_l 1/A_l.

Use (4) in E_source to obtain

    L*E_source=-t+sum_l 1/A_l-1/a1-1/a2<0.

Since the cap filling is S3, Pi*abs(E_source)=1. Therefore

    E_source=-1/Pi.                                       (7)

## 3. The actual simultaneous handle form has a positive class

Choose one smooth disk on each M_i, away from both quotient points.
Its normal disk attaches a two-handle to the SAME W_X=B4. The two handles
are disjoint near attachment. The ith attaching knot is m_i pushed into
P_i, the winding-g_i cable of K_i, with its normal product framing.
Capping pushed-in Seifert surfaces gives compact smooth cycles Sigma_i
in the regular part of W_Y. They may intersect one another; their
intersection is the actual linking number. They avoid both resolution
chains. The Keller canonical divisor also gives

    <c1,Sigma_i>=1-e_i,                                   (8)

although the obstruction below needs only their intersection form.

The fibre-degree-one transfer on the complete marked exterior gives
sum_i m_i=(mu/(r*s))*h after retained meridians die. Combining this with
(4) and (7) gives in the complement of the CORE link K1 union K2

    h=-Pi*(beta1/a1+beta2/a2).                              (9)

Consequently the beta_i coefficient of m_i is
q_i=(1-g_i*Pi/a_i)/a_i. Its longitude coefficient is g_i, so its torus
framing as a cable is n_i=g_i*q_i. For i!=j the core linking from (9) is
-Pi/(a_i*a_j); winding both actual attaching knots multiplies it by g_i*g_j.
Thus the intersection matrix on the actual capped cycles is

    Q_ii=g_i/a_i-Pi*g_i^2/a_i^2,
    Q_12=Q_21=-Pi*g1*g2/(a1*a2),
    Q=diag(g1/a1,g2/a2)-Pi*v*v^T,
    v=(g1/a1,g2/a2).                                     (10)

This extends the reviewed mixed-prime matrix by using the SAME quotient
normal-disk calculation at the second prime. It is not obtained by adding
inequalities for individual knots. Rational expressions in (10) are
integers for the actual attaching link. Reversing orientations of a knot
conjugates Q by a diagonal sign matrix and does not change its signature.

There is an explicit integral positive class. Set

    Z=g2*a1*Sigma1-g1*a2*Sigma2.

Its coefficient vector is orthogonal to v, so (10) gives

    Z^2=g1*g2^2*a1+g2*g1^2*a2>0.                          (11)

This proves Z is nonzero in the ambient resolved core's real homology:
a zero class has zero self-intersection. In particular, no relation from
other handles or resolution plumbing can kill Z or erase its positive
square. We need not assume that the full trace homology injects. The
normal disks and the capped surfaces are constructed inside the same
oriented four-manifold, so their pairings persist under inclusion.

At the original t=0 checkpoint, Pi=a1*a2, L=a1+a2 and q_i=-k_i<0.
The relations become g1*a2-a1*k1=1, g2*a1-a2*k2=1, e_i=g_i+k_i.
The individual cable Floer inequalities permit equality. But (11) remains
strictly positive. This explains precisely what the simultaneous test sees
that the one-knot tests miss.

## 4. A Stein filling of that whole outer boundary

An embedding of the trace into an arbitrary Stein surface is INSUFFICIENT
for the next argument. We construct a compact Stein filling W with the
outer boundary (3), carrying the same cycles and intersection numbers.

Choose a strictly pseudoconvex normal domain W_Y with boundary (3), using
|P|^2+|Q|^2 plus a small affine-embedding norm perturbation. At a large
regular level this changes the boundary by a collar isotopy in Y_reg.
Choose a slightly larger such domain. Resolve BOTH quotient points
minimally in that larger domain. Every compact analytic curve is
exceptional, since its image in affine Y is a point. Its exceptional set
is the disjoint union of the two minimal quotient chains. Every component
has square at most -2, so there is no exceptional curve of the first kind.
The larger resolved domain is therefore a smooth minimal relatively
compact strictly pseudoconvex surface.

Bogomolov--de Oliveira Theorem (2') gives a small deformation to a Stein
surface; their Proposition (2) provides the C-infinity trivial deformation
used in the construction. Transport the INNER resolved W_Y together with
a collar into this family. Strict pseudoconvexity on its compact collar
is open under a sufficiently small change of complex structure. The
transported inner domain is thus a relatively compact strictly
pseudoconvex domain in a Stein surface, hence is a compact Stein domain W.
The margin between inner and outer domains keeps its boundary in that
collar. This proves

    W diffeomorphic to the minimal resolution of W_Y,
    boundary W diffeomorphic, with boundary orientation, to V0(m1,m2).

The two finite quotient chains do not change any hypothesis of the
one-prime construction. The diffeomorphism transports Sigma_i and Z,
so (11) proves b2+(W)>=1. No Stein structure on the literal two-handle
subtrace is assumed. No contact property of its surgery boundary is used.

## 5. The filling contradiction and exact literature import

Ozsvath--Szabo, Holomorphic disks and genus bounds, Geometry & Topology 8
(2004), 311--334, Theorem 1.4, printed p.315, states that symplectic
fillings of L-spaces have b2+=0. The definition and the inclusion of all
lens spaces are on printed p.314. I read those statements and their
Theorem 1.4 proof, printed pp.328--329, in the published primary PDF:
https://msp.org/gt/2004/8-1/gt-v8-n1-p08-p.pdf . This is a theorem-level
import, not a reproof of Heegaard Floer theory. The theorem applies to
any boundary contact structure that has the given symplectic filling;
it does not require the standard quotient contact structure.

By Section 2, boundary W is a lens space in its inherited orientation.
Lens spaces of either orientation, including S3, are L-spaces. By
Section 4, W is a Stein domain, hence a strong and therefore weak
symplectic filling of its complex-tangency contact boundary. The theorem
therefore gives b2+(W)=0, contradicting (11). This proves the author claim.

For the source adapter I also read Bogomolov--de Oliveira, Stein small
deformations of strictly pseudoconvex surfaces, primary author PDF
https://www.math.miami.edu/~bdeolive/amss.pdf , Theorem (2') printed p.2,
and Proposition (2) with its proof, printed pp.6--7. The hypotheses and
same-boundary application are verified explicitly in Section 4. The
previous Luna review is retained for the one-prime instance; two finite
disjoint quotient chains are the new application needing fresh review.

## 6. Controls, review boundary, and possible next extension

The affine Danielewski plane-open controls may have a source ball and
lens-space boundary; their actual trace forms are negative definite.
They do not satisfy the Keller slope/transfer equations (4),(9), which
are precisely what force (11). A quotient germ alone lacks the common
source B4 and marked complete target end. An arbitrary Stein-embedded
indefinite trace need not have a contact-type lens boundary; Section 4
establishes that stronger property only for the whole actual normalizer
core. The C3 control lacks the real-four-dimensional filling problem.

First bad bridge claimed: none within the stated scope. Review should
separately reconstruct (i) the two-singularity common boundary adapter
(2)--(4), (ii) actual cable framings and off-diagonal linking in (10),
(iii) preservation of the WHOLE inner core as a Stein domain, and (iv)
the L-space filling theorem's application. If any source adapter fails,
Sections 2--5 remain a conditional obstruction for its explicitly
specified trace and same-boundary filling. No authoritative status is
changed; no finite computation is used to prove the universal statement.

A potential extension, NOT promoted here: for H>=2 disjoint quotient caps
the analogous matrix diag(g_i/a_i)-Pi*v*v^T is positive on ker(v^T), of
dimension H-1. If one proves the same simultaneous source and whole-boundary
adapter for all H, normal fillings still add only regular fibres and the
same lens-space obstruction applies. That is a separate source application,
not a consequence asserted from a numeric matrix alone.
