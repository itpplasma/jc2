# Fresh review: generic (4,10), j=1, I=1 source star excludes e=2..9 (Lemmas H1, O')

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE (reviewer Claude Opus, fresh, not the author).
- OBJECT: bm1-r6b-generic-410-companion/proof.md sha256 b0e5c77d0b8ef0e6..., HEAD 7343ea8f (files untracked).
- SCOPE: actual plane Keller source, complete irreducible A1-normalized nonproper divisor (4,10), generic
  infinity j=1 (beta=9, a=19), I=1, finite multibranch point, reviewed marked-cap contract: no index e in 2..9.
- H1 PASS: det(h0,h_C)=mrs-a=1 from bridge B (2.2); order-of-h0 in Hermite lattice gives q=gcd(N,beta) | N.
- O' PASS: an ordinary one-boundary cover inside S3 has D = +-1 mod 10. Reconstructed by a second route (s.3).
- ORACLE: own pure-Python lattice enumeration in the (m0,l0) basis (review-opus/oracle.py, oracle.log) matches
  both author engines: the only H1 survivor is the e=9 star (k,t)=(1,2), and O' leaves 0 survivors.
- COMPOSITION (s.6): the inputs exist with the stated statuses (C410 Opus IPWS gives N<=17 at j=1, so e<=9; bb3 gives e<=4 at a2=19;
  NODE_FREE). The generic (4,10) I=1 cell empties if the coordinator repeats the j=5 composition check at j=1.
- NITS: O'(b) should allow the mirror T(2,-5) (fibre -10m+l); the conclusion is unchanged. The Sage label "old-lemma" already includes lattice orders.

## 1. Literal values and inputs (dependency closure)
Bridge B (Luna-reviewed) is stated for general a: a=ms(r-1)+beta, c_inf=m(r-1)(s-1)+(m-1)(a-1), B=ma-c_inf,
h_C|T0=a m0+m l0, h0|T0=rs m0+l0, and it needs gcd(m,beta)=1. At (m,r,s)=(2,2,5) with beta=10-j=9 this gives a=19,
c_inf=26 (=2g(J): the Alexander degree 8+18), B=12 and det=1. The bb3 Opus review (claim 3, repair R1) covers a2=19.
The star equations (1), (2), records and the ordinary even-degree lemma come from r6-c25-a17-e5 proof s.1-2 and
extension s.1-2 (Luna IPWS) and from r6-j5-cap-companion (Luna IPWS). None of them uses a beyond B. The one new application is the
cone/homology rule at A=12/G in {12,6,4,3}. I rechecked it from the Seifert H1 minors: cones (2,A) give torsion
gcd(A,2), so v=0 for even A; for odd A, v<=1; and b=0 is the rank condition. No unreviewed input is used for e=5,7 or for
gcd(e,12)<=2 at any e. My oracle finds no survivor for e<=60 with gcd(e,12)<=2 using the reviewed rules alone.

## 2. Lemma H1 (reconstructed)
Each Q_i meets C_* in one outer torus T over the splice torus T0 (reviewed star). T corresponds to a sublattice
Lambda of index L. h_C is central in pi1(cable space), so its order mod Lambda is the fibre degree N of C_*.
h0 is central in pi1(E0), so every cycle of h0 has the same length on the transitive companion orbit, namely n = ord(h0 mod Lambda).
Since (h0,h_C) is a basis (det 1), Lambda=<(ell,beta),(0,N)>, and n*h0 in Lambda means x*beta=0 mod N, so
n=ell*N/gcd(N,beta) and q=gcd(N,beta) | N. This is extension (5) with g0=gcd(ell,j)=1. Records: q=1 forces r=0
(E=-3, cones 2 and 5), i.e. ordinary, and q=2 admits no record (7r=6+E has no solution). Hence at e=6 (N=1) and e=8 (N=2) all edges are
ordinary, D=L, sum L=N(G+k)=2e forces k=G, t=1, and one ordinary edge of even degree 12 or 16 remains. It is excluded by
the reviewed lemma. My oracle tests lattice membership directly for every index-L sublattice in HNF and
reproduces this with no Hermite parametrisation.

## 3. Lemma O' (reconstructed twice)
(a) Reviewed: an ordinary edge has base degree 1 and h0 is a full D-cycle c. x and y lie in the centralizer <c> of c, so the image is
cyclic of order D and Q is the D-fold cyclic cover of E(T(2,5)), with lattice <D m0, l0>. In the basis (mu'=D m0, l0')
one has h0'=(10,D) (primitive when gcd(D,10)=1). The lift l0' is null-homologous in Q because the Seifert surface lifts.
(b) Q is Seifert over D^2(2,5), so its boundary is incompressible. Alexander's theorem then makes S3-Q a solid torus, so Q=E(K).
Seifert-fibred knot exteriors are torus-knot exteriors (Moser, Burde-Zieschang). The Seifert fibration of Q is unique,
so h0' is the fibre of E(T(2,+-5)), which has distance 1 from the meridian mu_K of K.
(c1) Author route: filling along mu' gives Sigma(2,5,D) with |H1|=1, so |p|=1 and D=|p-+10s|, i.e. D=+-1 mod 10.
(c2) My route, which avoids the branched cover: mu_K has distance 1 from the homological longitude l0', so mu_K=(1,b).
The condition Delta(mu_K,h0')=|D-10b|=1 then gives D=+-1 mod 10. The oracle confirms that D=3,7,13,17 have no solution
and D=9,11,19,21 do. Both routes agree. The standard facts used (Alexander torus theorem, classification of
Seifert knot exteriors, uniqueness of Seifert fibrations off the small exceptions) are correctly quoted.
Sanity check on the trefoil analogue: the rule D=+-1 mod 6 fits 5-fold (Sigma(2,3,5)=+1 surgery) and 7-fold (-1 surgery).

## 4. Index decision (independently replayed)
e=5,7: G=1, A=12, (k,t)=(1,1), ordinary of degree 2e, even. e=2: G=2, as at j=5. e=3,4: N=1 with H1.
e=6,8: H1 (s.2). e=9: (3,3,4), v=0, k in {1,3}. At k=3 there is only an ordinary edge of degree 18. At k=1, t=2 the solution is unique:
ells=(3,1), Q_1=(q,r,E,n,L,D)=(3,2,5,3,9,15) with beta=0, and Q_2 ordinary with n=L=D=3 and beta!=0. O' kills D=3. Oracle log:
reviewed-only survivors e=3:1, e=4:2, e=6:4, e=8:2, e=9:1 (the same as the author's count-only); +H1: only e=9's star; +O': 0.

## 5. Controls
- Abstract cover. The e=9 star with Q_2 the D=3 cyclic cover, which is the exterior of the order-3 fibre of Sigma(2,3,5), satisfies (1), (2), the records,
  gcd(D,10)=1 and H1. It fails only at O'(b), the embedding in the source S3=boundary of B^4. The plane enters exactly there.
- Curve-only data (control_curves.log: (2,9) with e=5 and (2,13) with e=7 at j=1; e=9 is the reviewed C410 (2,17) curve, not
  replayed here) has no source S3, cap or B, so it stops at s.2. C*xC, Danielewski, fold, Briancon and the 3D control
  (control-normalization.md) all lack the S3 source end or the Keller mate. No dimension-free step is used: H1 needs the
  plane-curve cable at infinity, and O' needs S3.

## 6. Scope limits
- Only e in 2..9 at j=1 and I=1 is proved. For e>=10 with gcd(e,12)>=3, H1 and O' are uniform but not exhaustively applied.
- I>=2, other types, depth>=2 and JC2 are not claimed. The cell-level corollary awaits the coordinator's composition check (s.6 of the proof).
- Replay: `timeout 120 python3 review-opus/oracle.py` (under 5 s). No git operations were performed.
