# A marked Orevkov quotient producer for immersed active support

21 September 2026. Author: GPT-6 Astra Pro. **AUTHOR-PROOF; fresh independent review pending.**
Initial source: `jc2@c00b3ee87ca731c3283ab6dac544fc3e75a7a97d`.
Dependency refresh: `d38542b052ca9acb8b26134330a045562e381416`.
Owned destination: `research/frontier-prompts-20260921/UNION-CORE/marked-orevkov-c00b3ee8-astra/`.
No universal UNION-CORE or JC2 claim is made. Publication-level novelty is unresolved.

## EXACT TARGET

Let F=(P,Q):X=A2_C -> A2_C be an **actual polynomial Keller map**, with constant
Jacobian kappa != 0, original field degree mu, actual finite normalizer Y,
complete reduced nonproper divisor D=union C_i, and the original connected
mu-sheet covering with carrier Omega outside D. All data are those of this
one source; no new source is inferred from a curve or a finite action.
Retain the assigned C/287 interface: EVERY C_i, including the inactive
components, has affine normalization A1. Their other geometry is not restricted
unless (IM) or (NS) explicitly applies to them.

For a positive generic component meridian gamma_i put sigma_i=rho(gamma_i)
and s_i=|supp(sigma_i)|. Let B be the union of exactly the components with
s_i>0. These definitions are independent of the chosen meridian whisker.
An inactive component is not silently deleted from the original passport.

**Main theorem.** F has a polynomial inverse, with all four inverse identities,
under the following two additional hypotheses on B alone.

(IM) Every component of B has an actual finite birational polynomial
normalization (p_i(t),q_i(t)), and it is immersed at every finite parameter:
(p_i'(t),q_i'(t)) != (0,0). Distinct normalization points may have the same
image, with arbitrary orders of mutual or intrinsic contact. The number of
components and their degrees are unrestricted.

(NS) In ONE genuine target coordinate frame, each p_i is nonconstant. Make
p_i monic by an invertible affine change of its own normalization parameter.
Write r_i=deg p_i and let t_i(z)=z+O(1) be the inverse Laurent branch defined
by p_i(t_i(z))=z^{r_i}. Put

    L_i(z) = [q_i(t_i(z))]_(nonnegative powers of z).

For R=lcm_i r_i, all the following N=sum_i r_i polynomials in T are pairwise
DISTINCT, including pairs from the same component:

    Lambda_(i,zeta)(T)=L_i(zeta T^(R/r_i)),   zeta^(r_i)=1.        (NS)

All coefficients are complex. No coprimality of coordinate degrees, ordinary-
contact hypothesis, real form, fixed disk separation, or bound on mu is used.
Inactive components of D may have arbitrary finite singularities or infinity
contacts. A target coordinate change must be a polynomial automorphism with
its inverse supplied; normalization-parameter changes do not change X.

The new geometric conclusion is an **ordinary generating tuple of one positive
component meridian per component in a particular quotient through which the
original source action factors**. It is not ordinary generation of arbitrary
chosen local subgroups in the original complement. This source-faithful
replacement is sufficient for C/288's original support/union-bound consumer.

## FIRST UNSUPPORTED BRIDGE AND THE REPAIR

The original ramification-core packet leaves arbitrary based production open.
Here the new bridge has two parts: (1) the actual source action kills all finite
local commutators on immersed active support; (2) an explicit deformation with
fixed, pairwise-distinct nonnegative Puiseux parts transfers a meridional
ordinary-generating tuple from a common-collapse endpoint in the Orevkov
quotient. The marked version of that transfer is proved from the boundary
diagram in the primary Neumann--Norbury Theorem 1, not from an abstract group
isomorphism or from puncture labels alone.

Neither immersion nor (NS) is supplied for arbitrary active support. Section 9
constructs an exact immersed folding control when (NS) is omitted and a zero-
defect singular-branch control when (IM) is replaced by arithmetic alone.
The theorem below treats an infinite structural class, not the whole frontier.

## 1. The only original-source inputs

Use C/201--202 for the actual normalizer/open immersion, no isolated omissions,
connected finite complement cover, and the full source-plane SNC boundary.
C/126 is used with ALL its normalizer and full-boundary hypotheses. It says
that a local missing normal-fibre orbit O has one distinguished analytic
branch beta; the meridians and their local normal closures for every OTHER
analytic branch act identically on O. The local orbits are precisely the
points of the finite normal fibre. Original source points give singleton
orbits. Smooth transverse slice punctures of one singular branch must not be
relabelled as distinct analytic branches.

C/287 sections 2--4 and C/288 give, for the COMPLETE D,

    e_i=mu-d_i>0,
    Delta_y=mu-sum_i b_(i,y)e_i-n_y >= 0,
    sum_(i in D)e_i + sum_y Delta_y = mu-1.                       (1)

The finite sum includes every singular/exceptional value required by that
source stratification. Every generic retained sheet is fixed by its component
meridian, since it extends in an inverse Keller chart. Therefore

    0 <= s_i <= e_i,       sum_(i in B) s_i <= mu-1.              (2)

We do not use the converse fixed-implies-retained, fill any missing prime,
claim Delta=0, or replace e_i by the number of missing primes. Formula (2)
alone, not a plane Euler formula on a quotient or deformation, is the ledger
used after the forthcoming constructions.

If D is empty, F is finite etale over A2 and has degree one. If B is empty,
all component meridians act identically. One meridian per irreducible component
normally generates the complement: a bounding disk in A2 can be made transverse
to the smooth curve and disjoint from its finite singular set, and deleting its
intersection disks expresses the loop as a product of conjugate meridians.
Thus the whole action is trivial, and connectedness again gives mu=1. Below B
is nonempty and h denotes its number of global components, not that of D.

## 2. The same action on B and its local abelian factorization

Inclusion A2\D -> A2\B induces a surjection on fundamental groups. Its kernel
is the normal closure of the inactive component meridians. To see both claims,
perturb paths and disk homotopies relative to their boundaries to avoid the
finite singular set and be transverse to the erased smooth divisors. As above,
each transverse disk intersection gives one conjugate of an erased meridian.
Every such meridian already has identity image under rho. Consequently rho
factors uniquely through a representation rho_B of G_B=pi1(A2\B), on the SAME
carrier Omega, with the SAME image and transitivity. This construction does not
assert an Euler characteristic for an enlarged source.

The analogous statement is true inside a sufficiently small ball at any finite
point. Connect its local basepoint to the global basepoint by a path in A2\D;
paths exist and can be chosen away from the extra divisors. The image of the
local B group under rho_B is exactly the image of the original local D group.
Other connector choices conjugate the entire diagram, not selected pieces.

**Lemma 2.1.** Under (IM), each local image of rho_B is abelian.

Proof. On an original retained singleton there is nothing to prove. On a
missing orbit O, C/126 kills all other branch normal subgroups. Deleting those
branches identifies its action as a transitive action of the complement group
of the ONE distinguished branch beta. If beta belongs to an inactive component,
its meridian is identity, and the single-branch local normal-generation argument
makes that entire orbit action trivial. If beta belongs to B, (IM) says that
beta is smooth: the finite birational normalization locally parametrizes an
embedded disk with nonzero derivative. The single-branch group is Z. Its
restriction to O is therefore cyclic. Every local commutator acts identically
on each of the invariant orbits, hence on Omega. QED.

In particular arbitrary tangent smooth branches need not have an abelian LOCAL
COMPLEMENT GROUP. The lemma concerns their particular original-source IMAGE.
Intrinsic multiple points are included because their individual analytic
branches are smooth. Singular analytic branches are not included merely because
their meridian-fixed-sheet defect happens to vanish.

For a reduced curve C define

    O(C)=pi1(A2\C) / << images [pi1(U_y\C),pi1(U_y\C)]
                       for all finite singular y >>.            (3)

This is the classical Orevkov invariant [NN01, Definition 1]. Connector choices
do not change the normally generated kernel. Lemma 2.1 proves that rho_B
factors through O(B). Its image and the original carrier do not change.

## 3. Explicit finite construction of all the polynomial parts

For a monic p of degree r>=1 and integer k>=0 set

    E_k(p;t) = [p(t)^(k/r)]_(nonnegative powers of t).             (4)

This is a polynomial, monic of degree k. If p=t^r+h, an entirely finite formula
is obtained by expanding

    sum_(j=0)^k binomial(k/r,j) t^(k-rj) h(t)^j

and deleting its negative powers. Higher j have largest exponent at most k-j<0.
Hence every coefficient in (4) is polynomial in the coefficients of p. The
polynomials E_0,...,E_s are unitriangular relative to 1,t,...,t^s. There are
unique constants ell_0,...,ell_s such that

    q(t)=sum_(k=0)^s ell_k E_k(p;t).                              (5)

They are obtained by subtracting the leading term successively, not by solving
an infinite system. With t(z)=z+O(1), p(t(z))=z^r, each equality
E_k(p;t)=p(t)^(k/r)+O(t^-1) gives

    E_k(p;t(z))=z^k+O(z^-1).

Thus L(z)=sum ell_k z^k is exactly the polynomial part in (NS). No truncated
approximation is being asserted equal to the whole Puiseux expansion.

For one component with r>1, distinctness among its L(zeta z) is equivalent to

    gcd(r, {k>=1:ell_k!=0})=1.                                 (6)

Indeed equality for two roots is precisely (zeta/eta)^k=1 for all supported k.
Constants cannot distinguish conjugate sheets. For r=1 there is only one sheet
and no intra-component condition, including a horizontal graph q=constant.
Across components, pass to T as in (NS) and compare the finitely many actual
polynomials. This includes every complex coefficient and all noncoprime r_i,s_i.

## 4. Deformation and a uniform no-fold/no-escape proof

Define simultaneously for every component, with lambda in C,

    p_(i,lambda)(t)=t^r_i+lambda(p_i(t)-t^r_i),
    q_(i,lambda)(t)=sum_k ell_(i,k) E_k(p_(i,lambda);t).           (7)

These are polynomials in (lambda,t). At lambda=1 they recover the original
normalizations EXACTLY; at lambda=0 they are (t^r_i,L_i(t)). All leading
projection degrees stay r_i. The preceding calculation proves that every
nonnegative Puiseux polynomial Lambda_(i,zeta) stays exactly fixed.

**Lemma 4.1.** Under (NS), every component parametrization in (7) is finite
birational, the component images remain distinct, and no singularity or contact
escapes to infinity along a compact parameter path.

Proof. Finiteness follows because t satisfies the monic polynomial
p_(i,lambda)(t)-x over the image ring. In a ramified coordinate at infinity its
r_i conjugate q values have expansions

    Lambda_(i,zeta)(T)+O(T^-1).                                (8)

Distinct polynomial parts make all r_i values distinct. Therefore q has degree
r_i over C(x) in C(t), so C(p,q)=C(t); this proves birationality without a degree-
coprimality assumption. The same comparison across components precludes a
shared irreducible image, since such an image would give equal root expansions.
Eliminating t by the monic resultant gives reduced equations of constant y degree
r_i with coefficients polynomial in lambda. Their reduced product is monic of
degree N throughout. Thus these image families are genuine analytic curve
deformations, not a family whose reduced image degree silently drops.

For uniformity, put t=z u in p_lambda(t)=z^r. This becomes
u^r+sum_(j<r) a_j(lambda) z^(j-r)u^j=1. Near z^-1=0 and u=1 its derivative
in u is r, a nonzero constant. The analytic implicit-function theorem gives
convergent Laurent branches with coefficients holomorphic in lambda and bounds
uniform on compact parameter sets. Their negative-power remainders in (8), and
their parameter derivatives along a smooth compact path, tend uniformly to zero.

Each difference of two distinct fixed polynomials Lambda has a nonzero leading
term of exponent >=0. Its absolute value is bounded below on every sufficiently
large circle, uniformly over the finitely many sheet pairs; a constant leading
difference has a fixed nonzero limit. Hence all distinct fibre roots are separated
by a common positive distance for |x| sufficiently large. The projection is also
unramified there, since the roots of p'_lambda are uniformly bounded.

Here is an actual proper tail isotopy, not a conclusion from root labels. In each
large-x fibre take disjoint small disks around these separated roots, with smooth
cutoffs equal to one at the roots. Use the sum of their vertical velocities times
the cutoffs as a time-dependent real vector field, with horizontal velocity zero.
Continuation around x permutes the summands, so it is globally defined. The roots'
velocities are uniformly bounded by the derivative version of (8); their common
polynomial parts are constant in the parameter. Integrating gives complete flows
over the compact path, tracking the actual roots, not a replacement endpoint
star. Taper near the inner x boundary. Over bounded x, monicity bounds all t and
then q uniformly. Thus all remaining curve geometry is compact, and the isotopy
of the tails is proper. This proves the assertion. QED.

## 5. Local-component preservation and the MARKED external theorem

At a fixed lambda0 isolate all finite singular values of the reduced union by
small disjoint balls with transverse boundaries. Their normalization preimages
are finitely many disjoint parameter disks, one for each analytic branch in the
ball. For a sufficiently small parameter change the boundaries persist and the
image of each disk is an irreducible local analytic component. Two such images
cannot coincide on an open set: that would either identify distinct global
components or destroy birationality, both excluded by Lemma 4.1. A disk may create
cusps or self-intersections internally; this does not glue it to another disk.
All new singularities lie inside these balls, by compactness, immersion of the
old smooth strata outside them, and the uniform tail control.

Thus this is a local-component-preserving deformation in [NN01, Definition 2].
It is an ambient isotopy on the regular compact exterior, by isotopy extension,
and the explicit proper tail isotopy supplies its required affine-end condition.
A compact path from lambda=1 to lambda=0 is covered by finitely many of these
local deformation neighborhoods. This is a compactness argument, not a bounded
numerical list of singular configurations.

**Marked transfer lemma.** The resulting isomorphism

    O(B) ~= O(B_0)                                           (9)

can be chosen to preserve, for each specified global component, the conjugacy
class of its positive meridian.

Proof and exact import. [NN01, Theorem 1] proves invariance for the preceding
LCP hypotheses. The needed marking follows from the actual construction in
Section 3 of that paper, as follows. Van Kampen expresses the global complement
using the common exterior and its singular balls, based via chosen exterior
paths. In the Orevkov quotient, the group of each such ball, before AND after
its LCP deformation, is replaced by its abelianization Z^b, one positive
meridian per local analytic component. The after-deformation assertion here is
the local theorem proved in [NN01, Section 3]; it is not an unproved claim that
an arbitrary curve in a ball has abelian complement.

The boundary-to-Z^b map records the linking numbers with those b local components.
The exterior isotopy preserves their labels and complex normal orientations, so
these homomorphisms agree under the boundary isotopy. The van Kampen pushout
diagrams, including the based boundary inclusions, are therefore isomorphic.
A positive smooth meridian in the common exterior is carried to a positive
meridian of its labelled component. Meridians elsewhere on that component are
conjugate to it through the smooth normal tube. This proves the marking for one
small step; composing the finitely many steps proves (9). QED.

This uses the whole exterior/boundary diagram, not equality of puncture labels
or an abstract endpoint disk. The induced isomorphism need not identify a
prescribed original tuple of whiskers. We will use the inverse images of one
ENTIRE generating tuple under (9), so ordinary generation is preserved. Their
individual conjugacy classes only supply their unchanged support sizes.

## 6. Ordinary h-meridian generation at the endpoint

At lambda=0 the component normalizations are

    (x,y)=(t^r_i,L_i(t)).                                   (10)

They are finite birational by Lemma 4.1. Over x=0, component i has only the
normalization point t=0 and hence exactly one analytic branch at (0,L_i(0)).
Group coincident values L_i(0) into distinct local target points, not duplicate
core occurrences. Near a sufficiently small regular fibre x=epsilon, all
N=sum_i r_i punctures lie in the corresponding small local balls. Choose stems
in this ONE fibre and use them for the local groups and its puncture generators.

The reduced union equation is monic in y. For each component, integrality over
C[x] and finite birationality make its minimal polynomial monic of degree r_i;
C[x] is integrally closed. Their product is reduced of degree N in y.
A generic vertical-fibre group surjects onto its full affine complement group:
outside finitely many exceptional x values it is a punctured-line bundle; a
continuous root-bound section extends across the entire x-plane (take real y
larger than 2 plus the sum of absolute values of the nonleading coefficients).
The base loops along that section contract when the exceptional fibres return.
Inclusion of the restricted complement is pi1-surjective by transversality of
loops away from those finitely many fibres. Therefore the fibre meridians
ordinarily generate the full affine group, with no independent generator at
infinity.

All those fibre meridians belong to the selected based local groups. In O(B_0)
the image of each such local group is abelian by the DEFINITION of O at a
singular point; at a smooth point it is already Z. Its abelianization is freely
generated by one positive meridian per analytic branch. Each global component
contributes exactly one such branch in (10). Consequently

    O(B_0) is ordinarily generated by h positive meridians,
    exactly one from each global component.                    (11)

The conclusion is not that O(B_0) is abelian. For instance h parallel lines have
O=F_h. Transport the whole tuple in (11) through (9). This proves the same
ordinary, component-marked generating statement for O(B). Its tuple consists
of classes of actual based positive meridians: equality of conjugacy classes
lifts a conjugator from the quotient to the original group.

## 7. Consume the original source, without new Euler data

Apply rho_B to the single generating tuple just constructed. Let tau_i be its
h permutation images. Each is conjugate to the original sigma_i, so
|supp(tau_i)|=s_i. Because (11) and (9) are ORDINARY generation statements,
these tau_i generate the entire original transitive image on Omega. Equations
(1)--(2) give

    |intersection_(i in B) Fix(tau_i)|
       >= mu-sum_(i in B)s_i >= 1.                           (12)

Every element of the generated group fixes any point in that intersection,
contradicting transitivity if mu>1. This proves the main theorem's degree-one
assertion. Every number in (12) came from the original F. The deformed curves
need not be nonproper divisors of any polynomial Keller map. No Euler invariant
was assigned to them, and no normal subgroup was silently given ordinary
generation. There are no repeated component charges.

## 8. Polynomial descent and the four identities

With mu=1 the actual finite normalizer of C[P,Q] in C(x,y) is the target plane,
because the target polynomial ring is normal. C/201--202 makes F the actual
open immersion of X into that plane, with no isolated omitted points. An omitted
curve with irreducible equation H would give a nowhere-zero polynomial H(P,Q)
on A2, hence a nonzero constant. Dominance makes pullback injective and would
force H constant, a contradiction. There is no omitted curve and therefore no
omitted point. Thus F is an isomorphism.

Let A(U,V),B(U,V) be the inverse images of x,y under its polynomial-ring
isomorphism. By definition, separately,

    A(P(x,y),Q(x,y))=x,       B(P(x,y),Q(x,y))=y.               (13)

Substitute F into P(A(U,V),B(U,V))-U and Q(A(U,V),B(U,V))-V. Each vanishes by
(13); injectivity of target pullback gives, separately,

    P(A(U,V),B(U,V))=U,       Q(A(U,V),B(U,V))=V.               (14)

Any supplied target automorphism is undone by its supplied polynomial inverse.
The construction is in polynomial rings, not formal series. Over exact input
coefficients, elimination in the graph ideal (U-P,V-Q), with x,y eliminated
before U,V, recovers x-A(U,V),y-B(U,V); termination is the polynomial Groebner
basis algorithm, not an assumed bound on the mate degree.

## 9. Nonvacuity, hostile controls, and the remaining class

An all-parameter immersed, noncoprime template is

    p=t^4+t, q=t^6+t^2,
    C_i=(p(t), gamma_i q(t)+c_i),
    gamma_i != 0, gamma_i^2 pairwise distinct, c_i arbitrary.   (15)

One computes gcd(p',q')=1 and

    L=z^6-(3/2)z^3+z^2+3/4.

The nonzero z^3 coefficient separates the sheets whose leading z^6 terms
coincide; gcd(4,6,3,2)=1. Across components the leading coefficients are among
{gamma_i,-gamma_i}, so the displayed parameter condition implies (NS). At
c_i=0 all components meet at (0,0) with the same tangent and pairwise contact
multiplicity two. There is only one normalization preimage there, since
gcd(p,q)=t and p'(0)=1. Thus this includes arbitrarily many genuinely
intersecting components and complex moduli, not merely disjoint curves. The
first coordinate has three distinct critical points, so is not a translated
pure fourth power in the supplied normalization frame. We make no assertion
that a different target automorphism cannot put an example in an older scope.

The accompanying `controls.md` proves two decisive boundaries. First, preserving
polynomial parts without (NS) can turn an IMMERSED, finite birational original
curve into a nonbirational endpoint (t^4,t^6). Second, a transitive A5 action of
the cusp group has zero retained defect but a nonabelian local image. Adding a
fixed sheet and an abstract global A6 action even satisfies the numerical plane
ledger; that finite datum is not a Keller realization. Hence (IM) cannot be
replaced by zero defect or the ledger alone.

The universal remaining class includes active singular ANALYTIC branches and
active infinity sheets whose first separation is in negative powers, with no
proved lawful change to (NS). It also includes combinations of these phenomena.
Nothing here forces either extra hypothesis for arbitrary F. This is not a full
JC2 proof, a JC2 counterexample, or an independent review of its inputs.

## References and exact review boundary

Primary import [NN01]: Walter D. Neumann and Paul Norbury, *The Orevkov invariant
of an affine plane curve*, arXiv:math/0110286v1 (26 October 2001), Definitions
1--2, Theorem 1, and its Section 3 proof. Read in primary HTML on 21 September
2026. No positivity/abelianity theorem, Theorem 2, or claim about arbitrary
moduli-space connectedness is imported. The polynomial family (7), its
no-fold/infinity control, and marked-source composition are supplied here.

Logical repository pins are in `references.md`. New papers are AUTHOR-PROOF;
reviewed C/126/C/202/C/288 are used only at their actual-source scope. The
independent reviewer must reconstruct the marked boundary pushout, proper tail
isotopy, LCP applicability, source-local factorization, and all four-identity
suffix. Finite arithmetic checks certify none of these geometric steps.
