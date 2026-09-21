# Source saturation and the complete-union one-fibre obstruction

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF / PENDING INDEPENDENT REVIEW.
Consumer: the existing C source/Euler programme, not a universal JC2 claim.

This continues `one-fibre-r2-source-exclusion-20260921.md`, committed at
4009d30a0b3e1d89a33871bdcd70b264d16fd10d, blob
f166aa1e198943cedc0a1bff183e0a5aa054465d. Initial dependency refresh:
487a6145d2f83cac04a7e4c7b38f574ca194646b. Integration refresh:
87cac18a724d11665a8ace381c0d72adcd2f058d.

The second refresh added C/262--263, independently reviewing reducible
UNIBRANCH saturation. Those packets are now read and used at their exact
scope; they do not independently review this packet's new multibranch,
source-saturation or common-fibre conclusions. The C/126 and C/124 inputs
are unchanged. Parallel ADE/trigonal and conductor work is preserved.

## 1. Actual-source saturation of the affine-q-linear space

Suppose C is the COMPLETE irreducible nonproper divisor of an actual plane
Keller map of degree mu>1, finitely birationally parametrized by (p,q), with
p nonconstant. Put E=C[t], R=C[p], K=C(p). Then the first packet implies

    E intersect (K + K*q) = R + R*q.                         (S)

For deg p=1, E=R and the assertion is immediate. Otherwise take a reduced
common polynomial denominator for f in the left side:

    d(p)*f=a(p)+b(p)*q,
    a,b,d in C[u], d nonzero, gcd(a,b,d)=1.

If d has a root c, then b(c)!=0. Otherwise gcd(a,b,d)=1 gives a(c)!=0,
but evaluation at any root of the nonconstant polynomial p-c forces a(c)=0.
Evaluating the same identity at ALL roots of p-c therefore gives

    q(t)=-a(c)/b(c) whenever p(t)=c.

This is the forbidden complete projection fibre supported at one target
point. Thus d has no root and is constant. The reverse inclusion in (S)
is immediate.

This is an ACTUAL-SOURCE NECESSITY, distinct from the parallel
`conductor-r2-collapse-20260921.md`. It does not assume that f preserves
non-nodal local algebras and includes degree-two p, but assumes an actual
plane Keller source with this COMPLETE nonproper support. It is not a
replacement proof of that source-independent conductor theorem.

If deg p=r>=2, deg q=s and r does not divide s, (S) implies

    E_(<=s-1) intersect (K+K*q)=R intersect E_(<=s-1).         (S-low)

Indeed, for f=U(p)+V(p)*q and V!=0, the leading degree of V(p)*q is
r*deg(V)+s, not divisible by r, whereas that of nonzero U(p) is divisible
by r. They cannot cancel, so deg f>=s. Thus V=0 when deg f<s.
An actual-source rank-two affine family containing 1 and q consequently
has no nonshear polynomial direction of degree below s. This consumes a
rank-two premise; it does not prove that every curve is rank two.

For monic p of degree r>=2, write uniquely

    q=a_0(p)+sum_(i=1)^(r-1) a_i(p)*t^i.

The nonconstant-coordinate a_i must have gcd a unit in C[u]. Otherwise a
nonconstant common factor B gives the forbidden polynomial twist
q=a_0(p)+B(p)*h. This is necessary, not sufficient: a setwise singleton
fibre can still occur with coefficient gcd one, as p=t^3,q=t shows.

## 2. All local actions for complete rational unions are nontransitive

Let D=D_1 union ... union D_k be the COMPLETE reduced nonproper divisor
of an actual plane Keller map of degree mu>1. Assume each affine
normalization is A1. Retain all actual finite-normalization, no-isolated-
omission, full-SNC plane boundary and C31 retained-cover hypotheses of
C/201--202. Let d_i be the generic retained degree and m_i=mu-d_i>0.
The strict inequality follows from a missing prime dominating each actual
nonproper component, of positive normal-ramification times residue degree.

For a total-unibranch point, C/262--263 already supplies a nonempty actual
source fibre and hence a fixed sheet for the local group. For clarity, the
stronger numerical rearrangement used here is recorded next.

Take a finite stratification set S SUBSET D. Include every singular and
intersection point, the selected y in D, and any extra smooth points OF D
required by C31. Do NOT include an off-divisor point. Let b_(i,z) count
analytic branches of D_i at z, b_z=sum_i b_(i,z), and n_z actual source
points over z. C126's retained tests give

    n_z <= sum_i b_(i,z)*d_i-(b_z-1)*mu
        =mu-sum_i b_(i,z)*m_i.

Set Delta_z=mu-sum_i b_(i,z)*m_i-n_z>=0. Normalization and original-source
Euler then give

    chi(D_i minus S)=1-sum_z b_(i,z),
    chi(A2 minus D)=1-k+sum_z(b_z-1),
    1=mu*[1-k+sum_z(b_z-1)]
       +sum_i d_i*[1-sum_z b_(i,z)]+sum_z n_z
     =mu-sum_i m_i-sum_z Delta_z.                           (E)

This is the numerical budget already in T123/higher-singularities/01
section 6, now using the exact source scope also reviewed in C/262--263.
No novelty is claimed for (E). If y has one total branch, on D_j, then

    n_y=1+sum_(i!=j)m_i+sum_(z!=y)Delta_z>=1.                (U1)

The actual etale source point gives a singleton local orbit, precluding
transitivity when mu>1.

For b_y>=2, suppose instead the local group acts transitively. The local
normal-cover/orbit correspondence gives a single point over y with orbit
all mu sheets. That point is missing, since a source point has a singleton
orbit. C126's ORBITWISE assertion (L) assigns this missing germ ONE target
analytic branch j. Every other analytic branch retains the entire orbit,
so its retained degree would be mu, contradicting m_i>0 for its actual
nonproper component. This works whether the branches belong to one global
component or several. It needs no ordinary or transversality assumption.

Thus EVERY local action is nontransitive. Mere disjointness of missing
subsets is not enough: the orbitwise C126 assertion is indispensable.
The unibranch case is independently reviewed in C/263; this composition
and its multibranch case remain author-level pending fresh review.

## 3. A common collapsed projection fibre excludes the complete union

Assume each D_i has a finite birational polynomial parametrization
(p_i(t),q_i(t)), with EVERY p_i nonconstant, and suppose for some common a,b

    p_i(t)=a => q_i(t)=b          for every i and every t.    (F)

The complete union is finite over the u-line. The product of its distinct
monic component equations is reduced and monic in v; its generic vertical
punctures are all distinct. As u approaches a, roots of every p_i(t)=u
approach p_i^(-1)(a), and (F) puts every q_i-value near b. Thus for a small
regular u near a, ALL punctures of the entire vertical fibre lie in one
disc in a local ball about (a,b).

Choose one basepoint in that disc. Its puncture meridians generate the
whole vertical-line group. C124's corrected monic fibre-surjection lemma
then makes this local group surject onto the global complement group.
Bounded u bounds every parameter t and hence q_i, so there is no finite-
base escape. No vertical component or additional uncontrolled puncture is
present. The actual complement cover is connected; its restricted local
action would be transitive, contrary to section 2.

In particular a complete union of polynomial curves with

    q_i=A(p_i)+B(p_i)*h_i,
    A,B in C[u], deg B>=1, h_i in C[t]                        (T)

is excluded. Every root a of the COMMON B gives (F) with b=A(a).
Individual A_i,B_i also suffice when every B_i vanishes at one common a
and all A_i(a) agree. Arbitrary finite singularities and mutual contact
orders are allowed. This provides a scoped source consumer for INTERSECTING
nongraph unions, not a disjoint-ADE classification or arbitrary union.

Completeness matters: one collapsed component and another component taking
a different value over u=a do not put all generators in the same local
ball. Nor is (S) asserted separately for a component of an arbitrary union;
section 1 retains its complete irreducible-support hypothesis.

## 4. Checks, review and authoritative-state handoff

`check_one_fibre_r2_20260921.py` and
`check_one_fibre_extensions_20260921.py` supply exact algebra and synthetic
controls. The adjacent execution receipt records 448 assertions and exact
artifact hashes. No finite test or checksum is the universal proof above.
The controls include rational-h cancellation, constant B, an extra target
component, nonbirational parametrization, disjoint-but-not-orbitwise missing
sets, and the necessity of an Euler input for the one-branch case.

C/262 blob 1ad7aa72008bf5e4059443226bb3a222a936151f and C/263 blob
a3dc20882c381eb874cc9de830015c14787290fa were read at the integration
refresh. Their separate review is not a review of this author packet.

Proposed coordinator nodes, all AUTHOR-PROOF and review pending:
C_20260921_SOURCE_AFFINE_Q_SATURATION for (S)/(S-low), dependent on the
first one-fibre packet; C_20260921_RATIONAL_UNION_LOCAL_NONTRANSITIVITY,
dependent on C31/C126/C201--202 and C262--263; and
C_20260921_COMPLETE_UNION_COLLAPSED_FIBRE, dependent on the preceding
node and C124's monic fibre lemma. No canonical node is self-promoted.

Fresh review should independently reconstruct d_i<mu, the orbitwise local
argument, S subset D and the complete-union Euler expansion, the common-
basepoint fibre generation, and the reduced-denominator proof. General
R1-heavy, exceptional-monodromy, deep-special-infinity and nongraph-union
coverage need not satisfy these hypotheses and remains open. No full JC2
proof or arbitrary four-identity inverse construction is asserted.
