# R5 with two missing primes, exactly one singular: the smooth cap obstruction

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: r5_hm2_t0_stein_low. Base: cfc6e0915d2db4322cc1991bc7ce360f79e82db5.
The directory retains the first-checkpoint name; the proof covers every t.

## Claim and evidence boundary

Let X=C^2 -> Y -> C^2 be the actual finite normalization of a polynomial
Keller pair. Suppose its complete nonproper curve is irreducible, has a
birational polynomial parametrization of coprime degrees 2<=r<s, and has
the non-special marked T(r,s) end. Suppose Y\X has exactly two primes
M1,M2, with Y singular on M1 and smooth along M2. Then no such source
exists. There is no degree or ramification bound.

The reviewed BGV/ADM interface makes the missing primes disjoint A1s;
M1 has exactly one quotient point, of type 1/g(1,-e1), g>=2. Theorem R
supplies residue degree one and identity monodromy of the marked outer
fibre. The claim does not concern two singular missing primes, more than
two primes, special ends, or reducible nonproper curves.

The new consumer is the smooth cap alone. Its capped Seifert surface
violates Stein adjunction in every Seifert pattern. The source assembly
below also checks that the conditional row8c premise of BB1 H2 is supplied
by Theorem R in this exact coprime irreducible sector. If that assembly is
rejected, Sections 3--5 remain a conditional theorem from the simultaneous
H2 marked trace and its Stein embedding; they do not establish a general
row8c theorem. No authoritative status is changed here.

## 1. Source-pinned inputs and the outer fibre

The exact file hashes are in freeze.json.

* Theorem R, research/connector-20260923/y-normalizer-constraints/
  central_fibre_residue.md, Sections 1--2, and review-opus/review.md,
  Sections 1--3: for this complete actual source rho(h)=id on ALL sheets;
  every missing residue degree is one. Neither assertion assumes Y smooth.
* BB1, research/coord-20260922/bb1-r5ii-multiprime-singular/proof.md,
  Lemma S and H2, and review-opus/review.md: the cap slopes, Euler
  relation and simultaneous trace matrix, conditional on their source
  and fibre-degree-one inputs. Its review does not itself exclude H2.
* CAP_hM, research/coord-20260922/w7r3-r2-r3-multiprime-cap-adapter/
  proof.md and review-opus/review.md: common corner frame and simultaneous
  source ball. Its smooth-Y theorem is NOT invoked wholesale for singular Y.
  Its boundary-only construction is extended below; its smooth adjunction
  formula at M1 is replaced by BB1's quotient adjunction.
* research/autonomous-20260923/r5-positive-loss-max/proof.md, Sections
  2--3, and review-luna/review.md: quotient cap, actual smooth normal trace,
  and differentiably trivial Stein deformation of a larger resolved domain.

Here h is the positive regular fibre of the actual outer T(r,s) exterior.
The marked-collar repair (03, in slack-one-445e31a3-astra) identifies that
fibre with a negative u-turn at fixed eta in EACH corner, with
eta=u^k w^e. Its target isotopy is one isotopy, fixes eta, and is lifted
using disjoint corner patches. It introduces no extra eta twist. Every
singular point of Y is finite, so these patches and the whole comparison
collar are smooth. Nothing in this boundary-only isotopy uses smoothness
at the finite quotient point.

Theorem R says precisely that this h lifts closed at every sheet, rather
than merely that some unmarked central class does. On the corner torus a
negative u-turn at fixed eta changes w by exp(2*pi*i*k/e), so closure gives
e|k. The lift has fibre degree one and class h=(k/e)m-d0 in the corner
basis. Thus BB1's row8c input is supplied at both primes. This argument
uses the single torus-knot exterior of the COMPLETE nonproper curve;
it makes no inference about JSJ fibres in a reducible or cabled end.

## 2. The simultaneous actual trace and signed data

Resolve the quotient point minimally. The exceptional chain is attached
to the strict transform of M1, disjoint from M2 and the infinity collar.
The boundary of the original plane is still the boundary of a common
resolution with P2_source; take its core W_X=B4. Boundary-only blowups
and the common marked collar give one source decomposition

    S3 = V0 union P1 union P2.

Retained fillings are included in V0. P2 is the smooth cap solid torus.
P1 is the quotient-axis complement in the lens link: split the invariant
coordinate solid tori in S3 under (u,c)->(zeta*u,zeta^(-e1)*c).
The quotient of the complementary solid torus is a solid torus P1;
its meridian beta1 has distance g from the normal meridian m1.
The source sphere is the incoming boundary, not an inferred outgoing
surgery sphere.

Put L=r+s, g1=g, g2=1. Let beta_j be the meridian of Pj and h the
closed fibre from Section 1. BB1's reviewed per-corner quotient
adjunction gives

    beta_j = a_j m_j - g_j h,
    a1*e1=g*L-1,       a2*e2=L-1,       a1,a2>0.

For clarity its singular modification is explicit: with Mbar_1^2=-b,
Q-adjunction gives e1*b=A+1+1/g; the corner Jacobian gives A=k-L-1;
and the cap meridian is g*d0-g*b*m1. Substitution gives the displayed
slope. At M2 the same computation has g2=1. No smooth adjunction formula
is applied through the quotient point.

Choose disjoint small disks on the regular portions of M1,M2. Their
normal disks attach two actual two-handles to the SAME W_X. The first
attaching circle is m1 pushed inside P1, a winding-g cable of core(P1).
The second is core(P2), denoted K2, with normal parallel m2. Both handles
and the source ball miss the quotient point. A Seifert surface for each
attaching knot, pushed into B4 and capped by its handle, gives classes
Sigma1,Sigma2. They need not be disjoint: their intersection records
linking. Each surface meets its own missing prime once, and the other
prime zero times. Therefore the actual Keller divisor of dP wedge dQ
supplies <c1,Sigma_j>=1-e_j.

Let A1,...,At be the genuine cone orders of V0, D=product A_i (empty
product 1), and Pi=D*a1*a2. Filling caps extends its fibration to S3,
so the base is S2 and

    t + [a1>1] + [a2>1] <= 2.

The BB1 H2 Euler/base calculation, with the slopes just proved, gives

    L=Pi*(t-sum(1/A_i)+1/a1+1/a2).

The transfer equation [h]=-Pi*(beta1/a1+beta2/a2) is on this same link
exterior. Substituting m_j=(beta_j+g_j*h)/a_j gives the needed entries
of the actual trace form:

    n2=Sigma2^2=(1-D*a1)/a2,
    Sigma1.Sigma2=-g*D,
    <c1,Sigma2>=1-e2,           e2=(L-1)/a2.                (H)

These signs use the complex source orientation and BB1's meridian
conventions; reversing a knot orientation cannot change n2 or |c1|.
No formula for the singular cable genus is needed.

To place the whole trace in a Stein surface, take a strictly
pseudoconvex normal core of Y containing both handles and its source
ball, using |P|^2+|Q|^2 plus a small affine-embedding perturbation.
Minimally resolve its quotient point in a slightly larger domain.
Every compact complex curve is exceptional, since its image is compact
in affine Y; minimal resolution has no exceptional first-kind curve.
The reviewed Bogomolov--de Oliveira construction in the one-prime packet
Section 3 gives a differentiably trivial Stein deformation of the larger
domain. Transport the entire inner trace, with a collar margin, into
that open Stein surface Z. Homotopy of complex structures preserves its
Chern pairings. This argument has no restriction on the number of the
finitely many disjoint normal handles. It proves an actual embedding,
not that a surgery boundary happens to bound some Stein filling.

## 3. The smooth attaching knot

The filled fibration on the actual S3 has at most two genuine exceptional
orders. Separating the two marked exceptional locations gives a genus-one
splitting. Each exceptional core is an unknot; a regular fibre is a
T(p,+/-q) knot, where p,q are the two orders, replacing an absent order by
1. Its standard Seifert surface has genus (p-1)(q-1)/2. This is precisely
the geometric knot calculation in the reviewed P2 packet, Section 5;
only the singular handle has changed here, not K2's position as a fibre.
Signs of chirality do not change these genus bounds.

For t=0, an even more direct check applies: V0 is an oriented circle
bundle over the annulus, hence T2 times an interval. Filling its other
boundary by P1 leaves a solid torus. Consequently K2 is the core of one
side of a genus-one splitting of the actual S3 and is an unknot.

Capping these Seifert surfaces with the smooth handle produces smooth
embedded closed surfaces Sigma2 of the stated genus in Z. All numerical
pairings remain (H).

## 4. Adjunction excludes every pattern

Forstneric, Stein domains in complex surfaces, Appendix Theorem II,
printed p.91 (PDF p.15), states for an embedded homologically nontrivial
closed oriented surface S in a Stein surface:

    S^2 + |<c1,S>| <= 2 genus(S)-2.

The primary theorem and its negative-square/sphere discussion were read:
https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf .
We have e2>=1, so |<c1,Sigma2>|=e2-1.

* t=0: D=1 and L=a1+a2. K2 is an unknot, and
  n2=1-e2. Thus n2+|c1|=0. If e2>1 its nonzero square makes Sigma2
  essential in Z. If e2=1, its pairing Sigma1.Sigma2=-g is nonzero,
  so it is essential even though n2=0. Adjunction would require 0<=-2.
* t=1, sole order A>=2, a2>1: the order count forces a1=1. K2 is
  an exceptional core, hence an unknot. We have
  L=2*A*a2-a2+A and n2=(1-A)/a2 !=0. Hence Sigma2 is essential,
  and n2+e2-1=2*(A-1)>0, again contradicting the sphere inequality.
* t=1, a2=1: K2 is regular, of type T(A,+/-a1), with a1=1 allowed.
  L=2*A*a1-a1+A and n2=1-A*a1 !=0. Its capped genus is
  (A-1)*(a1-1)/2, while

      n2+e2-1=(A-1)*(a1+1)
                  > (A-1)*(a1-1)-2.

* t=2, orders A,B>=2: the order count forces a1=a2=1. K2 is regular
  T(A,+/-B), L=4*A*B-A-B, and n2=1-A*B !=0. Its capped genus is
  (A-1)*(B-1)/2, while

      n2+e2-1=3*A*B-A-B-1
                  > (A-1)*(B-1)-2.

There are no t>=3 cases. In each nonzero-square case essentiality holds
in the ambient Z itself: a null-homologous compact surface pairs zero
with every compact cycle, including itself. The same observation proves
the zero-square case using Sigma1. This completes the author proof.

## 5. Controls, novelty and remaining boundary

The smooth-cap consumer replaces the unresolved BB1 cable-sphere search.
It removes the hypothesis t=0 from the initial checkpoint and needs no
Floer trace theorem, cabling tau formula, finite search, or assumption
that the whole trace form is nonsingular. In particular, n2=0 is handled
by actual off-diagonal linking, not by silently omitting e2=1.

The affine Danielewski plane-open controls satisfy much of the cap
geometry but not the Keller divisor/slope identities (H); their Chern
and framing values therefore do not force the displayed violations.
A quotient germ alone has neither the common source B4 nor the actual
outer slopes. A punctured-plane source lacks the S3 splitting. The C3
control has no 4-dimensional handle trace or Stein surface adjunction.
These delimit the implication; none is claimed as a Keller counterexample.

The only new source application beyond already scoped reviews is the
explicit assembly in Sections 1--2: the same outer h discharges the
conditional H2 fibre premise, and the finite singularity is replaced by
its quotient cap while both smooth normal handles are preserved. Review
must audit that assembly separately from the elementary consumer. General
R5 with two singular primes or more primes, R6, R7 and JC2 remain OPEN.
