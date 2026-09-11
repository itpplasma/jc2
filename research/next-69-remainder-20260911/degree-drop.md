# RETRACTED suffix: R3 structure survives, tail-forced degree drop does not

11 September 2026. The structural prefix of the former note survives, but its
claimed `s-1` degree drop is RETRACTED by
`forced-scalar-correction.md`. Original unrestricted JC2 remains OPEN.

## 1. Surviving Euclidean state reduction

Continue the valid first-five-tail notation of `proof.md`:

    3 beta/4 < s=deg L < 4 beta/5,
    Pi=(3/8)[L^2/D]_+, N=[L Pi/D]_+, Q=[L N/D]_+,
    E=A L+B Pi+C N+D0,
    H=alpha Pi+beta1 N+gamma Q,

with eta!=0 and

    alpha=2A+16a_8/27, beta1=3B/4, gamma=3C/4=1/(8eta).

Set c=3/8 and define the exact Euclidean remainders

    R1=c L^2-D Pi,
    R2=L Pi-D N,
    R3=L N-D Q.                                         (1)

The first valid tail equation gives

    R1=-H-(5a_5/6)E-(2a_4/3)L-a_-1.                     (2)

The predecessor's valid quadratic cross-block relation gives

    R2=6 kappa E+6 lambda L+6 mu
       +(10a_5/9)H-6 A5 C4 Pi+6 Omega.                  (3)

In this range Omega is an explicit coefficient-field linear combination of N
and Q. Consequently

    R1,R2 in Span_K{L,Pi,N,Q,1}.                         (4)

No new quotient function is hidden in R1 or R2.

## 2. R3 is still the only new Euclidean remainder entering J

From the valid equation H D=F2+J and

    F2=(3/4)LE+(2a_4/3)E+(2a_8/9)L^2+(a_3/2)L+a_-2,

use

    D Pi=cL^2-R1,  D N=L Pi-R2,  D Q=L N-R3.             (5)

The definitions of alpha,beta1,gamma cancel the L^2, L Pi and L N terms and
give the exact identity

    J=-alpha R1-beta1 R2-gamma R3
      -(2a_4/3)E-(3D0/4+a_3/2)L-a_-2.                   (6)

Thus R3 is the only genuinely new Euclidean quotient-chain remainder entering
J at this stage. Since gamma=1/(8eta) is nonzero, (6) can be solved for R3.
This is a valid structural reduction, not a contradiction.

## 3. Retracted inference

The former version used the displayed seventh-tail relation

    rem_D(LJ)+rem_D(EH)+X2+Y2
      -18 rem_D(R7)-18 Z8=0                             (7-old)

and deduced

    deg rem_D(LJ+EH-18R7)<=s-1.                         (8-old)

Both steps crossed the forced scalar order incorrectly.

For the actual scoped target

    T_1=...=T_(6beta-2)=0,
    T_(6beta-1)=sigma!=0,

one has

    P6=[D^6 S_-]_+=sigma t+rho,

not zero. If P7=[D^7S_-]_+, then

    P7=D P6+W6,        deg W6<beta.

Therefore the corrected remainder relation is

    rem_D(LJ)+rem_D(EH)+X2+Y2
      -18 rem_D(R7)-18 Z8 = -18 W6,                     (7)

with only the generic bound deg W6<beta. No `s-1` degree drop follows.

The previous claims (8-old), its beta=9 specialization, and the interpretation
as an extra tail-forced Hankel drop are RETRACTED.

## 4. Correct current frontier

For (beta,s)=(9,7), equivalently deg R=16, the surviving structure is

    quotient chain Pi,N,Q
      + one new Euclidean remainder R3,

but there is presently no proved extra degree bound on R3 from the sixth or
seventh polynomial parts.

The sixth block expression

    E6=18 Omega D+LH+E Pi+X1+Y1-18Z7

must instead satisfy

    E6=-18(sigma t+rho),

so it is a nonconstant linear polynomial and its t coefficient is the known
forced scalar carrier. This is the correct next object to exploit, preferably
with fixed Magnus constants and source-root character information.

The Euclidean/Hankel identity `[Pi^2/D]_+=(3/8)Q` remains valid, but it only
explains cancellation of the high quotient-level part. It does not annihilate
the surviving linear forced-scalar remainder.
