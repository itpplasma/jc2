# R8 CI: two-row complete intersections on all upper-half coordinate planes

**Hypotheses and scope.** Characteristic zero; integer d>=4; the exact corrected normalized R5 descending GGV construction; BOTH leading roots and both c=mu3 strata. Put R=K[q_1,...,q_(d-2),c], J_d=(R_(2d),...,R_(3d-2)). For d/2<r<=d-2, take the SECTION obtained by setting every q_i except q_r=u to zero, retaining c. Theorems 1-3 are **AUTHOR PROOF**, unreviewed. These are section theorems, not projection theorems or full CI_d.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Publication base: acc034f04941e5a98b94f74f7a3378492a2d2b49; main read at 4a7add6104d021c2f2f3b0e903f66d15096b56c9. This publishes the previous plaintext delivery, with mathematical content unchanged and prose reflowed. The concurrent half-degree and central-cover files are preserved.

    TERMINAL CLAIM: CI_d for every d>=4 and both roots.
    ESTABLISHED: R5 Sections 1-3,8; preceding R8 CI Theorem 2;
      free-cover Theorems 1-2; R7 power-model obstruction; worker handoffs.
    FIRST GAP: mixed-coordinate support is not excluded by these sections.
    FALSIFIER: a zero quartic scalar, omitted b resonance or c boundary.
    FORBIDDEN: section as projection; finite tests as a uniform proof;
      localization at a free coefficient; replacing all rows by two.
    CHECK: check_r8_ci_half_band_sections.py, original-square oracle,
      symbolic identities and positivity certificates, 58-second cap.

## 1. Exact section ideals

**Theorem 1.** On every stated section, two ACTUAL PREFIX rows generate an origin-supported complete intersection. Up to nonzero scalar multiples:

| range | row indices | two-row ideal | length |
|---|---|---|---:|
|3r>2d|2d,3r|(c^2,u^3)|6|
|3r<2d|2d,4r|(c^2,u^4)|8|
|3r=2d, d=3h|2d,7h|(c^2+alpha*u^3,u^2*c), alpha!=0|7|

The second line includes 3r=2d-1, whose modified source coefficient is handled below. These lengths are for the selected subideals, not necessarily the full section ideal.

Proof of the support assertions. Natural weights are wt(u)=r, wt(c)=d. Apart from 3r=2d, the only monomial of weight 2d is c^2, with the reviewed R5 unit eta_d. When 3r>2d the only monomial of weight 3r is u^3, with the preceding R8 cubic unit. When 3r<2d, d/2<r<2d/3 and the only monomial of weight 4r is u^4: c-linear and c-quadratic terms would require an integer strictly between successive integers. Theorem 2 supplies its coefficient. All selected row indices are <=3d-2: in the low range 4r<8d/3, and d>=5.

At the boundary r=2h,d=3h,h>=2 the exact rows are

    R_(6h)=eta*c^2+gamma*u^3, R_(7h)=delta*u^2*c.       (1)

All three constants are units. Set alpha=gamma/eta. Neither u nor c divides c^2+alpha*u^3, so the pair is regular. Also

    c*(u^2*c)-u^2*(c^2+alpha*u^3)=-alpha*u^5.

Its monic reductions have standard monomials 1,u,u^2,u^3,u^4,c,uc. They span, and the regular-pair Hilbert series proves independence and length seven. The other two ideals are monomial CIs. No u or c stratum is divided out. QED.

## 2. Uniform quartic coefficient, including the source resonance

Put theta^2=d/3, lambda=1/(4(1-2theta)), k=6-8d. On c=0 and Q=1+u*t^r, the coefficients L_j in L=lambda+sum L_j*u^j*t^(jr), before the b source, obey

    L_j=-[(k+2jr)sum_(i=1)^(j-1)L_i L_(j-i)
      -3 sum_(i=1)^min(2,j) binom(2,i)L_(j-i)
      +(3/8)binom(4,j)] / ((2k+4jr)lambda-3).             (2)

Here L_0=lambda. If d/2<r and 3r<=2d-2, the first three coefficients use this recurrence, b=0, and the pure quartic row coefficient is

    Gamma_4(z,r)=-3r^3 F(z,r)/
      [8(4z^2-2z-r)(6z^2-3z-r)^2(12z^2-6z-r)^4],       (3)

    F(z,r)=r^4+172r^3 z^2-138r^3 z+26r^3-384r^2 z^4
      -48r^2 z^3+468r^2 z^2-240r^2 z+33r^2
      -5760r z^6+13824r z^5-12816r z^4+5688r z^3
      -1188r z^2+90r z+13824z^8-34560z^7+34560z^6
      -17280z^5+4320z^4-432z^3.                          (4)

Indeed the coefficient is (k+8r)(2L_1 L_3+L_2^2)-3(2L_3+L_2)+3/8; substitution of (2) gives (3)-(4) as a rational identity. The checker verifies it symbolically, not by interpolation. All denominator factors are R5 scalar pivots.

**Theorem 2.** Gamma_4 is nonzero at both roots throughout d/2<r, 3r<=2d-2. The modified coefficient at 3r=2d-1 is also nonzero at both roots.

For d>=12, |theta|>=2. Set r=(3+x)z^2/2, 0<=x<=1. The exact Bernstein expansion of F is sum_(i=0)^4 binom(4,i)B_i(z)x^i(1-x)^(4-i), where

    B0=27z^3(2907z^5-8532z^4+9764z^3-5504z^2+1548z-176)/16,
    B1=9z^3(7446z^5-22763z^4+26795z^3-15408z^2+4402z-508)/16,
    B2=z^3(27904z^5-89908z^4+109536z^3-64448z^2+18731z-2196)/8,
    B3=z^3(11240z^5-38820z^4+49348z^3-29820z^2+8832z-1053)/4,
    B4=4z^3(540z^5-2052z^4+2752z^3-1716z^2+519z-63).      (5)

Every coefficient of B_i(2+v) and B_i(-2-v) is positive. Direct exact expansion gives least coefficients 78489/16,33507/8,3488,2810,2160 respectively (minimum over the two signs). The Bernstein basis is nonnegative and sums to one, proving F>0. For d<12 the complete ordinary-range list is (d,r)=(7,4),(9,5),(10,6),(11,6). Exact norms of F are 3065539264,42226193728,506964255280/9,2567311111168/9. All are nonzero.

At 3r=2d-1, L_3=b=-h_3/(k*lambda-3/2), not the ordinary pivot, and the ORIGINAL row at 4r receives b*(-2L_1+3). Both changes give exactly

    Gamma_res=-3(6z^2-1)^3 P(z)/
      [2z(12z^2-9z+1)^2(30z^2-18z+1)^4],
    P(z)=7290z^7-17388z^6+17523z^5-10206z^4
          +3933z^3-1008z^2+147z-8.                       (6)

Here d=2 mod3, so 3d=6 mod9 is not a square and theta is irrational. The even part of P(theta) is -17388(d/3)^3-10206(d/3)^2-1008(d/3)-8<0. Vanishing at either quadratic embedding would force both rational even and odd parts to vanish, a contradiction. The prefactor and scalar pivots are nonzero. This proves every case. QED.

## 3. Uniform mu3-boundary coefficient

**Theorem 3.** For d=3h,r=2h,h>=2, the coefficient in (1) is

    delta(theta)=9theta^2(110theta^3-178theta^2+95theta-18)/
      [4(3theta-2)(4theta-3)(5theta-3)^2(7theta-6)],        (7)

nonzero at both theta=+-sqrt(h).

Derivation from definitions: set z=t^h, Q=1+u*z^2+c*z^3. Before the last coefficient of L, its only possible nonconstant terms are

    [z^2]L=-3u/[2(5theta-3)],
    [z^3]L=-c/[2(3theta-2)],
    [z^4]L=-3u^2(27theta^2-31theta+9)/[4(4theta-3)(5theta-3)^2],
    [z^5]L=-3cu(17theta^2-20theta+6)/[2(3theta-2)(5theta-3)(7theta-6)],
    [z^6]L=-c^2/4.                                       (8)

These follow successively from R5's defining pivots. The source b is zero since h does not divide 6h-1; the mu1 source begins at weight 9h-2>7h. Extracting z^7 in the original equation gives (7). The cubic numerator shifted by theta=1+v is 110v^3+152v^2+69v+9, with positive coefficients; at theta=-1-v its coefficients are negative. All denominator factors are nonzero for |theta|>=sqrt(2). This proves the unit, without any free-coordinate inverse. QED.

## 4. Verification, controls, and first gap

Publication replay: `python3 check_r8_ci_half_band_sections.py`: 53 PASS, zero failures, 6.469 seconds; 58-second cap. The original square oracle accounts for every non-residual coefficient on ALL upper-half (q_r,c) sections at d=4..30, both roots, including the d=12,27 split algebras. The d=4 interval is empty; d=5 checks the source resonance and d=6 the boundary. Symbolic formulas, not the finite cases, prove uniformity. All stated predictions matched.

The section theorem alone excludes no arbitrary mixed-coordinate component. A subsequent boundary-cascade note uses (7) in a higher-mode-retaining cofactor certificate; that result is not inferred from axis tests. The R7 note has already refuted the proposed graded identification with its power model. The d=4 full-prefix calibration remains length90/top20, not any length in this note.

First gap: the actual mixed-coordinate height theorem, or non-origin low-support exclusion in the previously constructed free algebra, remains unproved. No full CI_d, B16 or JC2 closure, repository-wide gate, or independent review is claimed.

Controls: scalar units only; c=0 and c!=0 retained; 3r=2d-1 handled separately. The true d=3 family is preserved. The diagonal x=y has origin-only axis intersections but positive dimension; the checker explicitly retains this counterexample to a section-to-global inference. Abhyankar J=C, triangular J=1 and composition J=0 are checked. Completion f+alpha*w, Max's finite-row family, (32,48) near-Keller and extreme-row controls keep their upstream dictionary exclusions; no new descent, coverage, perfect-power or full-system converse is asserted.
