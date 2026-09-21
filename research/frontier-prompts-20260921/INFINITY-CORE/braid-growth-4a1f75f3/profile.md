# EXACT TARGET

21 September 2026. **AUTHOR-PROOF; fresh review required.** Give an explicit
finite exceptional envelope for the marked continuation theorem M in
`proof.md`, using the literal polynomial family there. This is a geometric
adapter to the same-tube generation consumer, not a new source-counting
claim. The restricted seed remains an author-level dependency.

## FIRST UNSUPPORTED BRIDGE

For parameters inside the envelope below, neither constant-profile
continuation nor the divided-difference calculation supplies ordinary
same-tube generation. No specialization theorem is asserted there. For
parameters outside it, this packet supplies the previously missing
complete finite/infinity profile adapter.

## 1. Explicit collision eliminants

Write d=delta and z=s^2. Define

    U_d(z)=64z^4-96z^3+24z^2+(19+64d)z-6-128d,

    V_d(z)=2^24 d^4
      +2^20 d^3(32z^3-20z^2-16z-1)
      +2^13 d^2(2048z^6-2560z^5-384z^4+1152z^3-8z^2-160z-13)
      +2^8 d(-768z^5+640z^4+288z^3-252z^2-48z+15)
      +2304z^4-1536z^3-944z^2+576z+225.

The actual divided differences, with no roots or denominators omitted, are

    A(s,t)=(P(t)-P(s))/(t-s),
    D_d(s,t)=(Q_d(t)-Q_d(s))/(t-s).

Direct polynomial elimination gives

    Res_t(A,D_d)=(3s^2-2)^2 U_d(s^2)V_d(s^2)/2^30.       (1)

Put

    L(d)=262144d^3+9768960d^2+388800d-10125,
    M(d)=2048d^2+32d+1,
    N(d)=110592d^2+3200d+99.

The exact factors controlling the normalization collision divisor are

    U(0)=-2(64d+3),             V(0)=(64d-5)^2(64d+3)^2,
    U(2/3)=-4(1728d-31)/81,
    V(2/3)=(64d-45)(1728d-31)N(d)/729,
    Disc_z(U)=-2^12(1728d-31)L(d),
    Disc_z(V)=-2^76 d^2(64d-45)(64d-1)^6(64d+3)^2
                    *(1728d-31)M(d)^4N(d)^4,
    Res_z(U,V)=2^40(64d-5)(64d+3)^2(1728d-31)^3M(d)^4.

The leading coefficients in z are 64 and 2^24 d^2. Define

    Pi(d)=d(64d+3)(64d-5)(1728d-31)(64d-45)(64d-1)
            *L(d)M(d)N(d),
    B_alg={d in C : Pi(d)=0}.                           (2)

Pi is squarefree of degree thirteen. The four AB4 exceptions E are
contained in B_alg: the two complex exceptions are precisely the roots
of N. This set is an explicit sufficient envelope, not a claim that
every one of its thirteen parameters defeats generation or represents
a distinct embedded-topology change. In particular delta=-431/12096,
the nonselected critical-fibre collision, is outside B_alg.

## 2. Complete finite profile outside B_alg

Fix d outside B_alg. U and V have degrees four and six, simple disjoint
roots, none equal to 0 or 2/3. Thus (1) has exactly the two double roots
s=+/-sqrt(2/3), and twenty other simple roots. It has no root at s=0.

The parametrization is finite birational for every d, by the frozen
AB4 Section 1 argument. Its only possible nonimmersive normalization
points are the zeros of P', namely 0 and +/-sqrt(2/3). The first is
smooth because d!=-3/64. The other two are ordinary cusps because
3(64d-45)!=0. They have no other normalization preimages at their
images, since d is outside E.

Every other finite singular image comes from two or more distinct
normalization points and therefore occurs among the roots of (1).
Let s0 be one of the twenty simple roots. Its partner t0 cannot be one
of the nonimmersive cusp parameters: that would collide with a selected
image and put d in E. It cannot be 0: its image could then only be the
central image and would force d=5/64. Thus P'(s0) and P'(t0) are nonzero.

Near s0, every possible colliding partner is consequently a holomorphic
root t_j(s) of P(t)=P(s), distinct from s. The corresponding factor of
the resultant is, up to a nonzero analytic unit,

    Q(t_j(s))-Q(s).

Simplicity of the resultant root forces exactly one partner and a
nonzero derivative of this difference. That derivative is

    Q'(t0)P'(s0)/P'(t0)-Q'(s0),

which is nonzero exactly when the two image tangents differ. Hence the
image is an ordinary node. A third branch or tangential double point
would produce a multiple root in (1). This proves coverage, not merely
a list of possible profiles. Pairing the twenty roots gives ten nodes.

On a sufficiently small parameter disk avoiding B_alg, the simple roots
continue holomorphically and their node pairings cannot change without
a collision. The nodes and the two cusps give twelve distinct local
singular sections. The selected central smooth section remains separate.

## 3. The actual infinity germ, including its line

Put t=1/s. In the projective chart Y=1 write x=P/Q and zeta=1/Q.
Then x=-t^3+O(t^5), zeta=t^9+O(t^11), and direct expansion gives

    zeta+x^3+(2d+15/32)x^5
       =-3d t^17+(9/256-35d/4)t^19+O(t^21).             (3)

For d!=0, the first nonzero transverse order after the indicated analytic
coordinate change is seventeen, coprime to three. Thus the sole infinity
branch has Puiseux pair (3,17). The actual line at infinity is zeta=0;
its intersection multiplicity with the branch is nine, independent of d.
The pair consisting of the curve germ AND that line has constant Puiseux
and contact data on C minus {0}. At d=0 the leading order becomes nineteen,
so the extra excluded parameter 0 is necessary for this profile argument.

As an independent numerical-invariant check, the degree-nine image has
arithmetic genus 28; ten nodes plus two cusps account for delta-invariant
12 and the (3,17) infinity germ for 16. The total is 28, consistent with
the actual rational normalization. This check is not used to infer the
individual singularity list.

## 4. From this profile to an ambient marked continuation

Use the classical plane-curve equisingularity criterion: a flat family
of reduced plane curve germs with section and constant branch Puiseux
pairs and pairwise intersection multiplicities is equisingular. Read at
its exact scope in
[Campillo--Greuel--Lossen, arXiv:math/0511407v2](https://arxiv.org/pdf/math/0511407v2),
Section 1, pp. 1--2 (equivalent conditions (1)--(5)). Its embedded-resolution
form supplies local ambient trivializations, compatible with the marked
branches. This is a classical imported input, not a consequence of
the resultant checker alone.

The local families here meet that input. They are reduced hypersurface
families, hence flat over a small parameter disk (no fibre is a component
of the total hypersurface). Sections exist by the simple-root continuation
above; the two cusp sections and the infinity section are explicit. The
nodes have two smooth branches of intersection one, the endpoints have
type (2,3), and the infinity union has type (3,17) plus a smooth line of
intersection nine. These data are constant by Sections 2--3. There are
no other singular points. Selected smooth points can be retained as
additional marked sections.

Locally in parameter, resolve these separated germs simultaneously,
including the infinity line. The complement of their small neighborhoods
is a compact smooth family of pairs with boundary; its stratified
projection is a proper submersion. Glue the local resolution/control
data to that smooth part and apply the first isotopy lemma. This gives
an ambient isotopy of the projective pair preserving the curve, infinity
line, and selected sections. Equivalently, one may apply the lemma to
the corresponding equisingular stratification. The normal-tube argument
in `proof.md` Section 3 transports the entire group inclusion diagram.
No equality of labelled puncture subsets is used.

Consequently Theorem M may take U=C minus B_alg. It is path connected,
and d=-1 belongs to U and to the frozen restricted seed domain. Conditional
on the seed configuration at -1, every d outside the explicit thirteen
values in (2) admits generating local groups in one actual normal tube.
The reviewed C/300 actual-source consumer then applies as in `proof.md`.

## 5. Exact remaining class and evidence boundary

For this explicit family, the new author-level reduction is

    d in B_alg,

or more sharply B_alg minus the already proved seed domain once that
seed is independently reviewed. The universal special-infinity producer
for arbitrary N=m'r remains open and is not reduced to thirteen values.

The A4 wall d=45/64 still satisfies the reviewed unibranch source
consumer: its three selected points are distinct, each has one
normalization preimage, and their incidence graph is the same star.
Only generation/attachment is missing there. It is not a counterexample
to the claimed exclusion.

The elimination identities and expansions are replayed by
`check_controls.py`. They do not certify the equisingularity-to-marked-
isotopy adapter, the seed, or any actual Keller source. Fresh review
must reconstruct these three mathematical scopes separately.
