# Third-index extension: predictions before calculation

16 September 2026. Author: GPT-6 Astra Pro. Prediction checkpoint only; no new result claimed.

The d=3r, r>=3 cyclic mixed prefix theorem and rank-56 full-coefficient cover are established as AUTHOR PROOF in Lemma 03. Extend to d=3r+epsilon, epsilon=1,2, initially with r>2epsilon, keeping q_r=u, q_(2r)=v and m, and no other coordinates on the diagnostic section.

P1. The literal first prefix row R_(2d) on this section equals gamma_d*m^2: weights u=r,v=2r,m=3r+epsilon permit no other monomial of weight 2d when r>2epsilon.

P2. After taking the necessary radical consequence m=0, set Z=y^r. Then

    q=y^epsilon Q(Z), Q=Z^3+u Z^2+v Z,
    A=y^(2epsilon) A0(Z), deg A0=6.

Here A0(0) is NOT set to zero. The equation reduces to

    E0=(6-8epsilon)*A0^2-4r*Z*A0*A0'
       -3*A0*Q^2+3*Q^4/8.

For epsilon=1, eta need not vanish; however m=b=0 makes its source terms zero. This boundary is retained explicitly. The coefficient weights force b=0 on m=0 for r>2epsilon.

P3. With w^2=3d, lambda=3/(4(3-2w)), r=(w^2-3epsilon)/9, kill Z^11,...,Z^6 to determine all six lower coefficients of A0 by scalar-unit descending pivots. The actual prefix rows R_(7r), R_(8r) are respectively [Z^5]E0 and [Z^4]E0.

P4 (unproved prediction). Those two rows have no nonzero (u,v) common zero for every admissible integer r and both w roots. A resultant over Q(w), together with the u=0 equation and complete parameter-unit checks, should prove it. Only necessary consequences on m=0 may be used for radical support; they are not literal ideal membership before adding m=0.

If P4 holds, (R_(2d),R_(7r),R_(8r)) on the three-variable section is an origin-supported regular sequence of length

    (2d)*(7r)*(8r)/(d*r*2r)=56.

Lemma 03's graded lift then supplies a rank-56 finite-free algebra over all the other q coordinates in the FULL ring. This remains a relative cover; it does not discharge the remaining prefix equations.

Falsifiers: a source term surviving on m=0 that was omitted; r-index outside the legal prefix; a vanishing scalar at an admissible w; or a genuine common zero. Exceptional small r must be handled separately, not included by extrapolation.
