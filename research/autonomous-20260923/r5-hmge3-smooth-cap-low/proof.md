# Every mixed R5 source with at least three missing primes is excluded

23 September 2026. AUTHOR-PROOF; independent review required.
Owner: r5_hm2_t0_stein_low. Source base recorded in freeze.json.

## 1. Claim and removed hypothesis

Let X=C^2 -> Y -> C^2 be the actual finite normalization of a polynomial
Keller pair. Assume its complete nonproper curve is irreducible, with a
birational polynomial parametrization of coprime degrees 2<=r<s and the
non-special marked T(r,s) end. Let Y\X have H>=3 missing primes. Assume
Y is singular on at least one of these primes and smooth along at least
one other prime. Then no such actual source exists.

No bound is imposed on H, degree, normal indices, or quotient orders.
The reviewed BGV/ADM interface makes the missing primes disjoint A1s,
with at most one quotient singularity on each; thus the allowed total
number of singularities is arbitrary, but each is on a different prime.
We remove the exactly-two-prime hypothesis from the Luna-reviewed mixed
R5 exclusion. All-smooth sources are already excluded by the reviewed
R1--R3 composition and are not claimed as new progress here.

Theorem R supplies residue degree one and the identity action of the
same marked outer fibre at every corner. The new source bridge is the
simultaneous assembly with arbitrarily many finite quotient caps; the
new consumer needs only one smooth cap. If the source bridge fails
review, Sections 3--5 remain an explicit conditional consumer of that
marked trace. All-singular multiprime sources, special ends, reducible
nonproper curves, and unrestricted JC2 remain open.

## 2. One original source trace with all quotient caps

Use the exact dependencies pinned in freeze.json:

* Theorem R and its review in connector-20260923/y-normalizer-constraints:
  complete coprime irreducible source, arbitrary H, singular Y allowed.
* The mixed two-prime proof and fresh Luna review in
  autonomous-20260923/r5-hm2-t0-stein-low, especially the reconstructed
  source adapter and Stein embedding.
* BB1 Lemma S and its scoped review in
  coord-20260922/bb1-r5ii-multiprime-singular: the quotient cap slope.
* CAP_hM and its review, w7r3-r2-r3-multiprime-cap-adapter: simultaneous
  disjoint corner patches and one boundary-only collar. Its smooth-Y
  theorem is not substituted for a singular-Y theorem.
* The all-H Euler and transfer derivation and review in
  w7r3-r3-multiprime-stein-trace, with the singular correction derived
  anew in Section 3 below.
* The one-prime packet r5-positive-loss-max, Section 3 and Luna review:
  the larger-domain differentiably trivial Stein deformation.

Set g_i=1 at smooth primes and g_i>=2 at singular primes. At a singular
prime the local pair is 1/g_i(1,-e_i) with missing coordinate axis.
The compactification and boundary-only resolution preserve the actual
open X, while minimal resolutions at the finitely many singular points
are pairwise disjoint and away from the infinity collars. A common
resolution with P2_source supplies the boundary of the ORIGINAL X,
namely S3 bounding its source core W_X=B4. It is not a boundary selected
from an abstract surgery description.

Each missing A1 has one end. The same rational-tree boundary argument
as in CAP_hM separates its infinity corner from all others. Quotient
resolution adds a chain at its finite singular point and does not
identify any two corners or add a missing end. Thus all corners can be
handled in disjoint patches by one source flow and one target isotopy.
The finite number of patches places no restriction on H.

Theorem R gives rho(h)=id on all sheets for the positive regular fibre
of the actual T(r,s) exterior. The common marked collar keeps eta fixed;
in the ith corner eta=u_i^k_i w_i^e_i and h is the negative u_i-turn at
fixed eta. Its closed lift gives e_i|k_i and
h=(k_i/e_i)m_i-d0_i, with fibre degree one. This is the same target h
at every corner, not an arbitrary local longitude or JSJ fibre.

For each singular point, the invariant coordinate-torus split of its
lens link makes the complementary piece P_i a solid torus, with
meridian distance g_i from m_i. A smooth prime supplies the usual P_i.
The disjoint finite quotient neighborhoods and infinity collars cut the
single original source boundary into

    S3 = V0 union (union_i P_i).

V0 includes ALL retained fillings. The BB1 per-prime computation is
local on the disjoint closure of M_i: Q-adjunction with different
1-1/g_i, the Keller Jacobian order at its corner, and the quotient
orbifold Euler number give

    beta_i=a_i m_i-g_i h,      a_i e_i=g_i L-1,
    L=r+s,                    a_i>0.                       (1)

For g_i=1 this is smooth adjunction. Other closures are disjoint, so
they contribute zero to this adjunction computation. No bound on the
number of other singularities occurs. This is the same signed local
calculation passed in BB1 and in the mixed two-prime review.

Choose one small smooth disk on EACH M_i, avoiding all quotient points.
Its normal handle attaches to the same W_X. All handles are mutually
disjoint near attachment; the ith attaching knot is m_i pushed into
P_i, winding g_i about core(P_i). In particular, at a smooth prime it
is exactly that core. Capped pushed-in Seifert surfaces Sigma_i give
compact cycles. They can intersect one another, with intersection equal
to link pairing, but each meets M_i once and all other M_l zero times.
Consequently the actual Keller canonical divisor gives

    <c1,Sigma_i>=1-e_i.                                     (2)

Resolve ALL quotient points minimally in a strictly pseudoconvex normal
core of Y, chosen with the whole trace in its interior collar range.
Take a slightly larger resolved domain. Every compact analytic curve
in it is exceptional, since its image in affine Y is a point; every
exceptional component belongs to one of the minimal quotient chains,
none of which contains a (-1)-curve. The same Bogomolov--de Oliveira
construction used and checked in r5-positive-loss-max Section 3 applies
to this larger domain. It is not applied separately to disconnected
pieces. Its differentiable trivialization carries the entire inner
trace into ONE open Stein surface Z, with a collar margin. The homotopy
of complex structures preserves all Chern pairings (2), and the trace
intersection numbers persist. The number of disjoint exceptional
chains does not change any of these hypotheses.

## 3. Re-derivation of the all-H signed equations

Let A_1,...,A_t>=2 be the genuine cone orders of V0,
D=product A_l, and Pi=D product_i a_i. Cap fillings extend its fibration
over the original S3; hence the filled base is S2 and

    t + #{i:a_i>1} <= 2.                                    (3)

The two genuine orders, if both occur, are coprime. Retained fillings
have order one. With d=mu-sum_i e_i, the base orbifold equation is

    2-d-H-t+sum_l 1/A_l = mu*(1/r+1/s-1).

Thus mu*L/(rs)=2-H-t+sum_l 1/A_l+sum_i e_i. The actual signed
Euler number after the cap fillings is

    E=mu/(rs)-sum_i g_i/a_i.

Multiplying by L and using (1), EVERY singular correction cancels:

    L*E=2-H-t+sum_l 1/A_l-sum_i 1/a_i <0.

The Seifert S3 order formula gives Pi*|E|=1, so E=-1/Pi and

    L=Pi*(H-2+t-sum_l 1/A_l+sum_i 1/a_i).                    (4)

This derives the H-2 term; it is not an H=2 formula with relabelled
indices. Fibre-degree-one transfer on the same link exterior gives
sum_i m_i=(mu/(rs))*h after retained meridians die. Substituting (1),

    h=-Pi*sum_i beta_i/a_i.                                 (5)

Fix a smooth prime j, so g_j=1. Write its actual normal parallel as
m_j=lambda_j+n_j beta_j, where lambda_j is the Seifert longitude of
K_j=core(P_j). Since h=a_j m_j-beta_j, comparison of beta_j coefficients
in (5) gives

    n_j=(1-Pi/a_j)/a_j,
    e_j=(L-1)/a_j,       <c1,Sigma_j>=1-e_j.                 (6)

For i!=j comparison of beta_i coefficients gives the linking of the
CORE knots as -Pi/(a_i a_j). The actual ith normal attaching knot winds
g_i about its core, so

    Sigma_i.Sigma_j=-g_i*Pi/(a_i*a_j) !=0.                  (7)

This is an integer because Pi/(a_i a_j)=D product_{l!=i,j} a_l.
It proves Sigma_j is homologically nontrivial in Z, including when
n_j=0. A null-homologous compact cycle would pair zero with every
compact cycle in the same ambient surface. We do not assume that the
full trace form is nonsingular or that all its homology injects.

## 4. The actual smooth knot and adjunction

In the Seifert fibration of the actual S3, a core of order a_j>1 is an
exceptional unknot. If a_j=1 it is a regular T(p,+/-q) fibre, where p,q
are the genuine orders in (3), inserting 1 for absent orders. Thus
pq=Pi. The genus-one splitting of S3 gives this knot description, as
in the reviewed two-prime packet; chirality does not affect genus.
Capping its standard Seifert surface with the actual smooth handle
gives an embedded Sigma_j of genus 0 in the exceptional case, and of
genus (p-1)(q-1)/2 in the regular case.

Forstneric, Appendix Theorem II, applies in Z because (7) proves
nontriviality, and e_j>=1 gives |<c1,Sigma_j>|=e_j-1. It requires

    n_j+e_j-1 <= 2 genus(Sigma_j)-2.                         (8)

The primary statement and negative-square/sphere case were checked in
the preceding packet and its Luna review:
https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf .

## 5. Uniform contradiction, without a finite census

Every A_l>=2 implies t-sum_l 1/A_l>=0.

If a_j=1, its contribution to sum_i 1/a_i is one and the other H-1
contributions are strictly positive. Since H>=3, (4) gives

    L/Pi > H-1 >=2.

Equation (6) then gives n_j+e_j-1=L-Pi-1, while the right side of (8)
is Pi-p-q-1. Their difference is

    L-2Pi+p+q >0,

contradicting (8).

If a_j>1, put b=Pi/a_j>=1. From (4), H-2>=1 and the positive sum of
cap reciprocals give L>Pi=a_j*b>=b. Equations (6) give

    (n_j+e_j-1)-(-2) = (L-b)/a_j+1 >0.

The attaching knot is an unknot, so this again contradicts (8).
This covers every pattern in (3), including zero-square caps, and
proves the author theorem. No computation or bounded parameter search
supports the universal conclusion.

## 6. Scope and controls

The singular indices cancel in (4), but they remain in the actual
quotient caps and cross-pairings. We have not replaced singular handles
by their core knots; only the chosen SMOOTH handle uses the core genus.
This is why the same proof does not exclude all-singular sources.

Danielewski plane-open controls have genuine simultaneous caps but fail
the Keller divisor/slope identities (1)--(2). A collection of quotient
germs lacks the original common B4/S3 and its marked outer end. A
punctured-plane source lacks the S3 splitting and its order formula.
The C3 control has no four-dimensional source trace or Stein SURFACE
adjunction. No control is a proposed Keller counterexample.

The new review should separate the finite multi-singularity assembly
in Section 2 from the explicit conditional equations and consumer in
Sections 3--5. A gap in the former would leave the latter intact. No
formal encoding, arithmetic survivor count, or agreement between models
is being substituted for that source audit.
