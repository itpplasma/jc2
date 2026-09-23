# Independent review: R6(b) special (4,10), I=1, a2=17, e=5, mu=10 marked-end exclusion

- CLAIM REVIEWED: connector AP `research/connector-20260923/r6-c25-a17-e5/proof.md`. No plane Keller source
  at the literal smooth one-prime, residue-one marked-cap contract has mu=10, e=5 and target end J=C_(2,17)(T(2,5)).
- VERDICT: **INDEPENDENT-PASS-WITH-SCOPE** (sections 1-5 as stated. The section-6 source application inherits upstream scopes.)
- BASE: HEAD beb26c00. Author commits eef6a5fb, e2db18af, cc2bcda6. sha256 proof.md f1f80297..aa6, check_c25_e5.py f39b60e4..a47.
- CELL: FA/13 RED R6(b)(i), the smallest special-(4,10) I=1 residual.
- MECHANISM: Bridge B star in S3_source. H1(W)=Z^t for torus-bounded W in S3 gives cable (k,t) in {(1,3),(3,2),(5,1)}.
  Companion degree/Euler/root arithmetic leaves records (L,D) in a superset of {(1,1),(3,5)}. No L/D assembly exists.
- DEPENDS ON: Bridge B sections 0-4 (Luna PASS), the w7r3 cap/SI contract (Opus IPWS). For section 6, the source entrance (mu=2e) and CAP-SI j=3.
- CONTROLS: all of these fail at the entrance (the contract in proof.md section 1). None reaches sections 2-5.
  C*xC pairs: no residue-one A1 cap and no S3 source filling. Danielewski A2->Y_(l+1): no polynomial target
  cable J (0.2). Fold cusp W: not etale, so the sheet action is branched off J. Briancon: no Keller mate, no (4,10) datum.
  RK/Pinchuk real maps: no complex branched cover of S3. 3D control (docs/control-normalization.md): the link is S5,
  and the decisive step, Alexander duality for torus-bounded pieces of S3 plus the Seifert torsion, is
  specifically three-dimensional. The implication is not dimension-free.
- FIRST GAP: none inside the stated scope. Outside it: e>=6, generic-infinity (4,10), other j, I>=2, and the source-application interfaces.

## 1. Reconstruction (by hand)

- (1): a=ms(r-1)+beta gives beta=7, gcd(2,7)=1, beta<10. c_inf=8+16=24 and B=34-24=10=a-mrs+m(r+s)-1. g=5, N=1, A=2.
  On the missing orbit, ell1 acts as sigma^-24 by the determinant-e lattice, so h_C=34m1+ell1 acts as sigma^10=1.
  Centrality in pi1(C) plus transitivity gives h_C=1 on all of O_*. Note that Bridge B (3.2) calls g_* a "cycle length".
  It is really the number of cycles, and N_* is the cycle length. The author uses N=1 correctly.
- (2): The base cover of the annulus with one 2-cone has degree 5+k. Riemann-Hurwitz gives 2-2b-(1+k+t)-v/2=-(5+k)/2, which is (2).
  The lambda filling has distance |det[[0,1],[2,-1]]|=2 from h_*=2m_M-lambda, which adds one 2-cone.
  Retained orbits are single sheets on which m1 meets h_C once, so those fillings are regular.
- Section 2: Alexander duality gives H1(W)=H^1(S3-W), which is free of rank t. Two 2-cones give minors (4,2b2,-2b1).
  With b1 and b2 odd their gcd is 2, so there is torsion. Mixed 2 and 5 cones are coprime, and the proof never needs that direction.
- (5)-(9): det[[9,1],[17,2]]=1, m0=2d-h_C and h0=3d-h_C were checked. A leaf is a connected cover of the companion solid torus.
  On it m0 is trivial and h0 acts as ell0, so its degree is n_i. In the basis (m0, n_i ell0), the lifted h0=(10n_i,1)
  meets m0 once, so the leaf fillings are regular. The Euler equation 7r=10+3q-5a2-8a5 has solutions only at
  (q,r)=(1,0) and (3,2), as stated.
- (10)-(11): the centralizer of a full D-cycle is cyclic, which gives gcd(D,10)=1. A square has an even number of
  cycles of each even length, so five 2-cycles are not a square. Section 5 case analysis: D in {1,5,7}.
  k=3 forces 5+5 with sum L=6, not 8. k=1 needs three odd D summing to 10, which is impossible. k=5 needs D=10. All correct.

## 2. Independent behavioural oracle (no Seifert invariants, no Euler characteristic)

Files are in this directory. The output is in `oracle_output.txt`. Each run takes under 10 s.
Abelianised Reidemeister-Schreier (`oracle_lib.py`) computes H1 of the actual finite covers after the actual fillings.
It was validated on T(2,5): the 2-fold unbranched cover gives Z+Z/5, the 2-fold branched cover gives Z/5, and the
3-fold branched cover (Poincare sphere) gives 0.
- Cable group model: pi1(C)=<z,mu0,la0|[mu0,la0], z^2=mu0^17 la0^2>. The meridian is m1=z mu0^-8 la0^-1.
  This is forced up to conjugacy: the other z-sign candidate z^-1 mu0^9 la0 equals it, because z^2 is central.
- `part1_cable.py`: all transitive actions on 5+k sheets (k=0..5) with m1 a 5-cycle plus k fixed points and h_C=1.
  With m1 fixed and z an involution, d=z^-1 m1, which gives all 516 actions. The oracle fills m1 at retained sheets and
  lambda=m1^10 h_C^-1 on the missing orbit. It then asks whether H1 is free of rank t.
  Survivors: exactly (k,t)=(1,3),(3,2),(5,1), which matches (3). Their outer-orbit multisets are (1,1,4), (1,2,3),
  (1,7), (3,5) and (10). The result does not change when the lambda sign is flipped (alpha=+-10, h_C exponent +-1).
- `torus_low.g` + `part2_companion.py`: GAP LowIndexSubgroups of <x,y|x^2=y^5>, with 245 classes of index <=10.
  mu0=xy^-2 and la0=x^2 mu0^-10. The oracle requires one edge orbit with h_C=1 and makes all other peripheral
  orbits leaves (mu0=1). It fills the leaves and asks whether H1(Q)=Z. Only (L,D,r)=(1,1,0) and (3,5,2) occur.
  The author's (7,7) row fails the peripheral conditions, so the author's table is a legitimate superset, as the AP says.
- Assembly: every cable survivor has an outer orbit of length 2, 4, 7, 5 or 10, and no companion edge has that length.
  **Zero assemblies.** This is stronger than, and consistent with, the author's sum test.

## 3. Scope and non-claims

The pass covers the marked-cover exclusion at the exact data (1), inside Bridge B sections 0-4 and the w7r3 contract.
I did not re-audit the section-6 entrance facts: mu=2e, smooth Y, M=A1, and j=3 giving a=17. They carry their own reviews.
The oracle checks necessary homology conditions for pieces of S3, and it depends on the reviewed star (4.1).
It does not decide whether the pieces glue to S3, and it does not need to. No claim is made for other (4,10) ends, e>=6, R6 or JC2.
