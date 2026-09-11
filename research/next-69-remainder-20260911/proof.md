# The next 6,9 frontier: third quotient and forced-scalar carrier

11 September 2026. AUTHOR PROOF; independent review pending. This supersedes
the earlier version of this file at the point where it called the sixth and
seventh polynomial parts zero. The correction is recorded separately in
`forced-scalar-correction.md`. Original unrestricted JC2 remains OPEN.

## 1. Scope and valid first-five prefix

Let K have characteristic zero, D in K[t] monic of degree beta, and

    A=D^6+R,    R=LD+E,
    3 beta/4 < s:=deg L < 4 beta/5,    deg E<beta.

Retain every effective Magnus coefficient in

    S=sum_(r=-5)^9 a_r A^(r/6),    a_9=1,

and write

    S_- = sum_(ell>=1) T_ell t^-ell.

The forced scalar target is

    T_1=...=T_(6 beta-2)=0,
    T_(6 beta-1)=sigma !=0.                              (1)

For j<=5, j beta<=5 beta<=6 beta-2, so

    [D^j S_-]_+=0,                    1<=j<=5.            (2)

All first-five quotient/carry equations from the predecessor packets are
therefore valid here.

Set

    Pi=(3/8)[L^2/D]_+,
    N =[L Pi/D]_+,
    Q =[L N/D]_+,
    V=L Pi-ND.

Their expected degrees are

    deg Pi=2s-beta,
    deg N =3s-2beta,
    deg Q =4s-3beta>0,

and [LQ/D]_+=0 in the strict range above. For beta=9,s=7 these are 5,3,1.

Let

    H=[F2/D]_+, J=[F3/D]_+, K4=[F4/D]_+, M=[F5/D]_+.

The valid five-block chain is

    F1=Pi D-H,
    H D=F2+J,
    J D=F3+K4,
    K4 D=F4+M-N/6,
    M D=F5-V/6+Omega.                                   (3)

## 2. Three-quotient form from the valid prefix

The quadratic elimination identity gives

    U Pi+N/6=eta E+theta L+iota.                          (4)

Here

    s > 2s-beta > 3s-2beta >0.

If eta=0, degree comparison forces theta=U=0 and then makes the nonconstant N
a scalar. Hence

    eta!=0.                                              (5)

Thus

    E=A L+B Pi+C N+D0,
    A=-theta/eta, B=U/eta, C=1/(6eta).                   (6)

Dividing F2 by D retains the third quotient:

    H=alpha Pi+beta1 N+gamma Q,                           (7)

with

    alpha=2A+16a_8/27,
    beta1=3B/4,
    gamma=3C/4=1/(8eta).

The fifth-equation correction is still explicit:

    Omega=(-A/6-8a_8/243)N-(B/16)Q.                      (8)

The identities used here involve only the valid first-five zero-tail range.

## 3. Exact cubic block reductions

Before any polynomial division one has

    F7+(2/9)L F2+(1/18)E F1 = R7,                        (9)

    R7=-(5a_5 E^2+8a_4 EL+3a_3 L^2
          +24a_-1 E+24a_-2 L)/216,

    F8+(5/18)L F3+(1/9)E F2 = R8,                        (10)

    R8=-(2a_4 E^2+3a_3 EL+a_2 L^2
          +12a_-2 E+12a_-3 L)/54,

    F9+(1/3)L F4+(1/6)E F3 = R9,                         (11)

    R9=-(3a_3 E^2+4a_2 EL+a_1 L^2
          +24a_-3 E+24a_-4 L)/72.

These are exact p=6 instances of the universal block-ladder structure and are
unaffected by the forced-scalar correction.

## 4. The sixth polynomial part is the forced-scalar carrier

Define

    X1=[LJ/D]_+,    Y1=[EH/D]_+,    Z7=[R7/D]_+.

The block calculation gives exactly

    [D^6 S_-]_+
      =-Omega D-(LH+E Pi+X1+Y1)/18+Z7.                  (12)

But by (1), D^6 is monic of degree 6 beta and therefore

    P6:=[D^6 S_-]_+=sigma t+rho                         (13)

for some rho in K. Consequently the correct sixth relation is

    E6:=18 Omega D+LH+E Pi+X1+Y1-18Z7
       =-18(sigma t+rho).                                (14)

Thus

    deg E6=1,             [t]E6=-18 sigma !=0.           (15)

The previous version incorrectly set E6=0.

For beta=9,s=7 the Euclidean/Hankel identity

    [Pi^2/D]_+=(3/8)Q                                    (16)

still explains cancellation of the higher quotient-level part. It does NOT
annihilate the surviving linear polynomial (14). The correct content of the
sixth level is therefore the forced scalar itself, not a new zero-rank
condition.

## 5. Seventh level and why no s-1 degree drop follows

Define

    X2=[LK4/D]_+,    Y2=[EJ/D]_+,    Z8=[R8/D]_+,

and remainders

    r_LJ=LJ-DX1,
    r_EH=EH-DY1,
    r_7=R7-DZ7.

The same block algebra gives

    18 Omega D^2 +(LH+E Pi)D+LJ+EH+X2+Y2
       -18R7-18Z8 = -18 P7,                              (17)

where

    P7=[D^7S_-]_+.

Writing D^6S_-=P6+N6 with N6 strictly negative yields

    P7=D P6+W6,
    W6=[D N6]_+,              deg W6<beta.               (18)

Subtracting D times (14) from (17) therefore gives

    r_LJ+r_EH+X2+Y2-18r_7-18Z8 = -18W6.                 (19)

Equation (19) has only the generic sub-beta bound. The earlier claim that its
right side vanished, and hence that
`deg rem_D(LJ+EH-18R7)<=s-1`, is retracted.

## 6. Surviving R3 structure

Set c=3/8 and the Euclidean remainders

    R1=cL^2-DPi,
    R2=LPi-DN,
    R3=LN-DQ.                                            (20)

The valid first-five relations put

    R1,R2 in Span_K{L,Pi,N,Q,1}.                         (21)

Moreover H D=F2+J gives the exact identity

    J=-alpha R1-beta1 R2-gamma R3
      -(2a_4/3)E-(3D0/4+a_3/2)L-a_-2.                   (22)

Thus R3 is still the only genuinely new Euclidean quotient-chain remainder
entering J at this stage. Since gamma!=0, (22) can be solved for R3. What is
retracted is only the claimed extra degree bound on R3.

## 7. Correct current target

For (beta,s)=(9,7), equivalently deg R=16, the correct frontier is

    quotient chain Pi,N,Q
      + one new remainder R3
      + the nonconstant linear forced-scalar carrier E6. (23)

A valid continuation must now do one of the following:

1. compute the linear coefficient of E6 from (6)-(8),(20)-(22) and show it is
   incompatible with fixed Magnus constants and the source-root character;
2. prove a different remainder/Hankel identity using only tails below the
   forced-scalar index;
3. force composition/degree reduction before the sixth polynomial part.

It must NOT set [D^6S_-]_+ or [D^7S_-]_+ to zero. The beta=9 degree-16 family
remains OPEN after this correction.
