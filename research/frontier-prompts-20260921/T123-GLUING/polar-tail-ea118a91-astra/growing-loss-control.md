# Fixed critical branches with unbounded actual quotient order and polar loss

21 September 2026. AUTHOR-PROOF / independent review PENDING.
Continuation of cap-polar-coercivity.md. This file tests the first remaining
local-to-global step instead of assuming its bounded-loss hypothesis.

## EXACT TARGET AND RESULT

A proposed stronger conclusion would remove the bounded-actual-polar-loss
hypothesis from Theorem BT using only a fixed target singularity, the actual
cyclic quotient pair, its endpoint resolution, and the scalar cap equation.
That implication is false. We construct actual finite germs for every H>=2
with all of those LOCAL properties and unbounded H and kappa.

There are two controls. The first is a fixed ordinary cusp with L=5,A=1.
The second has the fixed two-characteristic branch

    B: z |-> (z^4, z^14+lambda*z^19),  lambda!=0,

and fixed L=18,A=1. In the second control the actual invariants are

    quotient order H; normalized critical degree downstairs 1;
    local surface degree 56H; normal index e=18H-1;
    nu_line=(4H-1)^2; kappa=16H-7; retained defect 38H+1.  (C)

Even the nominal coprime infinity degrees (p,q)=(7,11) have sufficient
NUMERICAL finite-delta room for B and a collision. We DO NOT construct a
polynomial curve of those global degrees or an actual source realizing
that ledger. This is a test of local-plus-numerical reasoning, not a
Keller counterexample or a refutation of a genuine full-source theorem.

The positive repair is already Theorem CP: the same cap equation forces
loss to grow at least linearly with H when A is bounded. The first global
problem is to exclude or control that actual growing-loss regime. Neither
this countercontrol nor Theorem CP proves the unrestricted contradiction.

## 1. Classical polynomial existence with the exact multiplicities

We use a primary, theorem-level version of the Davenport--Zannier
existence result, and also give its elementary passport construction here.
For every k>=1 and every odd b>=3 there are monic, squarefree, coprime
polynomials p(z),q(z) over C such that

    deg p=2k,  deg q=bk,
    deg Delta=k(b-2)+1,  Delta=p^b-q^2.                  (1)

Only b=3 and b=7 are needed below. The squarefree and disjoint-root
requirements are essential, not additional guesses about a numerical
power difference.

### 1.1 Exact classical import

Pakovich--Zvonkin, arXiv:1306.4141v1, Proposition 2.11 and Proposition 2.12
(printed p.7), identifies a connected bicolored plane map with a rational
Belyi function having the prescribed vertex and face multiplicities. Their
Theorems 2.24 and 3.1 (printed pp.10--11) give the equivalent polynomial
existence criterion. For partitions

    alpha=(b repeated 2k times), beta=(2 repeated bk times),
    common sum n=2bk,

all entries have gcd one. The number of parts is (b+2)k<=2bk+1. Thus
(1) is exactly the attained difference-degree bound
n+1-(b+2)k=k(b-2)+1, with all distinct zero/one preimages. This is
CLASSICAL-IMPORTED, not a newly claimed polynomial existence theorem.
The authors credit Stothers and Zannier; no unread original theorem is
silently used. The precise primary version and read depth are recorded
in literature-proposal.md.

### 1.2 A constructive passport valid for every k

For completeness, start with a plane trivalent tree with 2k vertices.
For k=1 this is a single edge. For k>=2 it has k-1 internal vertices of
degree three and k+1 leaves of degree one. Such a tree is constructed by
an internal chain, attaching leaves to make every internal degree three.
At a vertex of degree d in {1,3}, attach (b-d)/2 small loops in consecutive
sectors. Each vertex now has degree b. The number of added loops is

    [2bk-2(2k-1)]/2=k(b-2)+1.

Insert a white vertex into every edge and loop. All black vertices have
degree b, all white vertices degree two, and each small loop gives one
face of degree one (half its boundary length in the bicolored convention).
There is one other face, of degree k(b+2)-1. The map is connected and on
the sphere: adding each small loop splits a face without adding genus.

Proposition 2.11 realizes this ACTUAL ribbon map by a rational Belyi
function. Put its unique nonsimple pole at infinity. Its numerator has
2k distinct roots of multiplicity b, while the numerator of f-1 has bk
distinct roots of multiplicity two. The finite simple poles give a
denominator of degree k(b-2)+1. Normalize the common leading coefficient
over C. This yields p^b, q^2 and their difference in (1).

The permutations used here have degree 2bk. They construct a rational
function on P1 ONLY; they are NOT the original Keller sheet action, an
exterior quotient, or a source filling. The finite two-dimensional map
constructed next has a different degree.

## 2. Constant Wronskian and homogeneous finite maps

Let p,q be any polynomials supplied by (1). Define

    W=2p q'-b p' q.

Differentiating Delta=p^b-q^2 gives the polynomial identity

    b p' Delta-p Delta'=q W.                            (2)

The left side has degree bk, since its leading coefficient is the
nonzero leading coefficient of Delta times k(b+2)-1. Therefore W is a
nonzero CONSTANT. This also directly excludes a common root of p,q or
a repeated root of either: each would force W to vanish at that root.

Homogenize with source coordinates (s,t):

    P=s^(2k) p(t/s),   Q0=s^(bk) q(t/s).

Their only common zero is the origin. On s!=0 this follows from
coprimality; on s=0 their restrictions are t^(2k),t^(bk). Hence their
homogeneous parameter ideal has finite colength, and the polynomial map
is finite. Equivalently, its graded coordinate ring is a finite module
over the subring generated by these homogeneous parameters. Its local
and global degree is 2b k^2, and differentiation gives exactly

    J(P,Q0)=k W s^((b+2)k-2).                            (3)

The finite-colength conclusion can also be read by intersecting Q0 with
the 2k distinct lines of P=0: each contributes bk. Thus no global root
count has been substituted for a local degree.

## 3. Fixed-cusp, genuinely global finite-normalization control

Set b=3,k=H and take the quotient by the scalar action

    (s,t)->(zeta s,zeta t), zeta^H=1.

Both polynomials in (3) are invariant. The quotient is an actual cyclic
pair of type 1/H(1,1), and is free away from the origin. The descended
finite map has degree 6H, sole critical prime M (the image of s=0), and
normal index e=5H-1. On M its parametrization is

    z=t^H |-> (z^2,z^3),

so its normalized degree is one. The inverse generic target line has
initial homogeneous form P, a product of 2H distinct lines; hence

    nu_line=(2H-1)^2,   kappa=4H-3,   r=H+1.             (4)

The critical branch is the SAME cusp for every H. The exact scalar cap
relation holds with L=5,A=1:

    e*A=5H-1=H*L-1.

The scalar quotient has a one-curve resolution with self-intersection -H;
its endpoint complementary minor is one, consistent with A=1. This is an
actual local resolution statement, not a choice of external filling slope.

Here the underlying homogeneous map is globally finite. Moreover
Y minus M is C* x C, with coordinates (s^H,t/s), and the restriction of
the finite map is etale there. This open source has Euler characteristic
zero and fundamental group Z, NOT the plane's T1/T2. Thus this is a
particularly strong local/scalar control, not a polynomial Keller source.

## 4. A polynomial lift that preserves the critical axis

The multi-Puiseux extension must not change normalized critical degree
without tracking it. The following lemma supplies a genuine finite germ,
not just a prescribed critical image.

Suppose P=s^M p(t/s), Q0=s^N q(t/s) are homogeneous of degrees M<N,
with p,q monic and coprime, p squarefree, and

    J(P,Q0)=c0 s^(M+N-2),  c0!=0.

Let D>=M+N be an integer. Take the formal Laurent expansion of
p(z)^(D/M) at infinity, with leading term z^D, and let R_D(z) be its
POLYNOMIAL PART. All its coefficients are determined by finitely many
binomial operations on p. Put

    E_D(s,t)=s^D R_D(t/s),  Q=Q0+lambda E_D.

**Lift lemma.** For every complex lambda, (P,Q) is a finite germ of the
same local degree MN, and

    J(P,Q)=s^(M+N-2) times a holomorphic unit at zero.    (5)

Proof. Write p^(D/M)=R_D+T with T=O(z^-1). Differentiating the formal
identity gives M p(p^(D/M))'-D p' p^(D/M)=0. Consequently

    M p R_D'-D p' R_D=-M p T'+D p' T

is a polynomial of degree at most M-2. Homogenization therefore makes
J(P,E_D) divisible by s^D. Since D>M+N-2, it changes only the positive-order
part of the unit in (5), not the critical-axis multiplicity. At every line
of P=0, the nonzero leading Q0 term has order N, while E_D has order D>N.
Thus all M local intersection contributions remain N. This proves (5)
and the local degree MN. There may be additional critical curves outside
the germ; global etaleness is NOT asserted for this perturbed map. QED.

This lemma is derived here and uses no discriminant classification. A raw
monomial perturbation t^D generally fails its divisibility requirement;
the polynomial-part operator is necessary.

## 5. Fixed multi-Puiseux branch with fixed L and unbounded H

For every H>=1 use (1)--(3) with b=7,k=2H. Then

    M=4H, N=14H, J(P,Q0)=2H W s^(18H-2).

Apply the lift lemma with D=19H and lambda!=0. The resulting polynomials
have the critical image parametrization

    (t^(4H),t^(14H)+lambda*t^(19H)).

They are invariant under scalar mu_H because each homogeneous summand's
degree is a multiple of H. The quotient is again the actual pair
1/H(1,1) with missing axis M. Now gcd(4,14,19)=1, so the upstairs
critical-curve normalized degree is H and the downstairs degree is ONE.
In its parameter z=t^H the reduced branch is exactly the fixed B in (C).
It has two gcd drops, 4->2->1; this is not a one-Puiseux-pair branch.

The local map degree upstairs is 56H^2 and downstairs 56H. Its normal
index is 18H-1 by (5). The inverse generic target line starts with P,
which is an ordinary 4H-fold point. The two homogeneous initial partials
have isolated common zero, so higher terms preserve their complete-
intersection length. It follows that

    nu_line=(4H-1)^2,  kappa=16H-7,
    r=56H-(18H-1)=38H+1,
    e*1=18H-1=H*18-1.                                  (6)

These prove every assertion in (C), including the actual polar data.
For H>1 the quotient resolution is one (-H)-curve and the missing axis
is its endpoint curvette. Its determinant and complementary minor are H
and 1. The cyclic character 1=-e mod H matches the cap sign. No actual
global source collar or transported exterior meridian has been constructed.

At lambda=0 the normalized degree DOWNSTAIRS becomes two and the reduced
image becomes (z^2,z^7). Its retained degree is then 56H-2(18H-1)=20H+2,
not 38H+1. Keeping the degree-one label after this specialization would
be false. The full CP local theorem allows the changed f0, but its global
degree-one-source consumer cannot silently keep that specialization.

### 5.1 Numerical genus room is not the missing source bridge

For the fixed branch x=z^4, y=z^14+lambda z^19, put w=y^2-x^7. Its leading
order is 33, with nonzero coefficient 2lambda. The image ring
O_B=C[[z^4,z^14+lambda*z^19]] is free of rank four over C[[x]], and
1,y,w,yw are a triangular change of its usual basis 1,y,y^2,y^3. Their valuations 0,14,33,47 have distinct residues
modulo four. Therefore no cross-basis leading cancellation is possible;
the value semigroup is <4,14,33>, with these Apery representatives.
Its conductor is 47-4+1=44 and its delta invariant is 22.

The coprime NOMINAL infinity degrees (7,11) have L=18 and finite rational
curve delta budget (7-1)(11-1)/2=30. The numerical budget thus leaves eight,
rather than forbidding all finite collisions. This check does not produce a
polynomial curve of those degrees, a finite cover of its complete complement,
its actual retained labels, or the source gluing. It only prevents those
weaker numerical conditions from being mistaken for a universal local bound.

## 6. One explicit algebraic seed, beyond the existence theorem

For H=1 choose r=sqrt(17) and a nonzero b satisfying

    b^2=(-29600+17600r)/6859,
    c=(-279-400r)/1444,
    p(z)=z^4+z^2+bz+c.

Let q be the polynomial part at infinity of p^(7/2), and let R be the
polynomial part of p^(19/4). These are exact polynomials over the specified
number field, not numerical approximations. The Laurent coefficients of
p^(7/2) at z^-1 and z^-2 vanish. Direct reduction by r^2=17 and the displayed
b^2 relation gives

    2p q'-7p' q = b(73308760000-41603590000r)/893871739 != 0.

This proves p and q squarefree and coprime, and gives the required seed
J(P,Q0)=2W s^16. The same exact calculation shows

    deg(4p R'-19p' R)<=2,

so the lifted map has J=s^16 times a unit and critical image (t^4,t^14+t^19),
local degree 56, index 17 and polar loss nine. For general H the proof in
sections 1--5, not this single exact seed, gives existence.

## 7. Logical disposition and source boundary

REFUTED: a bound on H at fixed target branch and fixed L obtained solely
from the actual cyclic pair, the local finite map, its endpoint determinant,
and the scalar canonical cap equation. Both (4) and (6) give all-H controls.
The second also passes the stated numerical finite-genus room test.

VALID REPAIR: Theorem CP bounds H by ACTUAL kappa and actual cap order. It
is consistent with these controls, since kappa grows. Theorem BT uniformly
bounds all tails and the original degree when those losses are bounded,
without any normal-form or one-Puiseux restriction.

OPEN SOURCE IMPLICATION: exclude/control the growing-loss regime using the
same global finite normalization, complete curve/complement kernel, actual
retained/missing records and actual gluing. No numerical choice of Euler
counts, no plane filling of the local lens space and no nominal infinity
pair may replace that source data. These controls do not satisfy the complete
Keller-source hypotheses and do not refute a genuine full-source theorem.

All new finite-germ/lift compositions here remain AUTHOR-PROOF pending fresh
review. The classical polynomial existence import is primary-checked, but
its application and the new lift still require independent reconstruction.
No authoritative graph promotion, general JC2 proof or inverse identities
are claimed. Historical novelty of the finite-germ packaging is UNRESOLVED.
