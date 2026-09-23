# Fresh review: bb7 R6(c) Galois transport (F6) and the quartic orbit Q2

    VERDICT    INDEPENDENT-PASS-WITH-SCOPE
    SCOPE      All 4 roots of Q2 (a* ~ 8.50895-0.73062i and its conjugates): C_a (p=t^4+4t, bb5 q_a)
               is not the complete nonproper divisor of a plane Keller map with mu>1. F6 is valid
               for F in Q[a,x,y]. The finite-image reading of the consumer (Consumer') is valid.
    NOT COVERED Q3 (6 values), Q4 (11 values); bb6's quadratic-orbit verdicts are still single-oracle
               (F6 closes only their orbit-uniformity step); no class statement for R6(c).
    FIRST GAP  none in the reviewed chain. Minor: the s.5 3D-control line is imprecise (see s.4).
    ORACLE     Reviewer code (review-opus/): y-roots of the quartic, star loops, own braid words, own
               Hurwitz action, GAP. Gives G=Z at a* (two base points) and at 11.8959-1.3505i.
    BASE       68f61227 + untracked bb7 directory as found 23 Sep; reviewer is not the author

## 1. F6 (Galois transport), reconstructed
(i) The substitution sigma~ acts on coefficients and fixes x and y. It is a ring automorphism of
C[x,y] that sends F(a0,.) to F(sigma a0,.), because F has Q-coefficients. So X_{a0} and X_{a1} are
isomorphic as abstract schemes, though not over C. (ii) Riemann existence (SGA1 XII 5.1) gives
pi_1^et(X) = profinite completion of pi_1^top(X(C)). pi_1^et is an invariant of the abstract
scheme, so the profinite completions agree. The author's torsor-by-torsor argument (ii)-(iii)
is a correct unpacking of this. B' is finite etale over R_{a1}, which is of finite type over C
in the standard structure, so analytification applies. Connectedness transfers (SGA1 XII 2.4).
(iv) Extending Q(a0) -> Q(a1) to Aut(C) is standard. Q2 is irreducible over Q (reviewer check,
`disc_pts.sage`). The step is valid.
*Second route, which bypasses Consumer'.* Let (P,Q) be Keller with S_F = C_{a1}. Conjugating
its coefficients by sigma^{-1} gives a Keller pair with Jacobian sigma^{-1}(c) and the same mu,
since the field degree is preserved. Its nonproper set is sigma^{-1}(C_{a1}) = C_{a0}. The
nonproper set is intrinsic to C[u,v] -> C[x,y]: it is the locus over which the map is not finite.
The original IPWS consumer then applies directly at a0, where pi_1 = Z.

## 2. Consumer' (finite-image form)
I read s.4 of research/unblock-round-20260920/01-...abelian-complement.md. The hypothesis
"G abelian" is used exactly once: rho(G) is a transitive abelian permutation group, hence
regular. The transfer step (mu[m_i] lies in the image of H_1(X minus Sigma), spanned by the
meridians of Sigma) and Lemma 2.1 (local isomorphism at a retained point) use only the Keller
covering. Normal generation by meridians uses pi_1(A^2)=1. So the proof uses only
M = rho(G) finite. If every finite quotient of G is cyclic, M is abelian and mu = 1. This
confirms the author's reading. For finitely generated G with G^ab = Z, "all finite quotients
abelian" is equivalent to G^ = Z^.

## 3. Computation at a*
* Model. q is the polynomial part of w^7-(3a/10)w^5+a w^3+(70-6a)w with w^2 = T^4+4T.
  I checked the binomial coefficients by hand. The model is identical to bb5/bb6.
* Exact discriminant over K=Q(a*) (`disc_pts.sage`, own code): deg 27, squarefree pattern
  (1,1)(8,2)(1,3)(1,7), 11 points. These are the author's numbers. Generic rational a gives
  (1,1)(2,3)(10,2), 13 points (`generic.sage`). So a cusp point absorbs two node points, and
  a* lies in E, as the bookkeeping states.
* Reviewer oracle R (`track.py`, `group.sage`). It shares nothing with sirocco, Sage ZvK or
  oracle T's T-parametrisation. The y-roots of the monic quartic F(a*,x,.) come from numpy.
  Loops form a star basis from a random base point: segment, circle, return; the segments stay
  at least 0.037 away from other points. Tracking is adaptive, with unique nearest-neighbour
  matching and motion below sep/4. Braid words come from real-order crossings. The local braid
  exponent sums are 1,2(x8),3,7 = discriminant multiplicities, which confirms the handedness. I
  use my own Artin/Hurwitz action on F_4, with relators x_i^{-1} beta(x_i). GAP reports
  [G:<x1>]=1, G^ab=Z and no epimorphism to S_3. All 8 convention variants (action,
  word order, strand flip) agree. Seed 7 (base 5.36-2.64i) agrees.
* Other orbit member a = 11.8959-1.3505i (not complex conjugate): G = Z, all 8 variants.
* Author's certified braids bm_Q2.sobj under my Hurwitz action: G=Z in all 8 variants.
* Negative control, the same pipeline on (y^2-x^3)((y-3)^2-(x-2)^3+x): G^ab=Z^2, an S_3
  quotient exists, <x1> enumeration overflows: the pipeline does not fake cyclicity.
* Oracle A certification. There are 22 segments by Sage braid_in_segment (certified sirocco,
  QQbar endpoints). The 12 fastseg segments are certified by sirocco plus interval-Newton
  endpoint boxes of radius sep/8, which are disjoint, and a* is enclosed by interval Newton
  on Q2. The certified status rests on oracle A. Oracle T and oracle R are uncertified double
  precision, but they use different code paths and different loop systems.

## 4. Controls and applicability
F6 and Consumer' are dimension-free. Consumer' needs only a finite etale Keller cover over the
complement of the nonproper set. This result is an instance exclusion. Its dimension-two
content is the ZvK computation for this particular plane curve. On the controls: C* x C/RK
(source not A^2) fails at the transfer step, (I1) on the source; Danielewski (target Y) fails
at "meridians normally generate"; the fold is not etale; Briancon has no Keller map. For the 3D
control, the author's phrase "fails at the plane consumer" is imprecise. The consumer argument
works verbatim in C^n. It does not prove the control invertible because its hypothesis
(abelian finite monodromy) fails there. This is not a defect in the Q2 exclusion.

## 5. Dependencies
Reviewed: abelian consumer (Luna IPWS); bb5 family and Lemma LC (Opus review); F6 (this review,
standard). Unreviewed but not load-bearing for the Q2 claim: bb6 factorisation of E, since
Q2 irreducibility and a* in E were rechecked here; the sing.sage reading (not used).
Recommendation: record Q2 (4 values) excluded at IPWS scope; reuse F6 for bb6's quadratic orbits.
