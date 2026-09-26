# Generic (4,10), j=1: the S3 source star excludes every index e=2..9

- CLAIM: an actual plane Keller source with a complete irreducible A1-normalized nonproper divisor of degrees
  (4,10), generic infinity j=1 (a1!=0, a2=19), I=1 and a finite multibranch point has no normal index
  e in 2..9. With C410 (e<=9) and the node-free theorem this empties the generic (4,10) I=1 cell.
- STATUS: AUTHOR-PROOF (fresh review required); star arithmetic EXACT-COMPUTATION-SCOPED, two engines.
- BASE: 6ec31595 (origin/main afb7c112 only closes special j=5). Written in the harness-assigned `bm1-` dir.
- CELL: FA/18 R6(b)(ii), generic (4,10), I=1, e in 2..9 (FA/18 lists e=2 as smallest; see s.1).
- MECHANISM: the reviewed j=5 source-star equations with B=12 (not 8), plus two new j=1 facts: the
  fibres h0,h_C on the companion torus are a basis (det=j=1), so every companion edge has q | N
  (s.3); and an ordinary one-boundary cover of E(T(2,5)) inside S3 has degree = +-1 mod 10 (s.4).
- DEPENDS-ON: bb3 review-opus s.1, s.3 (I=1 entrance, CAP-SI, e<=4 at all a2 in 1..19);
  w7r3 CAP-SI; bridge-B s.1-3 with Luna review; r6-c25-a17-e5 s.1-2 and extension s.1-4 (star, records,
  Hermite form); r6-j5-cap-companion-low (Luna IPWS); C410 + entrance (5) (Opus IPWS) for e<=9 only.
- CONTROLS: curve existence fails at s.2 line 1 (control_curves.log). Abstract cover fails at s.4 step (b).
  C*xC and 3D control fail at s.1 (no S3 source end). Danielewski, fold cusp, Briancon, RK fail at s.1 (s.7).
- FIRST GAP: fresh review of Lemma H1 (s.3) and Lemma O' (s.4). O' quotes Alexander's torus theorem,
  Moser/Burde-Zieschang (Seifert knot exteriors in S3 are torus-knot exteriors; the fibration of D2(2,5) is
  unique) and Milnor (branched covers of T(2,5) are Sigma(2,5,D)). They are standard but not rechecked here.

## 1. Source, entrance, and why e=2,3,4 are already out at j=1

The carrier is the one in r6-j5-cap-companion-low s.1: R=C[P,Q] in S=C[x,y], actual normalizer Y, source
boundary S3, I=1 entrance mu=2e, smooth Y, one missing M=A1 of residue degree one, and a finite (2,2e-1)
branch. The CAP-SI cable is J=C_(2,a)(T(2,5)), a=20-j. The bb3 Opus review s.3 (iii)-(iv) excludes
e<=4 at every level a2 in {1,3,...,19}, and a2=19 is j=1. So FA/18's "smallest e=2" is stale and
the smallest open index at j=1 was e=5. The star below also rederives e=2,3,4 (s.5), as a cross-check only.

## 2. Literal j=1 cap values (checkpoint arithmetic)

Bridge B (2.1)-(3.3) with m=2, (r,s)=(2,5), a=19:

    c_inf = 2g(J) = 2*1*4 + 18 = 26,    B = m*a - c_inf = 38 - 26 = 12,
    pi_*(lambda) = -ell_1 - 26 m_1,  pi_*(m_M) = e m_1,
    G = gcd(e,12), N = e/G, A = 12/G,  h_* = A m_M - N lambda.              (2.1)

Calibration: the same code gives (a,c_inf,B)=(15,22,8) and (17,24,10), the reviewed j=5 and j=3 values.
Both engines agree: the sympy writhe plus the Alexander-product degree, and a Sage `Link` Alexander
polynomial of (s2 s1 s3 s2)^5 s1^9 (span 26). On the companion torus T0, (2.2) gives
h_C = 19 m0 + 2 l0 and h0 = 10 m0 + l0, so det(h0,h_C) = mrs - a = j = 1.

The star equations carry over verbatim from r6-j5 s."cable equation" and s."All companions". Only B
changes, and the companion T(2,5), the cable base (an annulus with one order-2 cone) and m=2 do not
depend on a. Here b is the base genus, t the outer count, v the inherited order-2 cones and k the retained
tori on C_*:

    4b + 2(t-1) + v = G - k,   0<=k<=G,   D_* = N(G+k),                     (1)
    H1(filled C_*) = Z^t  =>  b=0; v=0 if A even; v<=1 if A odd,
    L_i = N*ell_i, sum ell_i = G+k, D_i = n_i(q_i+r_i), sum D_i = 2e,         (2)
    7 r_i = 3 q_i + E_i, E_i in {10,5,2,-3}   (records (1,0,-3),(3,2,5),(4,2,2),(6,4,10),(8,3,-3),...).
    Ordinary edge (r=0, so q=1): connected one-boundary cover of degree D, gcd(D,10)=1.  [reviewed]

## 3. Lemma H1 (j=1 Hermite rule): every companion edge has q_i | N

On an outer lifted torus T of C_*, H1(T) is a sublattice Lambda of index L in H1(T0), and h_C has
order exactly N modulo Lambda, since C_* has fibre degree N (bridge B (3.2)). Because det(h0,h_C)=1,
(h0,h_C) is a basis, and Hermite form gives Lambda = <ell*h0 + beta*h_C, N*h_C>, 0<=beta<N, L=N*ell.
The companion fibre degree n is the order of h0 mod Lambda: n*h0 = x(ell,beta)+y(0,N) forces
x = N/gcd(N,beta). So

    n = ell*N/gcd(N,beta),   q = L/n = gcd(N,beta),   hence q | N.          (3)

This is the j=1 case of extension.md (5), whose factor g0=gcd(ell,j) is 1 here. For every N and ell
used below, a brute-force lattice order (sympy) and a Sage quotient-module order agree with (3).
Records with q=1 have r=0 (3+E in {13,8,5,0}). No record has q=2.

## 4. Lemma O' (ordinary covers inside S3): D = +-1 (mod 10)

Let Q be an ordinary edge: base degree 1, fibre degree D, one boundary torus, Q inside S3.
(a) By the reviewed argument, h0 acts as a full D-cycle c and x, y act as powers of c. The image is
    cyclic, so rho factors through H1(E0)=Z and Q is the D-fold cyclic cover of E(T(2,5)).
    Lifted peripheral lattice: <D m0, l0>, mu' = D m0, h0' = (10, D) in that basis, so Delta(mu',h0') = D.
(b) Q is Seifert over the disk with cones 2 and 5. So it is not a solid torus and dQ is incompressible.
    By Alexander's torus theorem the closure of S3-Q is a solid torus, so Q = E(K) for a knot K in S3.
    Seifert-fibred knot exteriors are torus-knot exteriors, so Q is homeomorphic to E(T(2,5)) by some
    phi. The fibration is unique up to isotopy, so phi(h0') = +-(10 m + l).
(c) Filling Q along mu' gives the D-fold cyclic branched cover, with |H1| = |Res(Phi10,(t^D-1)/(t-1))|.
    That is 1 when gcd(D,10)=1 (both engines, D=3..19). Write phi(mu') = p m + s l. Then |p| = |H1| = 1, so
    D = Delta(mu',h0') = |p - 10s| = |10s -+ 1|, which is 1, 9, 11, 19, 21, ...
Hence D = 3, 7, 13, 17 (allowed by gcd(D,10)=1) cannot occur. Example: Q for D=3 is the exterior of the
order-3 fibre of the Poincare sphere Sigma(2,3,5), which is not a knot exterior in S3.

## 5. Decision of every index (checkpoint e=5 first)

**e=5 (checkpoint).** (G,N,A)=(1,5,12). A is even, so b=v=0 and (1) reads 2(t-1)=1-k, with the only
solution k=1, t=1. Then D_*=5*2=10=2e: all sheets lie in C_*, and the single companion has L_1=D_1=10.
So r_1=0, and Q_1 is an ordinary one-boundary cover of degree 10. That is even, which the reviewed
lemma already forbids (gcd(10,10)!=1). **Excluded.** Only B=12 is needed here, not s.3 or s.4.
Explicit S3 star equations at e=5: C_* has base degree 2, M-lift of base degree 1 and fibre degree 5,
one retained torus of degree 5, an order-2 cone of local index 2, and a missing cone of order 12.
Q_1 has L=D=10, n=10, q=1, r=0, and a2=a5=1 would force 10 coprime to 10. Contradiction.
**e=7.** (1,7,12): identical, Q_1 ordinary of degree 14, even. Excluded. The same argument works for
every e with gcd(e,12) in {1,2}: G=2 gives A=6, (k,t)=(2,1) is even-ordinary and (0,2) has
sum D=2e > 5e/3.
**e=6.** (6,1,2): N=1, so every q_i=1 (Lemma H1) and every edge is ordinary with D_i=L_i. Then
sum L = 6+k = 12 forces k=6, and (1) gives t=1: one ordinary edge of degree 12, even. Excluded.
(Without H1 four count-only configurations survive, e.g. t=2 with records (3,2,5) n=1 and an ordinary edge of degree 7.)
**e=8.** (4,2,3): q_i | 2 and no record has q=2, so every edge is ordinary. sum L = 2(4+k) = 16
forces k=4, and (1) gives t=1, v=0: an ordinary edge of degree 16. Excluded. (Two survive count-only.)
**e=9.** (3,3,4): b=v=0 and k in {1,3}. For k=3, t=1: q=1 gives an even ordinary edge of degree 18, and
q=3 gives D=30 != 18. For k=1, t=2 we have ell_1+ell_2=4, and an edge with q=3 has n=ell, D=5ell,
while an edge with q=1 has n=3ell, D=3ell. The condition sum D=18 has the unique solution
(ell_a,ell_b)=(3,1): Q_1 = record (3,2,5), n=3, L=9, D=15; Q_2 ordinary with n=3, L=D=3, beta!=0.
This is the unique star surviving the reviewed lemmas plus H1. C_* monodromy exists (24 triples in S4:
in (3,1), cone (2,2), out (3,1)). Lemma O' kills Q_2, since D=3 is not +-1 mod 10. Excluded.
**e=2,3,4** (cross-check of the reviewed exclusion): N=1, all edges are ordinary, and there is one edge of
degree 2e, which is even.

Both engines return 0 survivors for every e in 2..9. The only survivor after the reviewed lemmas plus H1
is the e=9 star above (star_sympy.log, star_sage.log).

## 6. Consequence and composition (needs a coordinator check, as for j=5)

Generic (4,10), I=1, j=1: multibranch sources have mu=2e with 2<=e<=9 [entrance (5) + C410, Opus IPWS];
e<=4 [bb3, Opus IPWS]; e=5,7 [s.5, uses only B=12 and reviewed lemmas]; e=6,8 [needs H1]; e=9 [needs H1
and O']; node-free complement [NODE_FREE, IPWS]. If fresh review passes s.2-s.5, the generic (4,10) I=1
cell of R6(b)(ii) is empty. Implication retired: none. What is new is that e=6,8,9 fall to peripheral
data (distance 1 fibres) and embedding data, not to counts.
Uniformity: e=5,7 and every e with gcd(e,12)<=2 at j=1 follow for all e without C410. H1 and O' are
also uniform, but here they are only applied to e<=9.

## 7. Controls (where each fails)

- Curve existence. control_curves.sage (C410 oracle, p=t^2+t^3+t^4) finds birational (4,10) curves with
  a1!=0 (j=1) and branches (2,9), e=5, and (2,13), e=7. The reviewed C410 (2,17) curve has j=1, e=9.
  They fail at s.2 line 1: a curve has no source S3, cap orbit S_M or B. Any argument from curve data alone stops there.
- Abstract-cover control. The e=9 star in s.5 exists abstractly: C_* monodromy exists, and Q_2 is the
  exterior of the order-3 fibre of Sigma(2,3,5). It passes (1), (2), the records, gcd(D,10)=1 and H1. It fails
  only at Lemma O'(b), the S3 embedding. The route-ledger Stein-trace control Y=A2 u A1 fails at s.1
  (disconnected, no S3 star). The e=6 count survivors pass every count and fail only at H1.
- C*xC pairs. W_X is not B^4, so there is no S3 source end. Fails at s.1 (CAP-SI A4).
- 3D control (docs/control-normalization.md). The nonproper set is a surface with no plane-curve Puiseux,
  approximate-root or S3-star data. Fails at s.1 to s.2. No dimension-free implication is asserted: the
  argument uses plane Puiseux data (the CAP-SI cable), S3 = the boundary of B^4, and embedded 3-manifolds.
- Danielewski etale maps A2->Y_(l+1). The target is not C^2 and the omitted set is a point, with no (4,10)
  divisor or cap. Fails at s.1.
- Fold cusp W=(z^3+wz,w). It is not etale, so it has no Keller source or I=1 entrance. Fails at s.1.
- Briancon. There is no mate, so no Keller pair. Fails at s.1. RK maps are real or non-plane-A1 carriers,
  with no complex A1 normalization. Fail at s.1.

## 8. Replay

`timeout 120 python3 star_sympy.py` gives star_sympy.log. It covers the writhe and Alexander c_inf, B, det, a
brute-force lattice n, count, H1 and O' filters, and resultants. `timeout 120 sage star_sage.sage` gives
star_sage.log, with a different code path: Link Alexander polynomial, quotient-module orders from the
(m0,l0) lattice, Euler-characteristic piece enumeration, the cyclic-cover distance, and the S4 monodromy.
`timeout 120 sage control_curves.sage` gives control_curves.log. Every run takes under 60 s.
