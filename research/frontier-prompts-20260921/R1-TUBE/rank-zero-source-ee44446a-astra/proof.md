# A Stein-trace obstruction for the actual smooth one-prime cap

21 September 2026. Astra author packet. **AUTHOR-PROOF; fresh independent
reconstruction required.** No authoritative mathematical status is changed.
Initial task pin: `ee44446a240ee30c72ee5150158241d229c6e6a0`. Inputs were
rechecked on local and remote main
`8b4e104bf3ed96a57f30479b6194e21bf9383a4f` before this packet was written.

## 0. Claim, source and exact dependency boundary

Use the ORIGINAL polynomial Keller pair and its finite normalization:

    R=C[P,Q] inside S=C[x,y],  K=Frac(R),  L=Frac(S),
    mu=[L:K]>1,  A=integral closure of R in L,
    X=Spec S --open immersion--> Y=Spec A --finite pi--> Spec R.

Assume (H1)--(H2) of the independently reviewed rank-one packet, WITH its
explicit actual C/201--202, C/126 and marked-cap interfaces:

* the COMPLETE reduced nonproper divisor C is irreducible and has a finite
  birational polynomial normalization of monic coprime degrees 2<=r<s;
* Y is smooth and Y minus X is one reduced M=A1, with no isolated omissions;
* M maps with residue degree one to C and has normal index e;
* the actual common compactification and marked normal disk cap are those
  in `slack-one-445e31a3-astra/03-marked-collar-repair.md`, with the
  retained-deck replacement of SP4 independently checked in the rank-one
  packet. All finite branches and retained fillings stay present.

There is NO rank assumption at finite points of M. In particular rank-zero
points are allowed throughout the argument.

**Theorem S (author candidate).** These source/cap hypotheses are
incompatible. Thus the rank-zero residual of this exact smooth one-prime,
residue-one, coprime sector is excluded, conditional on the inherited
actual-source/cap theorems and on the new source-to-trace proof below.

The new information is four-dimensional. The actual affine Y is Stein,
and the actual disk M capped off at infinity determines both a smooth knot
trace and the Chern number of its inherited complex structure. An abstract
Seifert filling, a numerical passport or a finite local normalizer supplies
neither object.

The imported rank-free end conclusion is only §§1, 4 and the degree-free
corollary in §5 of
`rank-one-normalizer-2d525063-astra/proof.md`, as scoped by its
`review-rank-zero-20260921/followup.md`. It supplies coprime A,B>=2 and

    a=1,  e=2AB-A-B-1,  E_fill=-1/(AB),
    mu/(rs)=1-1/(AB),  lambda=m_M-h.                 (0.1)

Here h is the positive one-turn lifted Seifert fibre, m_M is the positive
normal meridian of M, and lambda is the actual source cap meridian. The
filled, oriented source boundary is S3 with precisely two genuine
exceptional fibres of orders A,B. The two placements of these cone orders
over r,s are immaterial below. No rank-one genus estimate or local
rank-zero normal form is used.

The source transfer to be audited is

    actual (X subset Y, M, pi)
      -> common complex compactification and the actual disk bundle
      -> compact smooth knot trace with the inherited c1
      -> Stein-trace inequality.

Each arrow is described below. The entire question is specific to complex
surfaces and a real four-ball; it is not a dimension-free coframe argument.

## 1. The actual disk gives a smooth knot trace

Let V be the common smooth projective compactification in the marked-cap
proof, B=V minus Y, and Mbar the closure of M. Thus Mbar=P1 meets B
transversely once, B union Mbar is the full SNC boundary of the ORIGINAL
X=A2, and all modifications used in comparing with P2_source occur outside
X. Let N_B be a sufficiently small rounded plumbing neighborhood of B.
Set

    W_Y = V minus int(N_B),
    Delta = Mbar intersect W_Y.

Delta is a properly embedded complex disk. Choose its normal disk bundle
N_Delta agreeing with the exact marked corner of the cap proof. Up to
rounding corners,

    W_X = W_Y minus int(N_Delta)
        = V minus int(N_(B union Mbar)).              (1.1)

The full normal neighborhood is used in (1.1). In particular finite
retained-curve intersections with Delta do not become deleted punctures.

**Lemma 1.1 (the compact core is B4).** W_X is orientation-preservingly
diffeomorphic to the standard closed four-ball.

Proof. Resolve the identity on X to a common smooth completion of V and
P2_source. The two proper birational morphisms factor into point blowups
supported in their full boundary divisors. For a point blowup on a boundary
divisor, choose a small neighborhood of the full total transform inside
the inverse image of a regular neighborhood downstairs. Its complement
is diffeomorphic to the downstairs complement: the blowup is an actual
diffeomorphism away from that boundary neighborhood. The same assertion
holds for a blowup at a crossing, retaining both strict transforms and the
exceptional curve. Regular neighborhoods of a fixed SNC divisor have
isotopic sufficiently small rounded plumbing neighborhoods, so this
comparison applies to the neighborhoods in (1.1), not just their abstract
boundary three-manifolds. Apply the comparison in both directions along
the common resolution. A regular neighborhood of the line at infinity
in P2_source can be chosen with complement a standard round ball in C2.
All maps are holomorphic on their isomorphism loci, so the resulting
diffeomorphism preserves the complex orientation. QED.

This is the four-dimensional strengthening of C/201's full-boundary
argument. Merely knowing that partial W_X is S3 would not prove the lemma.
No smooth Schoenflies assertion for an arbitrary embedded S3 is used.

The disk bundle N_Delta is D2_t times D2_z, where t is the disk-base
coordinate and z is the normal coordinate. Its common boundary with W_X
is D2_t times S1_z. Regard z as the handle-core variable and t as the
cocore variable. Exchanging two real two-dimensional factors preserves
orientation. Therefore restoring N_Delta attaches ONE smooth 2-handle to
W_X=B4. Its attaching knot K_cap is {t_0} times S1_z in partial W_X, and
Delta is its cocore. Consequently

    W_Y is diffeomorphic to X_n(K_cap)                (1.2)

for the ACTUAL integer framing n. This is a smooth trace statement; the
displayed attachment is not assumed to be a Legendrian Stein handle.

The complex disk Delta has its boundary in partial W_Y, not in partial
W_X. The normal complex disk {t_0} times D2_z bounds K_cap in W_Y and
meets the omitted M once. It is not a disk in X. In particular this proof
does not call K_cap a complex slice knot in C2.

## 2. The knot and its surgery framing, with signs fixed

Restore all retained meridional solid tori first. What remains before the
missing cap is filled is the exterior of K_cap in the oriented source S3.
Since a=1, the core of the missing cap is a REGULAR fibre of the extended
Seifert fibration. Write this knot as K_cap, oriented by h. In the cap
solid torus h winds once around the core because lambda=m_M-h.

The transfer relation of the inherited cap calculation is

    sum_j [m_j] = mu/(rs) [h].

All retained m_j die after their actual meridional fillings. In the
exterior of K_cap this gives

    [m_M] = mu/(rs)[h],
    [lambda] = (mu/(rs)-1)[h] = -[h]/(AB).            (2.1)

The curve lambda is the POSITIVE meridian of K_cap with this orientation.
Here is a local sign check. In the disk bundle D2_t times D2_z, the source
core W_X is outside the normal z disk. Its outward normal along its new
boundary points toward decreasing |z|. Hence, for the positive z-circle
K_cap, a positive normal meridian in that boundary is the negative
boundary of the complex t disk. In the corner notation of the cap proof,
the latter is d0-b h0=lambda: the positive boundary of the finite
t-disk is -d0+b h0 because the infinity parameter u is reciprocal to t
and the finite normal frame is w_f=u^b w. Thus no orientation is being
chosen from the desired sign of a determinant.

It follows from (2.1), in the integral H1 of a knot exterior, that

    lk(K_cap,h_parallel) = -AB.                      (2.2)

The equality is integral: H1 of that exterior is Z generated by its
positive meridian lambda. The rational transfer relation determines the
same integer class.

The Seifert base is S2 with two genuine cone orders A,B. Splitting its
base along a circle separating the cone points decomposes S3 into two
solid tori. A regular fibre is a torus knot whose winding numbers have
absolute values A and B. In a genus-one splitting of S3 its torus
push-off has linking number the product of its signed winding numbers.
Equation (2.2) therefore identifies

    K_cap = T(A,-B),  up to reversing knot orientation. (2.3)

In particular K_cap is the mirror of the positive (A,B) torus knot, not
the positive torus knot itself. Reversing the orientation of a knot does
not change tau.

Let ell_K be its preferred longitude. By (2.2) the regular-fibre
push-off is

    h = ell_K-AB lambda.

To recover W_Y, the meridian filled on this torus is m_M, not lambda.
Since m_M=h+lambda,

    m_M = ell_K+(1-AB)lambda,
    n=1-AB.                                          (2.4)

This is the framing in the smooth trace (1.2). It comes from the actual
disk attachment and the same marked torus. The diffeomorphism type of the
outgoing three-manifold alone would not determine its four-dimensional
trace.

## 3. A Stein domain with the original complex Chern class

**Lemma 3.1.** The compact core W_Y is diffeomorphic, preserving its
inherited almost-complex homotopy class, to a compact Stein domain in Y.

Proof. Use first the proper function

    f_0=|P|^2+|Q|^2 on Y.

The finite map pi makes f_0 proper. For a sufficiently large value R its
level is regular: outside M, pi is etale; on M, its polynomial
parametrization has a nonzero radial derivative sufficiently near its
single infinity end. The logarithmic plumbing comparison in the marked
cap applies also to f_0. In any boundary chart its logarithm has the same
positive logarithmic pole coefficients as the cap's target exhaustion,
with a smooth remainder. The common inward radial field and its
level-set interpolation identify {f_0<=R} with W_Y by an isotopy in Y.
This comparison need not fix the torus pointwise: the marked torus,
Delta and its disk bundle are transported by the same isotopy, preserving
their smooth knot and framing.

Choose an algebraic closed embedding i:Y->C^N and put psi=||i||^2. This is
a smooth strictly plurisubharmonic proper function. On the compact domain
{f_0<=R+1}, take epsilon>0 sufficiently small that

    f_epsilon=f_0+epsilon psi

has a regular R-level isotopic to the f_0 level in a fixed collar. More
explicitly, for a small collar width delta, epsilon psi<delta on
{f_0<=R-delta}; on the collar choose epsilon so that the derivative along
the f_0 transverse field remains positive. Since f_epsilon>=f_0, no
extra sublevel component can appear outside {f_0<=R}. Its sublevel is
therefore obtained by moving only that collar. It is a compact strictly
pseudoconvex domain with a strictly plurisubharmonic defining function in
the affine Stein surface Y, hence a Stein domain. Its complex tangent
bundle is the restriction of T_Y; the isotopy preserves that Chern class.
QED.

No claim is made that the given B4 inside Y is Runge or a Stein
subdomain, or that the literal normal 2-handle is a Stein handle. Those
stronger statements are unnecessary and are not imported from a smooth
disk surgery.

On Y the nonzero holomorphic two-form dP wedge dQ has divisor exactly
(e-1)M. Indeed pi has no critical divisor in X; M is the only omitted
prime; the generic tame normal index is e. Since Y is smooth, a section
of its canonical line bundle cannot acquire an additional isolated zero
outside its divisorial zero set. Thus

    K_Y = (e-1)[M],  c1(T_Y)=-(e-1)[M].               (3.1)

Equivalently, the Keller identity dP wedge dQ=kappa dx wedge dy transports
the original plane volume form to this same divisor. Neither a local
chart substitute nor a scalar passport supplies (3.1) on a different Y.

Let Sigma be the generator of H2(X_n(K_cap);Z) obtained by capping a
Seifert surface of K_cap in the four-ball with the handle core. The core
is the normal disk {t_0} times D2_z, which intersects the cocore Delta=M
once transversely. The Seifert surface lies in X and is disjoint from M.
Orient Sigma so that this intersection is +1. Therefore

    <[M],[Sigma]>=1,
    |<c1(T_Y),[Sigma]>|=e-1.                          (3.2)

This primitive pairing is part of the actual disk-bundle construction.
It must not be inferred merely from K_Y=(e-1)M in a Picard group without
the source-to-trace map.

## 4. The exact Stein-trace obstruction

The external input is the following form of Mark--Piccirillo--Vafaee,
*On the Stein framing number of a knot*, arXiv:1710.08346v1, §3, Theorem
3.1 and the preceding Stein-cobordism argument (PDF pp. 14--18):

    If X_n(K) carries a compact Stein-domain structure J, then
    n + |<c1(J),[Sigma]>| <= 2 tau(K).                 (4.1)

The statement is for every Stein structure on the smooth trace, not only
a Legendrian presentation of that trace. To see the precise application,
delete a small ball around the minimum of a Stein exhaustion; its
canonical Spin^c cobordism map is nonzero. Theorem 3.1 bounds the Chern
number of that map. An embedded local ball can be moved into the
specified zero-handle by a smooth ambient isotopy, so this is the
punctured trace appearing in the theorem. This avoids assuming the
particular attachment of Section 1 is Stein. Primary statement and proof
were read at [the authors' arXiv text](https://arxiv.org/html/1710.08346v1#S3).

For positive coprime A,B, put

    g=(A-1)(B-1)/2.

The torus-knot calculation and mirror formula give
tau(T(A,-B))=-g. The exact primary inputs are Ozsvath--Szabo,
*Knot Floer homology and the four-ball genus*, Geometry & Topology 7
(2003), Corollaries 1.5, 1.7 and Lemma 3.3: the positive crossing
inequality fixes the positive chirality, and the mirror negates tau.
[Published text](https://msp.org/gt/2003/7-2/gt-v7-n2-p02-p.pdf).

Substitute (0.1), (2.4) and (3.2) into (4.1). It requires

    (1-AB)+(2AB-A-B-2) <= -(A-1)(B-1),
    2g-2 <= -2g,
    4g <= 2.                                         (4.2)

But coprime A,B>=2 give g>=1. This is the contradiction.

The ordinary Stein adjunction bound alone would only give
n+|c1.Sigma|<=2g-2, and our data attain equality. The sign-sensitive tau
bound is the new discriminator. No finite degree/index bound or
enumeration is involved.

## 5. Hostile controls and failure boundaries

### 5.1 The all-index local rank-zero family remains valid

For k>=2, the inherited control

    P=x^2+y^k,  Q=x^3+(3/2)xy^k,
    Jac(P,Q)=-(3k/2)y^(2k-1)

is finite of degree 3k, has one smooth ramification line M={y=0} of
normal index 2k and residue degree one, and has a rank-zero point. None
of these facts is contradicted here. Its retained open surface after
removing M is C times C*, not C2. Deleting the corresponding disk bundle
does not leave the source B4 in Lemma 1.1; its compact open-source core
has H1=Z. Also M is principal in Y=C2, H2(Y)=0 and (3.2) has no primitive
generator on which to evaluate. This is the exact failed source adapter
for that control, uniformly for every k.

### 5.2 Actual affine plane extensions pass the Chern/trace test

Let k>=1 and let

    Y_k=(P1_x times P1_z) minus Gamma_k,
    Gamma_k={z=x^k}.

Gamma_k is ample of bidegree (k,1), so Y_k is smooth affine. Over finite x,
use y=1/(z-x^k), including y=0 at z=infinity. This identifies the open
complement of M={x=infinity} minus Gamma_k with the actual plane
X=A2_(x,y). Near M use u=1/x and z finite. Then

    y=-u^k/(1-z u^k),
    dx wedge dy=u^(2k-2)/(1-z u^k)^2 du wedge dz.

Thus K_(Y_k)=(2k-2)M. A normal circle to M is the torus knot of winding
numbers -1,k in the source end, hence an unknot. The smooth handle trace
has framing -2k: equivalently, the primitive class orthogonal to
Gamma_k in H2(P1 times P1) has square -2k and pairs once with M. Its
inherited |c1| is 2k-2. The left side of (4.1) is consequently -2, while
2tau(unknot)=0. The source-to-trace construction does not rule out these
actual affine plane extensions. They lack the finite Keller map with the
coprime cap data (0.1).

This control also explains why positivity of e-1 or Steinness by itself
is insufficient. It is the ACTUAL negative torus knot, framing and Chern
number together that are incompatible.

### 5.3 Do not replace the Floer input by a Legendrian assertion

The claim that every Stein trace must have n<tb_max(K) is false; the same
Mark--Piccirillo--Vafaee paper constructs counterexamples in Theorem 1.2.
This packet uses (4.1), not that false converse. A smooth normal disk
attachment is never relabelled as a Legendrian attachment.

### 5.4 Necessary sign and carrier checks

At the smallest inherited end row A=2,B=3, the actual data are

    e=6,  K_cap=left-handed trefoil,  n=-5,
    |c1.Sigma|=5,  2tau=-2.

The prohibited inequality is 0<=-2. Treating that knot as right-handed
would destroy the obstruction, which is why (2.1) and the positive
meridian check are load-bearing. The numerical Seifert filling itself is
not disproved: it is the specific Stein trace with the original complex
Chern class that is impossible.

For comparison, the familiar positive torus-knot Stein trace with framing
2g-2 and Chern evaluation 0 satisfies the stronger positive-knot bound
2g-2<=2tau-2. The argument does not exclude arbitrary torus-knot Stein
traces or arbitrary Stein fillings of the same outgoing three-manifold.

## 6. Review boundary and non-claims

Fresh reconstruction must separately check:

1. the genuine B4 compact core in Lemma 1.1 through a common algebraic
   resolution, without using boundary=S3 as a converse;
2. the normal disk bundle as the specific single smooth 2-handle, and the
   compact Stein exhaustion with the inherited complex Chern class;
3. the positive meridian, knot chirality and integer framing in Section 2;
4. the primitive divisor/cocore pairing in (3.2);
5. the exact every-Stein-structure scope of the external Floer inequality;
6. applicability of the previously reviewed rank-free cap theorem, retaining
   all H1--H2/C201--202/C126/marked-end hypotheses.

The author's conclusion is a proof candidate, not an independent PASS or
proof-graph promotion. No Lean formalization, repository gate, independent
oracle or independent mathematical review was run for this packet. The
displayed arithmetic and controls are direct all-parameter derivations.
Novelty is unresolved. The paper imports have not been added to the
authoritative literature registries by this worker.

If the new four-dimensional adapter fails, the exact surviving conditional
suffix is (4.2): a Stein trace with the knot, framing and Chern number
(2.3), (2.4), (3.2) is impossible. The reviewer must name the failed map,
not demote valid local rank-zero algebra.

Multiple missing primes, singular Y, residue degree greater than one,
reducible support, noncoprime or special infinity and unrestricted JC2
remain outside this claim. No unrestricted polynomial inverse or exact
polynomial counterexample is produced.
