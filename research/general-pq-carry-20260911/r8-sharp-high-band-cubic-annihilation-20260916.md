# R8 all-degree sharp cubic annihilation in the high band

**AUTHOR PROOF**, unreviewed. This is a uniform theorem about the ACTUAL residual rows, not extrapolation from the d=10..13 axis computations. Branch: worker/r8-resj-ten-generator-fitting-support-gpt-6-astra-pro-20260916; preceding checkpoint 64b01b2953d88cf1208a8e9fddf2fedb8e97fa3e.

TERMINAL CLAIM: b in radical(I_d), or stronger full origin support. Still OPEN.
ESTABLISHED INPUTS: corrected R5 construction and eta_d!=0, both roots; exact ten-generator presentation in the preceding checkpoint.
FIRST GAP: the remaining low indices 3r<=2d require powers larger than three and mixed-coordinate elimination.
FALSIFIER: failure of the rational-function coefficient identity or a retained higher-coordinate term in the indicated row.
CHECK: check_r8_high_band_cube.py; symbolic Q(w,r) original-square identity, then independent finite full-higher-coordinate oracles. No Groebner basis.

## Theorem: exact nilpotence index three, and its sharp range

For every integer d>=10, at BOTH leading roots, and every 1<=r<=d-2, put

    H_(d,r)=K[q_r,...,q_(d-2),c]/(I_d+(q_1,...,q_(r-1))).

Then

    q_r^3=0 in H_(d,r)  if and only if  3r>2d.

When 3r>2d, q_r^2 is nonzero there, so its nilpotence index is EXACTLY three. This proves the requested triangular annihilation with N_r=3 throughout this band, retaining ALL later coefficients and c. It does not prove the induction for earlier indices.

### Proof of the positive direction from an explicit original-row coefficient

All defining residual rows have weight at least 2d and all variables have weight at most d. Modulo earlier coordinates, a monomial of weight 3r with 3r>2d cannot have ordinary degree one or two. A monomial of degree at least four has weight at least 4r>3r. Among cubic monomials, the only possible one of weight 3r is q_r^3. Consequently the ACTUAL residual R_(3r), which lies in the retained window 2d..4d-4, is a scalar times q_r^3 modulo the earlier coordinates.

Here is the scalar, with w^2=3d and either w=+sqrt(3d) or w=-sqrt(3d):

    gamma(d,r)=81 r^3 (3r+(2w-3)^2)
      / [2(3r-4w^2+6w)^3(3r-2w^2+3w)].                (1)

To derive it directly, set Q=T+U, lambda=3/[4(3-2w)], k=6-8d and use the derivation D(T)=dT, D(U)=(d-r)U. For

    A=lambda*T^2+a1*T*U+a2*U^2,
    delta_j=(2k+4j)lambda-3,
    a1=(6lambda-3/2)/delta_r,
    a2=-((k+4r)a1^2-3lambda-6a1+9/4)/delta_(2r),

the coefficients of T^4,T^3U,T^2U^2 in the ORIGINAL square

    6(A-Q^2/4)^2-4A*D(A)

vanish. Its coefficient of TU^3 is exactly (1). This is an identity in Q(w,r), with d=w^2/3, verified symbolically in the checker. Under T=y^d, U=q_r*y^(d-r), this is precisely R_(3r). In this sector b=0 because no multiple of r equals 2d-1: r<=d-2 and 3r>2d exclude the only possible multiples one, two and three. Both source terms mu1,mu0 vanish on this coefficient specialization. The prior weight argument, not this specialization alone, ensures that no other higher-coordinate term has been lost.

The numerator of (1) is strictly positive for real w and r>0. Since |w|=sqrt(3d)<d for d>=10 and r<=d-2,

    r-4d+2w<0,    r-2d+w<0.

The two denominator factors are three times these expressions. They are nonzero at both roots, including split root fields. Thus gamma is a coefficient-field unit and R_(3r)=gamma*q_r^3 modulo earlier coordinates. No free coefficient or nonzero-coordinate stratum was inverted. This proves the asserted membership.

The class q_r^2 has weight 2r<=2d-4, strictly below every residual generator. It is not divisible by any earlier coordinate. It therefore cannot belong to the homogeneous ideal (I_d,q_<r), proving that index three is minimal.

### Proof of the negative direction

If 3r<2d, grading immediately excludes q_r^3 from (I_d,q_<r): after setting earlier coordinates to zero the residual ideal has no component in that weight. If 3r=2d, its weight-2d component is spanned by the single row R_(2d). That row has nonzero c^2 coefficient eta_d, which is retained under setting earlier coordinates to zero. Hence it cannot be a scalar multiple of q_r^3. There is no second residual row in that weight to cancel c^2. Thus q_r^3 is not in the ideal at equality either. QED.

More generally the same argument proves that ANY triangular certificate q_r^N in (I_d,q_<r) must satisfy Nr>2d. This is an actual lower bound on nilpotence exponents, not merely a failed leading-term guess.

## Scope for support

Every non-origin zero of the full I_d must have some nonzero q_i with i<=floor(2d/3). Indeed, otherwise choose the first nonzero q_r and apply the theorem; if all q_i vanish, R_(2d)=eta_d*c^2 forces c=0. Thus the band above floor(2d/3) is completely removed from a first-nonzero-coordinate analysis, uniformly in d. The remaining indices are not ruled out by this theorem.

## Exact checks and controls

The load-bearing calculation is the rational-function identity (1), not a finite-degree run. The checker also reconstructs 32 actual rows in characteristic zero at d=10,11,12,13,14,17, each root separately, keeping every coefficient of index >=r and c. All agree with (1). Its independent ascending-y oracle checks the original square at every one of these finite systems.

The d=3 exceptional c-axis is outside the d>=10 statement and is not removed. Zero coordinate strata, c=0 and c!=0, and both roots are retained. No flatness, free tower, Hilbert-series guess or finite-sample rank is used. The negative direction explicitly blocks extending the cubic ansatz below its proved range. Upstream completion, finite-row, near-Keller, triangular and Abhyankar controls are not mapped into this residual algebra here; no new coverage or perfect-power inference is made.

## First gap

The triangular induction is now proved exactly for 3r>2d and refuted for exponent three when 3r<=2d. Higher exponents at the low indices and their mixed-coordinate relations remain unproved. This does NOT close B16 or full origin support.
