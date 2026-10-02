# Multiple actual Keller cusps: resolution lattice and precise discrepancy gap

2 October 2026. Exact source-faithful lattice reduction and scoped controls.
No mu=1 theorem, ALL-hypothesis falsifier, or controller promotion.

## Frozen inputs and literal scope

Observed base/HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full staged-plus-unstaged `git diff --binary HEAD` SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty tracked patch). Untracked inputs were read and hashed separately:

- mathematical contract:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `sol-global-critical-20261002/sol-20261002-cusp-falsifier.md`:
  `6a5cb2fe38a8781f1a8d527b92fb91808d58625c87ed52d98709222ab3242421`.
- `sol-global-pencil-20261002/sol-moving-infinity.md`:
  `eeda4b9da5313d0a79e6941690e38b6417560efc29677f6cb61efdbcc39dbf3e`.
- Same directory, `sol-whole-family-bridge.md`:
  `0898d701d7464b2cdb6a17e96ef110818e46b552f98ef296d198e0b8d4b9ff4d`.
- Same boundary directory, `sol-20261002-positive-divisor.md`:
  `d1a027cbb69d957fac3e5ea5a95714918c4a4916de1218f249c5c52718b38121`.

All B0 job paths above are relative to `research/jobs/B0/`.
Work over C with no degree, genus, boundary or ramification cutoff.
Let P,Q be the SAME polynomials on original A2 with J(P,Q)=kappa!=0,
mu=[C(x,y):C(P,Q)]. Translate a generic target centre to (0,0), outside
the nonproper locus, so P=Q=0 has exactly mu distinct affine points and
no source-infinity point over that centre. Assume the specified primitive
rational pencil H=Q^r/P^s has connected generic fibre, 1<r<s coprime.
Every actual cusp and every infinity branch is retained.

The new all-positive one-node ramified-escape control invalidates the
previous proposed ALL-positive => no-ramified-exit producer. That producer
is NOT used here. This task specifically tests multiple nodes with actual
common polynomial P,Q. General rational-integrable Euler fields and their
one-node escapes are not silently substituted for this source.

## 1. Exact simultaneous base-cluster intersection budget

Put p=deg P, q=deg Q, d=max(sp,rq). Homogenize Q^r and P^s to degree d;
they have no common fixed component. Resolve their complete base ideal
by point blowups pi:X->P2, with ALL finite and infinity infinitely-near
basepoints. Use the total-transform orthogonal basis L,E_i and write
b_i for the pencil multiplicity at each basepoint. The smooth complete
generic fibre C has class

    C=dL-sum_i b_i E_i,       C^2=0,
    K_X=-3L+sum_i E_i.

At each of the mu finite basepoints, the actual Keller coordinates give
base ideal (u^s,v^r). The Euclidean resolution cluster has

    sum_finite_cluster b_i^2=rs,
    sum_finite_cluster b_i=r+s-1.                       (1)

Proof: for unequal exponents a>b, the first multiplicity is b and
blowing up changes the residual ideal to exponents (a-b,b). The sum
of squares obeys ab=b^2+(a-b)b, and the sum obeys
a+b-1=b+((a-b)+b-1). Terminate at (1,1), where the final multiplicity
is one. This includes the final ordinary basepoint; omitting it would
change both identities. Coprimality is used at termination.

The mu clusters are disjoint copies with the SAME weights; no generic
local branch degree or exceptional-value alignment is discarded. Hence

    sum_infinity b_i^2=d^2-mu*rs,                       (2)
    2g(C)-2=-3d+mu*(r+s-1)+sum_infinity b_i.            (3)

These are self-intersection and adjunction on the complete resolved
source pencil, not a scalar Riemann-Hurwitz rewriting. The infinity
sums include all infinitely-near basepoints, including free and satellite
points, and not merely the visible ends of one affine curve.

Equation (2) gives the exact degree-dependent bound mu<=d^2/(rs).
Since each infinity b_i is a positive integer, b_i^2>=b_i also gives

    mu*(r-1)*(s-1)+2g <= (d-1)*(d-2).

This is the degree-dependent arithmetic-genus bound with all infinity
terms retained. It gives no bound mu<=1 without a new upper bound on the deficit
between d^2 and the full infinity-cluster square sum. Equation (3)
has an uncontrolled infinity sum and genus. Increasing mu introduces
additional negative exceptional lattice blocks; the Picard rank is not
bounded independently of the source degrees and complete resolution.
Unimodularity and the Hodge index signature supply no cardinality bound
on these disjoint blocks by themselves.

## 2. Common-pair discrepancy alignment, with exact limitations

The actual weighted Euler lift has E(P)=rP,E(Q)=sQ. Its intrinsic h is

    h=kappa^(-1) P^(s+1) Q^(1-r).

For any horizontal divisor D of the resolved H pencil, nonconstant
H|D requires r*ord_D(Q)=s*ord_D(P). Thus for an integer ell_D,

    ord_D(P)=r ell_D,       ord_D(Q)=s ell_D,
    ord_D(h)=(r+s)ell_D.                                (4)

At every finite-node dicritical, ell_D=1, deg(H|D)=1 and
ord_D(Omega)=r+s-1. Choosing the centre outside the actual nonproper
locus excludes ell_D>0 at infinity: that would give P,Q->0 there.
Polar infinity horizontals have ell_D<0 and

    ord_D(Omega)=(r+s)ell_D-1.

A unit-h infinity horizontal has ell_D=0 and maps to finite target data.
At its generic finite-image point, the SAME Jacobian identity gives

    ord_D(Omega)=e_D-1>=0,

where e_D is normal ramification to that actual target image curve.
Neither (1)-(4) nor constant Jacobian supplies an upper bound on these
ramified finite-image contributions. They are source-faithful numerical
alignment, not a new producer. Recasting (4) as a generic-curve charge
balance or scalar ramification formula does not close this gap.

The precise unproved discrepancy bridge is a restriction, using polynomial
extension on the ENTIRE original A2, coupling the finite-image boundary
ramification to the mu identical affine cusp blocks strongly enough to
force mu=1. No ban on one-node escapes for arbitrary Euler fields is
assumed, and no such discrepancy restriction has been proved here.

## 3. Arbitrarily many aligned cusps: scoped polynomial-pair control

For any integer N>=2 take the SAME polynomial pair

    P=x^N-1,       Q=y,       H=Q^r/P^s.

Its generic pencil is primitive: y^r-t(x^N-1)^s is irreducible, since
at each simple root of x^N-1 its valuation s is coprime to r.
There are exactly N finite basepoints; each has the identical cusp
and the identical Euclidean cluster (1). Its complete generic
normalization has z^r=x^N-1 and y=t^(1/r) z^s. At infinity there
are delta=gcd(r,N) branches, with ord(x)=-r/delta,
ord(z)=-N/delta. These retain every end.

Its genus is

    2g=(r-1)(N-1)-delta+1.

One direct verification uses holomorphic differential eigenspaces:
x^(i-1) dx/z^j, 1<=j<=r-1, are regular at every finite branch point,
and regular at infinity precisely when ri<=Nj-delta. Counting these
basis elements gives the displayed genus, without invoking scalar
Riemann-Hurwitz as a new obstruction.

Thus d=Ns, and the ACTUAL full infinity-cluster totals, from (2)-(3), are

    sum_infinity b_i^2=Ns(Ns-r),
    sum_infinity b_i=2Ns-r-delta.                        (5)

The aligned multicusp lattice and common polynomial numerator/denominator
are realized for arbitrarily large N. This falsifies a mu=1 inference
from those premises ALONE. It is not a Keller control: J(P,Q)=N x^(N-1)
vanishes at x=0. That missing hypothesis is preserved, not dismissed.

## 4. Exact localized Keller control: independent reconstruction

On U=D(x), take

    P=x^2-1,       Q=y/(2x),       J(P,Q)=1,
    E=((x^2-1)/x) partial_x+(4-x^(-2))y partial_y.

Exactly div E=5,E(P)=2P,E(Q)=3Q. Its complete zero set ON U consists
of (1,0),(-1,0), both with eigenvalues (2,3). H=Q^2/P^3 is primitive:
y^2=4t x^2(x^2-1)^3 is irreducible over C(x), since the valuations
at x=1,-1 are odd. The SAME pair has degree mu=2.

Normalize with x^2-u^2=1, Q=sqrt(t)u^3, y=2sqrt(t)x u^3.
Set w=x+u, so x=(w+w^(-1))/2,u=(w-w^(-1))/2. Then

    h=u^5/sqrt(t),       theta=du/u.

Retained finite cusps: w=1,-1, each ord(h)=5. Polar infinity flags:
w=0,infinity, each ord(h)=-5. Omitted finite-Q flags: w=i,-i,
where x=0 and u is a nonzero unit; du/dw=0 to first order, so
h-h(w) has order two. These are ALL four omitted flags, together
with the two retained cusp-normalization points.

The source boundary chart x,q=Q gives

    Omega=2x dx wedge dq,
    H=q^2/(x^2-1)^3,       h=(x^2-1)^4/q,
    E=(x-x^(-1)) partial_x+3q partial_q.

At x=0,q!=0, the actual joint outputs have finite values, Omega has
order one, h is a unit, and the time field has a pole. This same-pair
control has two aligned positive nodes and constant Jacobian on U.
It drops precisely regular polynomial extension of Q,E to original A2;
no claim of a full Keller counterexample is made.

## 5. The persistent-cusp total space is not the original plane

After t=b^r, b!=0, consider

    Z=Spec C[x,y,b,b^(-1),z]/(P-z^r,Q-bz^s).

The xy Jacobian is invertible, so Z is smooth and etale over (b,z).
Over z=0 there are mu disjoint fixed b-sections. Its global canonical
form dz wedge db is nowhere zero, while the pulled-back SOURCE form is

    Omega=(r/kappa) z^(r+s-1) dz wedge db.

Consequently div(z) is the sum of those mu sections and their joint
class sum vanishes. This does not make the individual section classes
principal or bound their number. The projection to original A2 has root
choices away from P=0 and modified behaviour along those sections;
Z must not be identified with A2 or with the original source normalizer.
Smooth complete intersection and trivial canonical bundle do not supply
that missing identification. No free-class-group theorem is transferred.

## Bounded outcome and first gap

Exact gain: (1)-(3) quantify the full simultaneous cusp-cluster lattice;
(4) records actual-common-pair discrepancy alignment; (5) is an exact
arbitrary-N falsifier of the lattice-only inference. The localized mu=2
control independently exposes the indispensable whole-plane extension.
No all-hypothesis falsifier or mu=1 bound was obtained. The first gap is
an original-A2 polynomial discrepancy/infinity-cluster inequality beyond
these exact identities. Scalar charge/RH rewritings and equal local cusp
monodromy alone do not provide it. No shared state, commit, push, external
host, cluster, or child agent was used.

## Fresh independent review of the frozen monodromy continuation

Read all 235 lines of `sol-20261002-multiple-monodromy.md`; independently
measured SHA256
`e3650346c56459b205210d1f096d01d9cb756793615f0fa521f4279147e18c72`.
Base and full tracked patch are exactly the frozen values above.
APPROVE the stated relative-homology sequence and its trivial marked
quotient, the local normalized disk versus separate Milnor-smoothing
distinction, the complete base-cluster formulas and their degree-dependent
bound, and the exact localized same-pair control with its stated limitation.

The sequence follows from H1(Z_C)=0 and
ker(H0(Z_C)->H0(C))=Z^(mu-1); fixed labelled sections make the quotient
monodromy trivial, without producing an invariant splitting. The persistent
cusp is a disk, while the coprime cusp Milnor surface has nondegenerate
rank-(r-1)(s-1) intersection homology. Those carriers are not exchanged.
The local commuting rotations have the stated orders and admit arbitrary
repetition. No unsupported global invariant-summand assertion is used.

Section 4 above independently reconstructed the localized conic and ALL
its marked/omitted flags before this review. Supplemental exact rational
checks gave zero residuals for J(P,Q)-1, div(E)-5, E(P)-2P, E(Q)-3Q,
E(H), E(h)-5h and J(h,H)-5. The absent x=0 divisor is precisely the
full-plane regularity defect; it is not discarded in the review.
No invalid bridge was found in the frozen continuation. Approval covers
its reductions and scoped controls, not a whole-plane discrepancy bound,
mu=1, or transfer of its localized pair to an original Keller source.

Final observation: full tracked staged-plus-unstaged HEAD patch SHA256
`31a7f3ee00ca6a84949d7df5ebccca468bbf65946164c7dfa19e3de41531778e`.
Concurrent controller changes appeared in lane-queue, proof-graph and
queue/b0 after the initial empty snapshot. This worker did not modify
those files. All four untracked source/review inputs were rehashed and
remained identical to their frozen hashes above. Initial and final
patch digests are separate observations, not silently interchanged.
