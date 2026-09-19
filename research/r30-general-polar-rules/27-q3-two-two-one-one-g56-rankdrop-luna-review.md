# R30 S=1 rank-drop checker — independent Luna Max review

19 September 2026. **PASS as an exact finite-contact filter; no promotion.**

## Frozen inputs

The base is c865d95643459d7991885f3f98c260f08bf6a1a4. The reviewed checker
was untracked at review time; its exact digest is:

    27dd4e4a8b75282db7a77f3ae0b49c78f98de604d19eb1b54ad8f689109a2210  check_q3_two-two-one-one_g56_rankdrop.py

The directly cited interpolation note/checker were:

    d83473e674e5aa4919a9a52a3025e87160dfc5d056cd5e1a7640e0f87694f491  24-q3-two-two-one-one-g5-interpolation.md
    916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56  check_q3_two-two-one-one_g5_interpolation.py

## Replay

The exact replay reports:

    stratum a=0: rank(M)=3, free parameter r=C1
      lambda numerator L: 8*p^3 + 4*p^2*r - T
      legal divisor D=T*p*(1-4*p)*L
      g5 fingerprints: ((6, 7, (6, 2, 2)), (6, 7, (6, 2, 2)))
      g6 fingerprints: ((9, 13, (8, 3, 3)), (9, 14, (9, 3, 3)))
    a0_g5 msolve output: [1, 4, -1, []]:
    a0_g5 OPEN: no unit certificate
    a0_g56 msolve output: [-1]:
    a0_g56 EXACT-COMPUTATION-SCOPED: unit ideal

    stratum a=-1: rank(M)=3, free parameter r=C1
      lambda numerator L: 8*p^3 + 4*p^2*r + T
      legal divisor D=T*p*(1-4*p)*L
      g5 fingerprints: ((6, 7, (6, 2, 2)), (6, 7, (6, 2, 2)))
      g6 fingerprints: ((9, 14, (9, 3, 3)), (9, 13, (8, 3, 3)))
    aminus1_g5 msolve output: [1, 4, -1, []]:
    aminus1_g5 OPEN: no unit certificate
    aminus1_g56 msolve output: [-1]:
    aminus1_g56 EXACT-COMPUTATION-SCOPED: unit ideal

    PASS R30 q3 [2,2,1,1] S=1 rank-drop packet/g5/g6 replay
    compatibility strata: a=0 and a=-1, treated separately
    rank-drop legal factors retained: b*p*(1-4*p)*lambda
    scope: exact QQ finite contact filters; no full rank-drop closure

The preceding note-24 checker also replays successfully and independently
supplies the S=1 augmented-minor implication a*(a+1)=0.

## Audit

For each retained position the checker reconstructs
A0=(u-a)^2(u-a-1)^2(u^2-u+p) and B0=b*(u-a)*(u-a-1)
in the global coordinate u. The use of t=u-a is only factorization; C0,
D0, and E0 are rebuilt from the global packet coefficients. Thus the
a=0 and a=-1 calculations do not hide a source translation.

The J2/J3 matrix is formed directly at both double roots. Its rank is three
and its right kernel has dimension one; the displayed solution with free
r=C1 is substituted back into all four equations. The legal factors are
b != 0, p != 0, and 1-4p != 0: at S=1, R=p, while 1-4p is the two-simple
root discriminant. The leakage relation is checked exactly:
lambda=-b*L/(8*p^3) at a=0 and lambda=b*L/(8*p^3) at a=-1.
The saturation divisor T*p*(1-4p)*L is therefore equivalent to the legal
b*p*(1-4p)*lambda locus after T=b^2 and p != 0. No a, a+1, discriminant,
or lambda is divided out.

The local stationary recursion solves t1, t2, and (for g6) t3 using only the
double-root Hensel unit. The checker computes the two g5 and two g6
coefficients at both roots, removes only the legal odd b factor at g5, and
replaces even b powers by T. The reported fingerprints are exact
characteristic-zero fingerprints, not samples. The g5-only msolve output is
not interpreted as a unit; the g5+g6 output [-1] is a unit certificate only
for the displayed finite polynomial system after the stated divisor
saturation.

## Verdict and scope

**PASS**, with no scoped repair required. The checker faithfully excludes
simultaneous g5=g6 on both legal S=1 positions a=0 and a=-1 in the literal
packet, under the displayed finite contact system and legal divisor. The
g5-only system remains OPEN, later contacts beyond g6 are not treated, and
this is not a closure of the full S=1 rank-drop chart, the whole
[2,2,1,1] partition, or unrestricted JC2.
