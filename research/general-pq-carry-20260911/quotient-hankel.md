# Euclidean quotient chain and Hankel degree drop

11 September 2026. AUTHOR PROOF; independent review pending. This note isolates
an exact polynomial-division mechanism used implicitly by the later 6,9 carry
calculations. It does not prove a new JC2 sector by itself.

## 1. Quotient chain

Let D be monic of degree beta and let L have degree s<beta. Fix c in the
coefficient field and define

    C0=c L,
    C1=c [L^2/D]_+,
    C_(n+1)=[L C_n/D]_+   for n>=1,                       (1)

as long as the displayed quotient is nonzero. Write the exact remainders

    L C_n=D C_(n+1)+R_(n+1),   deg R_(n+1)<beta.          (2)

For the p=6,q=9 packets one has c=3/8 and

    C0=(3/8)L, C1=Pi, C2=N, C3=Q, ... .                  (3)

If the expected degrees are positive, then

    deg C_n=(n+1)s-n beta,
    lc(C_n)=c lc(L)^(n+1).                                (4)

This follows inductively from monicity of D.

## 2. Adjacent Hankel minors lose degree

Define

    H_n=C_(n+1)^2-C_n C_(n+2).                            (5)

Then

    D H_n=C_n R_(n+2)-C_(n+1)R_(n+1).                    (6)

Indeed substitute (2) twice:

    D C_(n+1)^2-D C_n C_(n+2)
     =C_(n+1)(L C_n-R_(n+1))
       -C_n(L C_(n+1)-R_(n+2)).

Consequently

    deg H_n < max(deg C_n,deg C_(n+1))                    (7)

whenever the right side is nonzero. In the decreasing-degree regime this is
simply deg H_n<deg C_n. Thus the quotient sequence is automatically close to
a rank-one Hankel sequence even before any tail equation is imposed.

More general 2x2 Hankel minors obey the recursion

    D(C_i C_j-C_(i-1)C_(j+1))
      =L(C_i C_(j-1)-C_(i-1)C_j)
        -C_i R_j+C_(i-1)R_(j+1),                         (8)

which propagates the same degree-drop structure.

## 3. The beta=9,s=7 6,9 boundary

Here

    deg L=7, deg Pi=5, deg N=3, deg Q=1.

Equations (5)-(7) give, without any scalar-tail hypothesis,

    deg(Pi^2-(3/8)L N)<7,
    deg(N^2-Pi Q)<5.                                     (9)

Likewise (8) gives

    deg(Pi N-(3/8)L Q)<7.                                (10)

In particular

    [Pi^2/D]_+=(3/8)Q.                                   (11)

The sixth polynomial-part equation obtained by continuing the existing
second-quotient chain reduces exactly to (11); it therefore supplies NO new
scalar obstruction at this boundary. Treating that equation as a fresh rank
condition would merely re-prove a Euclidean quotient identity.

This explains why the next genuine information must come from the following
remainder equation, not from another quotient of the same leading Hankel
minor.

## 4. Why this matters for the general p,q programme

The universal block generating function controls how the F_k interact before
division by D. Equations (1)-(8) control the second operation: repeated
polynomial-part extraction against the actual monic D. The carry programme is
therefore naturally the interaction of two exact structures:

    block integrability: partial_L F_k=partial_E F_(k+1),
    Euclidean Hankel drop: D H_n=C_n R_(n+2)-C_(n+1)R_(n+1).

This formulation is independent of the hard-coded positions of the 6,9 fixed
quadratic blocks. The p=8,q=12 system has the same two structures but its fixed
A^(3/2) chain enters one block later.

A plausible universal theorem would show that the tail equations force the
Hankel defects (5),(8) to lose more degree than Euclidean division alone
allows, eventually yielding either exact rank one/composition or a source-
character obstruction. That statement is not proved here.

## 5. Scope

The exact identities are valid over arbitrary coefficient fields and require
no nonzero Magnus parameter. The degree statements assume the displayed
quotients have their expected positive degrees. No finite-field search result
is used as proof, no abstract scalar point is identified with a Keller branch,
and no historical novelty is claimed.

## 6. Exact remainder hostile control

The next-remainder equation has no universal degree-loss content by itself.
For monic `D`, put `g=gcd(D,L)` and consider

    rem_D(LJ+F)=mu W,       deg W<beta,       mu != 0.

This has a solution exactly when

    g | (mu W-F).                                      (12)

If `g=1`, every `W` of degree below `beta` occurs, including degree
`beta-1`; if `g != 1`, (12) is only an ordinary common-factor condition and
contains no `p,q` or source-character information. If earlier equations leave
an affine residue space `Jbar=J0+V` in `K[t]/(D)`, a stricter bound
`deg W<=delta<beta-1` additionally requires

    pi_(>delta)(Jbar*Lbar + Fbar)=0,                       (13)

which is not supplied by the quotient-Hankel identities.

An exact nonprimitive control is

    D=(t+1)^3,       L=t^2+t-2,

with arbitrary Magnus coefficient `c` and

    C0=cL,  C1=c(t-1),  C2=c,  C3=0.

The recurrence `L C_n=D C_(n+1)+R_(n+1)` gives

    R1=c(-3t^2-2t+5),
    R2=c(-3t^2-6t+1),
    R3=c(t^2+t-2),

and

    H0=C1^2-C0*C2=3c^2(1-t),
    deg H0=1=deg C0-1.                                  (14)

Moreover `gcd(D,L)=1` and
`J=-(11t^2+12t+5)/8` satisfies `rem_D(LJ)=t^2`, the maximal possible
remainder degree. The zero/Magnus stratum `c=0` is retained. Therefore the
first unsupported implication is the external restriction (13), or an
incompatible source-character eigenspace; it cannot be obtained from another
Euclidean quotient. Replay: `check_quotient_hankel_remainder_control.py`.
