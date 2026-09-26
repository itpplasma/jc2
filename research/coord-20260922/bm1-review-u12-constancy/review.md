# Review: U12 constancy (R6(a') I=2, special (4,6) two-cusp, id-12 stratum)

    CLAIM      On id-12 (k=6s(s^2+m)) of the bb6 family, for (s,m) in U12 = C^2 minus the 9 curves
               s, m, s^2-4m, 81m-8s^2, 2s^2+m, 3m-4s^2, 32s^2+m, 3s^2+4m, 12s^2+m:
               pi_1(A^2\C_(s,m))=Z, so C is not the complete nonproper set of a Keller map with mu>1.
    STATUS     INDEPENDENT-PASS-WITH-SCOPE (fresh reviewer; the bl2 reviewer's LC step, reconstructed)
    BASE       6ec31595f790075f92e7c32c0d9af56324bae0bc (writes only this directory)
    CELL       FA/08 R6(a') I=2, special (4,6) two-cusp mu=9 survivor, E-stratum id-12
    MECHANISM  Lemma LC (bb5 s.1, Opus IPWS) over connected U12 + one Z sample, then the abelian
               consumer UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (IPWS)
    DEPENDS    bb6 s.1 family (birational members = (s,m,k) in C^3; Opus IPWS); LC; consumer
    CONTROLS   s.6. C*xC, RK: consumer transfer (source not A^2). Danielewski: plane input (target Y).
               Fold cusp, Briancon: no Keller mate. 3D control: plane ZvK/LC input. None fails at LC.
    FIRST GAP  none inside the scope. Residue on id-12 inside the cell: 6 curves
               c=m/s^2 in {8/81,-2,4/3,-32,-3/4,-12} (s.5). NEW: c=0 and s=0 are NOT cell members.
    NOTE       task text named bl4-review-u12-constancy/; the harness-assigned directory is this one.

## 0. Frozen inputs (sha256, first 16 hex)

bl2 review-opus/review.md bfd14b5813dd5baa; bl2 proof.md 478b685fea237af4; bl2 review-opus/sym_id12.log
e4544179fd3ed0d0; bl3 proof.md efc12a81037e6ad9; bb6 proof.md 4dee1c9a7415eb3e; bb6 review-opus/review.md
967a1c204a54eb83; bb5 proof.md (Lemma LC) e4996939af13d734; bb5 review-opus/review.md daa6d656a7cbd9c2.
Own files: c1_disc_trace.sage (c1.log), c2_badlocus_scan.sage (c2.log), c3_pi1_swap.sage
(c3_*.log), c4_controls.sage (c4.log), c5_exact_chain.sage (c5.log). Each run < 10 s.

## 1. Lemma LC: exact hypotheses and scope (as reviewed in bb5 review-opus s.1)

S a connected complex manifold; F(s,x,y) holomorphic in s, polynomial in (x,y), monic of fixed
degree d in y; D=disc_y F; for every s in S, D(s,.) has fixed x-degree n and exactly k distinct
roots. Conclusion: pi_1(C^2\{F_s=0}) is independent of s. Only group constancy of the affine
complement is claimed, via equality of the affine ZvK presentations. No equisingularity, no
projection genericity, and no statement about the curve or pair at infinity.

## 2. Q1: do the hypotheses hold at every point of U12, including at infinity?

Yes. Own resultant-free derivation (c1): F = charpoly of multiplication by q in
Q[s,m,x][t]/(p(t)-x), D = det of the Hankel matrix of power sums Tr(M_q^j). The derivative
factorisations of bb6 s.1 are asserted. Result:

    D = -2^20 s^4 m^8 . lin(x) . quad(x)^3 . cub(x)^2,  lc_x(lin, quad, cub) = (1, 1, 9), deg_x D = 13.

(-2^20.81 = -84934656, the bl2 reviewer's unit.) With k substituted, S=U12 is an open subset of the
(s,m)-plane. The graph (s,m) -> (s,m,6s(s^2+m)) identifies U12 with its image on id-12. U12 is the
complement of a curve, hence connected.
* Monic in y: lc_y F = 1 identically (charpoly), so there are no vertical asymptotes and no
  vertical components for any (s,m). F is also monic of degree 6 in x (c3 log: lc_X=1).
* Roots escaping to infinity: lc_x D = -2^20.81 s^4 m^8 is nonzero on U12, so deg_x D = 13 is
  constant and no discriminant root leaves the affine x-line.
* Distinct-root count: 6 exactly off the 9 curves (s.3). D is not identically zero on U12, so
  F_s is squarefree and C_(s,m) is reduced (the parametrisation is birational there).
* Infinity of the curve: on id-12 one node has gone to the line at infinity, so the pair at
  infinity differs from generic U. LC never looks at infinity beyond the monic projection. It
  yields constancy of the group (presentation), NOT topological local triviality of the pair
  (C^2, C) at infinity or of the embedded curve. The consumer needs only the group of the
  affine complement, so fibrewise group constancy is exactly enough. The bl2 reviewer's
  application of LC is valid.

## 3. Q2: is the 9-curve bad locus complete?

Three routes now agree:
(a) bl2 reviewer: per-factor disc/res chain on the resultant F.
(b) bl3: Res_x(radical, radical') after squarefree decomposition.
(c) This review, different construction of D (trace-Hankel, no resultant):
  (c.i) Exact chain c5 on my own lin/quad/cub. The leading coefficients are constant, so the chain
     specialises everywhere with sm != 0. It gives exactly the reduced factors {s, m, s^2-4m, 81m-8s^2,
     2s^2+m, 3m-4s^2, 32s^2+m, 3s^2+4m, 12s^2+m}.
  (c.ii) Third test by exhaustive point scan (c2). For every (s,m) in F_p^2, p=101 and p=103, D
     is specialised pointwise and pattern (deg, #distinct = deg(D/gcd(D,D'))) is compared with
     "on one of the 9 curves". 901 resp. 919 bad points were observed, with 0 mismatches in either
     direction. p>3 exceeds every multiplicity, so the gcd count is valid.
  (c.iii) Exact rational tests. At a random point on each of the 9 curves the pattern fails:
     s, m give D=0; s^2-4m and 81m-8s^2 give (13,4); the other five give (13,5). So every curve is
     genuinely bad and none is spurious. 39/39 random rational points off the curves give (13,6).
Weighted homogeneity (s,m,t) -> (ls, l^2m, lt) scales p by l^4 and q by l^6 (c5, exact). So U12 is
C* times the c=m/s^2 line minus {0, 1/4, 8/81, -2, 4/3, -32, -3/4, -12}, together with the s=0 line.
The locus is complete.

## 4. Q3: sample points and genuineness of the pi_1 computations

| (s,m) | c | 9 curve values nonzero | pattern (own D) | pi_1 route | projection |
|---|---|---|---|---|---|
| (1,1) A | 1 | yes | (13,6) | author sirocco; bl2 reviewer own numeric oracle | x (both) |
| (2,-1) B | -1/4 | yes | (13,6) | same | x (both) |
| (3,-2) | -2/9 | yes | (13,6) | bl2 reviewer own oracle | x |
| (1,2) | 2 | yes | (13,6) | bl3 sirocco, x -> x-cy, c=1/3, 2/5 | mixing, genuine |
| (1,-1) | -1 | yes | (13,6) | this review, sirocco (c3) | y-projection (swap) AND x |
| (3,5) | 5/9 | yes | (13,6) | this review, sirocco (c3) | y-projection (swap) |

All six are in U12. The author's y -> y+cx "Engine B" is not a second projection: it keeps the
lines x=const (confirmed; the bl2 review found the same). This does not matter: for F monic in y,
affine ZvK needs no genericity, and LC needs only ONE genuine sample.
Genuine second projections now exist:
* bl3's x -> x-cy.
* Mine: the projection to y, with fibres y=const of degree 6. It is valid because F is monic in x
  (lc_X=1, c3 log), and it has a different discriminant and different braids.
At (1,-1) and (3,5) this gives `< x0 | >`, abelian invariants (0,), so Z. At (1,-1) the default
x-projection also gives Z.
Oracle control (c4): the same swapped call on y^2=x^3 returns the 2-generator braid relation,
nonabelian. So the oracle does not force Z.
Caveat: my runs and bl3 share the Sage/sirocco engine with the author. The bl2 reviewer's oracle
is the engine-independent path at A, B and (3,-2). It is uncertified double precision.

## 5. Q4: consumer, and a correction to the residue

Consumer: UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (IPWS): abelian pi_1 of the complement
of the complete nonproper set of a plane Keller map forces an automorphism. Its only hypothesis is
the complement group (no mu, e, c, J, L, no geometry at infinity). On U12, C_(s,m)={F=0} is the
reduced image curve (D not 0) and pi_1=Z (LC + s.4), so C_(s,m) is not the complete nonproper set
of any Keller map with mu>1: the mu=9 datum (either meridian profile) and every mu>1 are excluded.
Every birational cell member is some (s,m,k) (bb6 s.1, Opus IPWS). Scope as in bb6: C is the whole
nonproper set.

CORRECTION (new, exact). On id-12 the lines m=0 (c=0) and s=0 are NOT cell members. For m=0,
k=6s^3 and p=t^4-2s^2t^2, q=t^6-3s^4t^2; for s=0, k=0 and p=t^4+2mt^2, q=t^6-3m^2t^2. Both are
even in t, so the parametrisation is 2:1 through u=t^2, D is identically 0 (content s^4 m^8, s.2),
and c4 gives F=G^2 at (1,0), (2,0), (0,1), (0,-3) with G a (2,3) cuspidal cubic -X^3+...+Y^2.
bb6 s.1 requires (p,q) birational. bl3's B_3=<x0,x1|x1x0x1=x0x1x0> at (1,0,6) is the complement
of this cuspidal cubic, not of a special (4,6) curve. Hence "id-12 c=0 residue pi_1=B_3 (LC
fails)" (frontier index; FA/18 s.2 and ranked attack 6) is a non-member, not open R6(a') work.
The bl2 review's residue list should drop c=0 and s=0 (c=1/4, t1=t2, is already outside).
The id-12 residue inside the cell is the 6 curves c in {8/81,-2,4/3,-32,-3/4,-12}. By the
weighted C*-scaling each is ONE isomorphism class, so one exact pi_1 per curve decides it.

## 6. Controls (where each fails)

LC is a plane-curve group statement; no control fails at LC.
* C* x C pairs and RK maps: consumer transfer step (source not A^2, no retained affine sheet).
* Danielewski A^2 -> Y_(l+1) (review-luna): target Y, not A^2; no plane complement (ZvK input).
* Fold cusp W=(z^3+wz,w): not etale; its discriminant is a (2,3) cusp with complement B_3, so
  the abelian hypothesis fails as well (the same curve type as the id-12 c=0 image).
* Briancon: no Keller mate. 3D control: nonproper set is a surface in A^3; ZvK/LC are planar.
The dimension-two input is the plane ZvK/LC step. No control realises a U12 curve.

## 7. Verdict

INDEPENDENT-PASS-WITH-SCOPE. Scope: special (4,6) two-cusp cell (bb6 s.1), id-12, every (s,m)
off the 9 curves: pi_1(A^2\C)=Z, so C is not the complete nonproper set of a plane Keller map with
mu>1; the R6(a') I=2 mu=9 survivor is excluded there. U12 moves from ECS to IPWS: LC's hypotheses
hold at every point (three bad-locus routes, incl. exhaustive F_101, F_103 scans), and Z is
confirmed by a genuine orthogonal projection. No bad bridge. bl2 defect (i) confirmed, harmless.

NON-CLAIMS: the 6 in-cell residue curves c in {8/81,-2,4/3,-32,-3/4,-12}; ids 7, 8 and other
E-strata; I>=3; depth>=2; certified-interval pi_1 (only sirocco is certified); topological
triviality at infinity; the cuspidal-cubic cell that the c=0 / s=0 lines map to (not R6(a'));
unrestricted JC2.
