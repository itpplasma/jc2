# The entire degree-(4,10), I=1, j=3 / a=17 source sector

23 September 2026. **AUTHOR-PROOF; independent review required.**
This extends `proof.md` in the same directory, without changing it.
Initial new calculation: `eef6a5fb140b98b56dd96b062d3d5cf2c6e8c6a6`.
Read live through `5991d07e99890b3d8f0812a3246732fa9705d763` before drafting.
Pre-publication sync: `beb26c00e0b1911935051a48c3199b0c7bcf2c78`;
no changed dependency in the intervening coverage/literature commits.
No authoritative status is promoted here.

**Claim.** No actual plane Keller source has complete irreducible nonproper
curve D, birational polynomial normalization of degrees (4,10), intrinsic
finite excess I=1, a finite multibranch point, and first odd literal infinity
exponent j=3. Equivalently its marked end is C_(2,17)(T(2,5)).
There is no normal-index or field-degree cutoff in this claim.

**New steps:** (i) a uniform companion degree bound D_i <= 5 L_i/3, with
sharp equality records; (ii) all indices with gcd(e,10)=1,2,5 are excluded
at the literal cap contract; (iii) e=10 is excluded at that contract;
(iv) the actual (4,10), j=3 curve has finite delta budget twelve, hence
I=1 with a multibranch point forces e<=12. Together these exhaust this
whole end sector. Other (4,10) end levels and I>=2 remain open here.

The carrier stays R=C[P,Q] inside S=C[x,y], its actual finite normalizer
Y, and the original plane X inside Y. Lowercase p,q parametrize D and
are not the Keller coordinates. Reuse only the exact source/cap/Bridge B
inputs stated in the parent proof; its rejected solid-torus uniqueness
shortcut is not used. The source entrance is valid at arbitrary e:
mu=2e, Y smooth, one missing M=A1 of residue degree one and index e.

## 1. Arbitrary-index marked equations

Put G=gcd(e,10), N=e/G, A=10/G, so G is 1,2,5 or 10. The literal end
still has c_inf=24, B=10. The actual lifted cable fibre is

    h_*=A*m_M-N*lambda.

On the distinguished cable orbit, h_C has uniform cycle length N.
If k counts retained boundary components there, then 0<=k<=G,
D_*=N(G+k), and its base after retained fillings satisfies

    4b+2(t-1)+v=G-k.                                    (1)

Here b is the genus, t>=1 is the outer boundary count, and v counts
inherited order-two cones. The missing cap adds cone order A when A>1;
A=1 is a regular cap. Every boundary torus remains embedded in the original
source S3. The parent homology argument works for any t and forces
b=0, v<=1; when A is even and greater than one it forces v=0.

The actual star decomposition gives t connected companion covers.
After their pure retained leaves are capped, each Q_i has one boundary
and lies in S3. Let L_i be that distinguished boundary's covering degree,
n_i the companion fibre degree, r_i the retained leaf count, and
q_i=L_i/n_i. Thus

    D_i=n_i(q_i+r_i),   sum L_i=N(G+k),   sum D_i=2e.       (2)

Every retained leaf has degree n_i and is a regular filling; this follows
from m0=1 on that leaf and h0=10*m0+ell0. Cone orders of Q_i are only 2
or 5. Integral homology forces its genus zero and at most one of each
order. With a2,a5 in {0,1}, the raw base Euler characteristic -3/10 gives

    7r_i=3q_i+E_i,  E_i=10-5a2-8a5 in {10,5,2,-3}.      (3)

All these are necessary conditions. We never assert that every integer
record in (1)--(3) is realized by a cover, let alone by a Keller source.

## 2. Two uniform companion lemmas

**Degree bound.** Every record (3) has r/q<=2/3, hence D<=5L/3.
For q>=6, r/q=3/7+E/(7q)<=3/7+10/42=2/3. For 1<=q<=5,
integrality and r>=0 leave only (q,r,E)=(1,0,-3),(3,2,5),(4,2,2).
Equality holds only at

    (q,r,E)=(3,2,5) or (6,4,10).                       (4)

**Ordinary one-boundary cover.** A connected unbranched degree-D cover
of E(T(2,5)) with one boundary cannot embed in S3 unless gcd(D,10)=1.
Indeed its base cover has positive degree d and Euler characteristic
-3d/10. The allowed embedded one-boundary bases have Euler characteristic
1,1/2,1/5 or -3/10; negativity forces d=1. The central fibre is thus
one D-cycle. In <x,y | x^2=y^5=h0>, both x and y commute with this cycle,
so each is a power of it; the exponents 2 and 5 must both be invertible
modulo D. In particular every even-degree such cover is excluded.

We will also use a necessary root rule when h0 has several cycles of
common length n: if 2 divides n, the number of n-cycles is even, since
squaring a cycle of even length splits it into a pair. A corresponding
rule for fifth roots is used only in the exact checker, not needed below.

## 3. All G=1 and G=2 indices

For G=1, A=10, so v=0 and (1) has only k=1,t=1. All 2e sheets lie
in C_*, and its single outer boundary faces a connected degree-2e raw
T(2,5) cover with no retained leaves. The even-degree lemma excludes it.

For G=2, A=5. Equation (1), b=0 and v<=1 leave exactly:

* k=2,t=1,v=0: again the raw companion is an even-degree one-boundary
  cover on all 2e sheets, impossible.
* k=1,t=1,v=1: write e=2N. The sole companion has L=3N and D=4N.
  Its fibre degree n divides both, so r=(D-L)/n=N/n is a positive integer
  and q=3r. Equation (3) gives E=-2r, which is none of {10,5,2,-3}.
  Equivalently chi(Q)=-r/5 cannot be the sole allowed negative value -3/10.
* k=0,t=2,v=0: the outer base degrees sum to two, so each is one and
  L_1=L_2=N. The uniform bound gives D_1+D_2<=10N/3<4N=mu.

Thus every e with G=1 or G=2 is excluded, without any upper bound on e.

## 4. All G=5 indices

Now e=5N with N odd, A=2, and v=0. Equation (1) leaves (k,t)=(1,3),
(3,2),(5,1). The last is an even-degree ordinary companion cover and
is already impossible.

The outer slope provides additional information at arbitrary N. In the
(d,h_C) basis, with d=9m0+ell0, we have h0=3d-h_C. On an outer torus
write its covering lattice in Hermite form

    <(ell,beta),(0,N)>,  0<=beta<N,   L=N*ell.

This form follows because h_C has order N and the quotient by its orbit
has order ell. Set g0=gcd(ell,3). The order of h0=(3,-1) is

    n=(ell/g0)*N/gcd(N,-ell/g0-3beta/g0),
    q=L/n=g0*gcd(N,-ell/g0-3beta/g0).                    (5)

In particular q is odd when N is odd, and q=1 forces 3 not dividing ell.
This is an actual boundary-lattice calculation, not a guessed longitude.

If k=1,t=3, the degree bound sums to
sum D_i<=5 sum L_i/3=10N=mu, so every edge is an equality case (4).
Since q is odd, only q=3,r=2 survives. Its raw companion has five fibre
cycles; the square-root rule forces n odd. From N*ell=3n, each ell is
odd. But three odd outer base degrees cannot sum to G+k=6. Impossible.

If k=3,t=2, write L_i=N*ell_i, ell_1+ell_2=8. From (2),(3),

    sum E_i*ell_i/q_i=-10.                             (6)

A negative E is -3 and then q=1 mod 7. If no negative-E record had q=1,
all negative terms would have q>=8, making the left side at least
-3*(ell_1+ell_2)/8=-3, contrary to (6). Thus one edge has q=1,r=0.
It is an ordinary raw cover of degree n=N*ell, so gcd(N*ell,10)=1.
Also (5) forces 3 not dividing ell. Since 1<=ell<=7, this leaves ell=1
or 7 (and already excludes any N divisible by five).

For ell=1 the other edge has L=7N,D=9N. Its n divides N, so q=7s,
r=2s for a positive integer s; (3) would give E=-7s, impossible.
For ell=7 the other edge has L=N,D=3N; then q=s,r=2s and E=11s,
also impossible. This excludes every G=5 index, not only e=5.

## 5. The remaining e=10 contract

Here G=10,N=1,A=1. Formula (5) reduces to q=gcd(L,3) in {1,3}.
For q=1, (3) gives r=0 and the ordinary-cover lemma gives D=L coprime
to ten; also 3 does not divide L. For q=3, (3) gives r=2,D=5n,L=3n.
Since D<=20 and the raw cover has five n-cycles, the square-root rule
leaves n=1 or 3.

The sheets outside C_* count 10-k=sum r_i*n_i. This sum is even,
so k is even; (1) then gives v=0 and t=6-k/2. Put S equal to the sum
of n_i over the q=3 edges. Then

    S=(10-k)/2=t-1,
    sum of degrees of the q=1 edges =20-5S=5(5-t).       (7)

All t are now exhausted without a permutation search:

* t=6 makes the latter sum negative.
* t=5 forces no q=1 edge, but five q=3 edges have sum n_i>=5>S=4.
* t=4 has S=3. Either three q=3 edges with n=1 leave one q=1 edge
  of degree five, impossible; or one q=3 edge with n=3 leaves three
  q=1 degrees summing to five. The allowed q=1 degrees start at 1,7,
  so that sum is impossible as well.
* t=3 has two q=3 edges with n=1; the sole q=1 edge would have degree ten.
* t=2 has one q=3 edge with n=1; the sole q=1 edge would have degree fifteen.
* t=1 has one q=1 edge of degree twenty.

The last three all violate coprimality to ten. Thus e=10 is excluded.

## 6. Why this exhausts the actual degree-(4,10), j=3 source

This is a new explicit coverage bound, not an extrapolation of a finite
cover census. The degree-ten projective closure of D is rational and has
one branch at infinity. In the literal u=q^(-1/10) parameter,

    p=u^(-4)(a0+a2*u^2+a3*u^3+...),  a0*a3!=0,
    X=p/q=u^6(a0+a2*u^2+a3*u^3+...), Y=1/q=u^10.

Taking a formal sixth root of X gives a uniformizing parameter s with
X=s^6 and Y=b10*s^10+b12*s^12+b13*s^13+..., b10*b13!=0.
There is no s^11 term and b13 is a nonzero multiple of a3. Hence the
infinity branch's characteristic exponents are (6,10,13), with gcd chain
6,2,1. The plane-branch conductor formula gives

    2*delta_infinity=(6-2)*10+(2-1)*13+1-6=48.

For reference this formula is Lemma 4.7 of Barucci--D'Anna--Froberg,
*On plane algebroid curves*, arXiv:math/0302224v1, printed p.11; their
Corollary 2.6 / proof on p.5 records delta=c/2 for plane branches.
Both pages were read and visually checked in the primary PDF. Equivalently
the semigroup is <6,10,33>, with conductor48 and 24 gaps.

A degree-ten plane curve has arithmetic genus36 (Stacks, Tag 0BYA).
The normalization exact sequence and normalization genus zero therefore
give sum_finite delta=36-24=12. The source entrance supplies a cusp
(2,2e-1), whose delta is e-1, and a distinct multibranch point, whose
delta is at least one. Thus e<=12. These two points are distinct by the
same reviewed I=1 entrance, not assumed to be ordinary nodes.

Every 2<=e<=12 has G=1,2 or5, except e=10. Sections3--5 exclude them
all. This proves the stated whole end-sector source claim. No small-index
census is needed for this extension. Cases with no finite multibranch point
remain the separately reviewed NODE_FREE consumer, not a deduction of
this delta inequality.

## 7. Checks, boundaries, and review

`check_extension.py` enumerates the necessary source diagrams at e=2..12
using the raw orbifold equations and every outer Hermite lattice, rather
than importing the symbolic G-case conclusions. It finds no assembly.
It also checks e=13..60 as calibration only. At e=40 (G=10,N=4), the
necessary equations admit 48 labelled assemblies at k=3,t=4,v=1. These
are not source realizations and are outside the proved e<=12 geometric
bound. This is a useful scope control: no universal G=10 cap exclusion
is claimed. The uniform G=1,2,5 proofs above, not the finite calibration,
justify their unbounded scope.
Independent local T(2,5) monodromy controls are in the parent checker;
the degree-five q=3 record is realizable locally, so no false local
nonexistence inference is used. A finite-jet local ring rank calculation
separately verifies delta=24 for the model (s^6,s^10+s^13).

The source cap/Bridge B dependency gates, and all signed peripheral
conventions, remain those stated in the parent. A fresh reviewer must
particularly check (5), the regularity of retained leaf fillings, the
multi-boundary integral homology argument and the literal j=3-to-delta
conversion. No review is claimed by this author. Neither shared-end R7,
row 8c, protected-rigid I>=2, every (4,10) level, nor unrestricted JC2 is
closed by this result. The proof uses the actual S3 of a plane source.

Primary sources checked for Section6:
- https://arxiv.org/pdf/math/0302224 (Lemma4.7 p.11; Corollary2.6 p.5).
- https://stacks.math.columbia.edu/tag/0BYA (degree-d plane genus).
