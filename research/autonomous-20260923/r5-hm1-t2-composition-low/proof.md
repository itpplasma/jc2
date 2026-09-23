# One-prime singular R5: the two-cone sector is excluded

23 September 2026. AUTHOR-PROOF, pending fresh independent review.
Owner: r5_hm1_t2_composition_low. Base cfc6e0915d2db4322cc1991bc7ce360f79e82db5.

## Claim and source contract

Let F:X=C² -> C² be a noninvertible Keller pair and pi:Y -> C² its
actual finite normalizer, with the original X open in Y. Assume the
complete nonproper curve C is irreducible, with a birational polynomial
normalization of coprime degrees 2<=r<s and its marked non-special T(r,s)
end. Assume Y\X has exactly one prime M, and Y is singular. Let V0 be
the actual lifted exterior after all retained tubes have been filled.
Assume its pulled-back Seifert structure has two genuine cone orders
A,B>=2 (t=2).

**Theorem.** This source sector is impossible, at every degree and every
positive loss. Residue degree one is supplied by reviewed Theorem R;
no smoothness of Y is assumed. Together with the separately reviewed
t<=1 exclusion this closes the one-prime singular sector at this exact
non-special coprime marked-end contract. Several missing primes, special
infinity, reducible C, and unrestricted JC2 are not settled here.

This is a composition of the conditional w9r1 Theorem T2, its scoped
review, Theorem R, and the reviewed embedded-trace Stein/MPV adapter
in r5-positive-loss-max. Its new checkpoint is the exact identification
of the fibre used by Theorem R with the fibre required by T2, followed
by discharge of T2's remaining analytic and knot-theoretic inputs.
The carrier never changes from this Y with its marked original plane.

## 1. Fibre degree one on the actual end torus

Use central_fibre_residue.md §1 and its independent review §1. The loop
h_t is the positive regular fibre of the exterior of the COMPLETE
T(r,s) end. Its action on every sheet is identity, including missing
sheets. The proof uses centrality, exterior surjectivity and chi(X)=1;
it does not require smooth Y. The same theorem gives f(M/C)=1.

Take a sufficiently large end circle avoiding every singular point of Y
and every finite exceptional value. The normal boundary torus T_t here
is isotopic through the actual end collar to the boundary of a tubular
neighborhood of the T(r,s) knot. Its fibre is precisely h_t, up to
based conjugacy. It is not a fibre of an arbitrarily selected JSJ piece.
The missing torus T above it is connected of degree e, the normal index,
since f=1. A regular fibre closes after one turn on every sheet because
rho(h_t)=id. Thus its primitive lift h maps to h_t with degree one.
The positive normal meridian m_M maps to e m_t. Covering intersection
numbers give

    e (m_M . h) = (e m_t) . h_t,  hence |m_M . h|=1.       (1)

Here |m_t.h_t|=1 is the unit longitude coefficient of a coprime torus
knot's regular fibre. This proves the E1 premise directly on the actual
marked torus, without an assumption about the finite quotient point.
In a corner basis where the lifted fibre is written
h=(k/e)h0-d0 with h0=m_M, its integrality equivalently forces e|k.
There is no transfer from a local cusp fibre or from a different link.
This is the precise row8c premise needed here; general row8c is unused.

## 2. Original source, quotient piece, and signed Euler data

The reviewed singular chart gives M=A¹ and one quotient point
1/g(1,-e), g>=2, gcd(g,e)=1. Splitting its lens link by the two coordinate
tori shows that the complementary piece P_M is a solid torus and the
normal meridian m_M has distance g from its meridian beta. The actual
compactification comparison gives

    S³ = boundary B⁴ = V0 union_T P_M,
    boundary W_Y = V0(m_M).

These are the same marked pieces as in w8r3 §§1–3 and the reviewed
r5-positive-loss-max §2. Put K'=core(P_M), with Seifert longitude lambda.
Orient it so that

    m_M=x beta+g lambda,   h=c beta+d lambda,
    |xd-gc|=1,            rs x=mu c.                     (2)

The transfer identity in (2) is integral transfer of [h_t]=rs[m_t];
every retained meridian dies after its actual retained filling. The
missing meridian has coefficient one, because degree e divided by its
meridian index e is one. In particular x,c are nonzero, and d=0 would
make the determinant have magnitude g|c|>=2, so d is nonzero as well.

We reconstruct the sign rather than choosing it. A Seifert filling of
this source S³ has Euler number -1/(cd): two oriented parallel regular
fibres have linking cd. The target positive fibration has Euler number
-1/(rs). Pullback with base degree mu and fibre degree one gives

    E(boundary W_Y)=-mu/(rs)=-x/c.                      (3)

One can compute (3) with rational sections: remove small disks about
exceptional and branch values; lift a section over the remaining base;
sum the boundary rotation defects. Their sum is multiplied by the base
degree, and divided by the fibre degree. This is the Euler pullback
rule of Jankins–Neumann Theorem 3.3, already primary-QC in w10r1.
At an omitted or retained regular branch fibre, the local map is
(theta,z)->(theta,z^a), with a=e or 1. A radial section extends with
zero extra twist; hence regular branching introduces no correction.
All of this occurs on smooth outer boundaries, away from the quotient
point. It also reconstructs the branched extension used in T2's review.

For fillings by beta and m_M, the absolute Euler change is
Delta(beta,m_M)/(|beta.h| |m_M.h|)=g/|d|. In a section/fibre basis this
is just the difference of the two rational filling coefficients.
Combining with (3) gives

    |1-xd|=g|c|=|xd-delta|, delta=xd-gc in {1,-1}.

Since xd!=0, delta=-1 is impossible; hence xd-gc=1.
For t=2, the Seifert knot exterior V0 in S³ is the exterior of
T(A,epsilon B), gcd(A,B)=1, epsilon=±1. Its cabling fibre has
|d|=1, c=epsilon AB after fixing d=1. This orientation is compatible
with g>0: indeed if d=-1, the equation x=-(gc+1) would make x/c<0
because g>=2 and |c|>=1, contrary to (2). Thus

    c=epsilon AB, d=1, x=1+epsilon gAB.                (4)

Each lifted cone order divides r or s: lifting an order-r solid torus
with fibre degree one gives core degree k and cone order a with ka=r.
Retained fillings add regular fibres, since their degree-one meridian
and degree-one fibre generate the target torus lattice. Consequently
r+s>=A+B. If both A,B divide the same degree, coprimality gives AB
dividing that degree and AB>A+B; otherwise the inequality is immediate.
Riemann–Hurwitz on the closed base sphere gives

    mu(1/r+1/s)=e-1+1/A+1/B.                            (5)

Indeed the three special target values have respectively the usual
cone corrections and mu-e+1 preimages at the missing regular branch
value. No finite branch of C has been discarded in obtaining the end
cover or the original source boundary.

## 3. Actual cable trace and the Stein inequality

Choose a smooth point of M away from the quotient point. Its actual
normal disk gives a two-handle attached to the marked B⁴. Its attaching
circle is m_M on boundary P_M, hence the (g,x)-cable of K'. Parallel
normal disks give the torus framing

    n=gx !=0,    <c1,Sigma>=-(e-1).                     (6)

The second equality follows from div(dP wedge dQ)=(e-1)M on Y_reg and
the capped Seifert surface meeting M once. The trace and Sigma avoid
the quotient point; resolution preserves them and their framing.

Import exactly r5-positive-loss-max §3 and its fresh Luna review: take
a slightly larger minimal resolved strictly pseudoconvex domain, deform
it differentiably trivially to Stein by Bogomolov–de Oliveira, and carry
the actual trace through the same collar into its interior. This step
does not use V0 being a solid torus; it uses the smooth common V0 face,
the quotient singularity away from the trace, and the actual B⁴/normal
disk construction just exhibited. No RP³ filling classification is used.
Choose a small standard Stein ball inside the trace zero-handle and a
large Stein level containing the trace. Cut the canonical nonzero
Spin-c cobordism map at N=S³_n(K_cap). Because n!=0, H¹(N;Z)=0, so
there is no Spin-c extension ambiguity. Nonvanishing of the composite
implies nonvanishing of the trace map. MPV Theorem 3.1 therefore gives

    gx+e-1 <= 2 tau(K_cap).                              (7)

This applies to an embedded smooth trace in the Stein ambient surface;
it does not assume that the trace itself is Stein or Runge. The adapter
and its application to (6) retain the reviewed scope and same carrier.

## 4. Positive braid input and contradiction

Let q=gAB+epsilon>0 and P=T(A,B)_(g,q). The cable of the positive
A-strand braid with writhe w=(A-1)B is made by g blackboard parallels
and then q-gw=gB+epsilon positive twists on one bundle. This integer
is positive. The result is a positive braid on gA strands with

    L=g²(A-1)B+(g-1)(gB+epsilon)

crossings. It is a knot, since gcd(g,q)=1, with

    2 genus(P)=L-gA+1
              =g(A-1)(B-1)+(g-1)(q-1).                (8)

The positive braid's canonical surface is the strongly quasipositive
surface. Hedden, arXiv:math/0509499v1, printed p.3, Theorem 1.1,
was read at primary theorem level on 23 September 2026: a strongly
quasipositive knot has tau=g4=genus. The same page explains positive
braids are strongly quasipositive and records the mirror sign for tau.
Source: https://arxiv.org/pdf/math/0509499v1 . This is the precise
general statement used; Livingston's original more restricted wording
is not silently substituted. The standard positive braid genus count
and the actual cable identification are also independently checked in
the existing w9r1 Burau/Alexander oracle, not inferred from this citation.

If epsilon=+1, K_cap=P and n=g(gAB+1). Equations (7)–(8) reduce to

    e-1 <= -g(A+B),

impossible. If epsilon=-1, K_cap is the mirror of P with q=gAB-1.
Equations (7)–(8) reduce to e<=g(A+B)-1. Meanwhile (2), (4), (5) give

    AB(e-1)+A+B=(r+s)(gAB-1)
                         >=(A+B)(gAB-1).

Using the upper bound for e forces AB<=A+B, or (A-1)(B-1)<=1,
contrary to coprime A,B>=2. This proves the theorem.

## Controls, scope, and evidence

The local quotient control has the lens torus but not the marked
source B⁴ and complete target T(r,s) exterior. The finite f>1 controls
in Theorem R have source Euler characteristic zero, so the all-sheet
identity in §1 fails exactly there. The Danielewski plane-source control
has no plane target end supplying (2) and (3). The C³ normalization
control has S⁵ rather than an oriented knot-trace problem in S³.
Thus the decisive property is two-dimensional, not a dimension-free
Euler slogan. Anonymous passports and partial link pieces do not meet
this source contract.

No new computation is required for the universal implication. Existing
T2 author and review arithmetic oracles test its algebra; the Burau
part supplies an independent finite behavioral check of cable identity.
Those computations cannot establish the actual source geometry.
First claimed gap: none in the displayed sector, pending fresh review.
If any source collar input is withheld, §§2–4 remain the explicit
conditional T2 consumer of that marked boundary and trace. General
row8c and all other residual source sectors remain open.
