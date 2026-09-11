# Dual-track update: general p,q structure and the next p=6,q=9 remainder

11 September 2026. Original unrestricted JC2 remains OPEN. All new general
claims below are AUTHOR PROOFS, independent review pending.

## General p,q track

The p=8,q=12 exact line exclusions motivated, but are not used to prove, a
now-exact p,q-independent block package in `research/general-pq-carry-20260911/`.
The retained structures are:

1. block compiler

       k=(p-1)i+p j-r;

2. universal boundary syzygy

       F_p=-(L/p)F_1;

3. differential chain

       partial_L F_k=partial_E F_(k+1);

4. generating function and weighted Euler equation;

5. Euclidean quotient/Hankel degree-drop identities;

6. the new mixed ladder theorem (`ladder-operator.md`)

       p^m partial_L^a partial_E^b F_(k+a(p-1)+bp)
        =(-1)^m prod_(h=0)^(m-1)(L partial_L+k+ph)F_k;

7. the new safe actual-tail theorem (`order-lower-bound.md`) for p<q<2p:

       nu_r >= (-r)beta                                      r<0,
       nu_r >= max(1,(p-1-r)beta-s)                         1<=r<=p-2,
       nu_(p-1)>=1,
       nu_r >= max(1,(2p-2-r)beta-2s)                       p+1<=r<=q.

   Off the clipped value one, equality is forced by a unique nonzero leading
   term. This theorem explicitly avoids the retired leading-degree proxy and
   accepts its p=6,beta=9,D=t^9+1,R=t^16,r=5 countercontrol.

The exact p=8,q=12 wave-4 exclusions are therefore universality controls, not
the source of a new theorem. The common structural object is now the block
Laurent series plus Euclidean polynomial-part extraction against D.

The pilot modular campaign completed with full rank and no modularly consistent
sample. The massive follow-up completed with 4,089,600 sampled systems and
1,704 verified compressed artifacts. It found exactly two modularly consistent
records, both in the sparse beta=3 family described in the committed exact
replay. The replay now probes the omitted rows and finds the common first
nonzero coefficient \([t^{-25}]S=-7/384\), so the records are truncated-tail
controls rather than full scalar survivors. No source-descent or JC2
interpretation remains attached to them.

## p=6,q=9 frontier track

For

    3beta/4<s=deg L<4beta/5,

including beta=9,s=7 (deg R=16), define

    Pi=(3/8)[L^2/D]_+, N=[L Pi/D]_+, Q=[L N/D]_+.

The old cross-block relation forces eta!=0 and

    E=A L+B Pi+C N+D0,
    H=alpha Pi+beta1 N+gamma Q, gamma=1/(8eta).

Three independently compiled cubic block reductions give exact quadratic
remainders R7,R8,R9. They show that the sixth polynomial-part equation at
beta9,s7 is only the already-known Euclidean/Hankel identity

    [Pi^2/D]_+=(3/8)Q.

The next, seventh equation is the first nonredundant one. In the notation of
`research/next-69-remainder-20260911/proof.md`, subtracting D times the sixth
equation yields

    rem_D(LJ)+rem_D(EH)+X2+Y2-18 rem_D(R7)-18 Z8=0.

Moreover the first two Euclidean remainders

    R1=(3/8)L^2-DPi,
    R2=L Pi-DN

already lie in Span{L,Pi,N,Q,1}, while

    R3=LN-DQ

is the only new Euclidean state entering J:

    J=-alpha R1-beta1 R2-gamma R3
      -(2a_4/3)E-(3D0/4+a_3/2)L-a_-2.

The seventh tail equation forces the genuine extra degree drop

    deg rem_D(LJ+EH-18R7) <= s-1.

For beta=9,s=7 this improves the generic Euclidean remainder bound from 8 to
6. Thus the correct next target is to convert this extra remainder/Hankel drop
into a bound on R3, exact rank-one/composition, or a fixed-constant source
character obstruction. The family (9,16) remains OPEN; no false completion is
claimed.

The beta=11,deg R=20 family lies one quotient level farther because
[LQ/D]_+ already has positive degree. It is not covered by the strict range of
the present p=6 note and remains OPEN. A valid proof there must retain that
additional quotient rather than extrapolate the beta9 equations.

## Next stopping rule

Do not spend another wave on an automatically redundant polynomial quotient.
The quotient-Hankel identity identifies those. Seek a theorem that makes the
TAIL-FORCED remainder degree drop stronger than Euclidean division alone.
The desired general form is:

    block ladder/integrability
      + Euclidean Hankel chain
      + tail equations
      => extra Hankel-defect drop
      => composition OR source-character obstruction.

If the resulting survivor equations merely restate the original residual
properness problem, stop and switch back to the independent same-branch
valuation programme.
