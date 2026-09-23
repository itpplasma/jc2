# Review: R6(c) (4,14) s=7 two-cusp family, pi_1=Z off E (fresh independent, Opus)

    VERDICT   INDEPENDENT-PASS-WITH-SCOPE (family statement + Lemma LC); no class theorem
    SCOPE     For p=t^4+4t, q_a=Pol(w^7-(3a/10)w^5+a w^3+(70-6a)w), every complex a outside the
              29 irrational roots of rad(E) (deg 32), i.e. a in (C \ E) u {0, 120/23}:
              pi_1(A^2\C_a)=Z, so C_a is not the complete nonproper divisor of a Keller map
              with mu>1 (abelian consumer, IPWS). a=28/3 is outside the class; its Z is oracle A only.
    NOT SCOPE Coverage: that this family is the whole (4,14) s=7 two-cusp locus for p=t^4+4t
              is bb2 s.1, author-only. R6(c) as a class stays RED. 29 values in E stay OPEN.
    INPUTS    base 3a5be80d; sha256[:16] proof.md e4996939af13d734, locus 8427c3359fe98c97,
              bad 94d26661715e6fef, check_e f2110b04d1840365, pi1_at 5663f503c3806a00, zvk 97e2cca03c8b8d60
    FIRST GAP none in scope. Adjacent: the a=0 citation of C/307 (ledger: source unavailable) is bypassed
              by my own Z computation at a=0 (oracle D).

## 1. Lemma LC (reconstructed; valid)
The discriminant locus Delta ⊂ S x C_x is proper over S (fixed degree n, lc_x never zero)
and every fibre has k points. By Rouche, each root's disk carries a locally constant
multiplicity, so Delta -> S is a k-sheeted cover. F_s monic in y means no vertical asymptotes and
no vertical line components. D_s ≢ 0 then makes F_s reduced. Affine ZvK for a proper projection
needs no genericity: pi_1 = F_d / <<g^{-1} beta_j(g)>>, where the beta_j come from any generating
loops of pi_1(C \ Delta_s). On a small ball B the star loops avoid the moving disks. The fibre
configurations over them vary continuously, so the presentations are equal. U = C minus a finite
set is connected. Only degree and root count are used. The lemma is correct, and I found no
missing hypothesis.

## 2. Exact computation: independent code paths
(i) `trace_disc.sage`: D' = det(Tr(q^{i+j}))_{0..3}, a Hankel matrix of power sums in
Q[a,x][T]/(T^4+4T-x). It uses no resultant. D' == c*(x+3)(x^2-3x+9)^3 f10^2 with the author's
factors, and c = -4096/244140625 equals the author's unit. f10 is irreducible, has a-content 1,
and has deg_x 10, deg_a 6. So D_a has degree 27 and 13 distinct roots exactly when a is not in E.
(ii) `bad_own.sage` rebuilds E from explicit Sylvester determinants over Q[a]. The squarefree part
has degree 32 and factor degrees 1,1,1,2,2,2,2,4,6,11. Its rational roots are {0, 120/23, 28/3},
and lc_x f10 = 2250000(a-28/3)^2. The radical equals the author's. 29 roots are irrational. E(1),
E(2) and E(-3) are nonzero.
(iii) nu_1 by hand: only k=1 and k=7 contribute to [t^-1], giving 2a1 + 1024*C(7/2,5)
= 2(70-6a) - 28 = 112-12a. It vanishes exactly at 28/3, as claimed.
(iv) The a=0 rescaling t = lambda s with lambda^3=4 gives p = lambda^4(s^4+s) and
w^7+70w = lambda^14(w'^7+(70/256)w'), with 70/256 = 35/128. Checked by hand.

## 3. pi_1 oracle D (own; no sirocco, no Sage ZvK)
`bm_own.py` and `run_own.sage` track y-fibres numerically as q(roots of T^4+4T-x) with adaptive
steps. Braid moves are read from the order of Re(zeta*y) with generic zeta. Hurwitz swap rules
are applied as mutually inverse pairs. A global convention error would give the opposite or
mirror group, which is isomorphic because C_a is real. Star loops use a checked clearance. The
group is fed to GAP; Z is certified by Todd-Coxeter [G:<g1>] = 1 (so G is cyclic) together with
abelian invariants [0].
Controls (`own_controls.out`): y^2=x^3 and y^3=x^2 give nonabelian braid-relation groups (onto S3);
y^2=x^2 gives Z^2; y^2=x gives Z. So the oracle does not force Z.
Results: a=1 (13 points, 127 swaps, 34 relators) Z; a=120/23 (12 points) Z; a=0 (12 points) Z,
independent of C/307. a=28/3 hit timeout 120 and was not reproduced; it is outside the class.
Caveat: oracle D is double-precision tracking, not interval-certified. It agrees with the
author's sirocco (certified) oracle A. Oracle C only re-reads A's braids, so it is not
independent of A's monodromy; D is.

## 4. Applicability and dependency closure
- The pi_1 statement is about explicit curves: C_a is the image of t -> (p, q_a), and F is
  monic in y (lc_y = 1).
- Exclusion uses the abelian consumer (registry l.105, IPWS; "cyclic complement excludes a
  complete nonproper divisor"). pi_1 = Z is the exact input it needs, with no mu or type side
  condition. The C/267 s.1 alternative is only a restatement.
- Reviewed: consumer (IPWS), C/277 (scoped PASS). Unreviewed, not needed for the family
  exclusion: bb2 s.1 (two-bad-point locus is exactly this line) and C/307.
- Sec. 6 (R) "Noetherian induction ends in finitely many exact checks" is a reduction, not a
  proof. Each lower stratum may need ZvK over a number field and may fail to be Z. It should not
  be cited as closing a fixed type.

## 5. Controls
Lemma LC is a plane-curve statement and only produces a group, so it rightly cannot tell controls
apart. The plane and the mate enter only at sec. 4, through the consumer: C* x C and RK (source not
A^2), Danielewski (target not A^2), fold cusp (not etale), Briancon (no mate), 3D control (divisor
a surface; LC/ZvK are plane statements). Each fails at the consumer's reviewed hypotheses. My
nonabelian curve controls show the computation is not vacuous.

## 6. Recommended status
- Family: INDEPENDENT-PASS-WITH-SCOPE, with EXACT-COMPUTATION-SCOPED inputs cross-checked on
  three code paths.
- Lemma LC: INDEPENDENT-PASS.
- R6(c) class: OPEN. The 29 values in E are OPEN.
- The a=0 member is now excluded without C/307.
