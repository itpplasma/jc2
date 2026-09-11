# Infinity first-quotient dichotomy and four-step filtration bootstrap

11 September 2026. AUTHOR PROOF at the corrected p=6, beta=9, deg R=16 frontier; independent review pending. This uses only the valid first-five tail equations, the already proved infinity proper-power reduction, and monic Euclidean division. It does not use the retracted post-scalar zero-tail claim.

## 1. Infinity filtration

Let

    delta=max_j deg_z(u_j)/j >0

be the infinity slope and let W(F) denote the induced weighted degree

    W(sum f_j(z)t^j)=max_j(deg_z(f_j)+delta*j).

The infinity theorem and `infinity-r3-support-drop.md` prove, for the unique monic approximate sixth root D,

    W(D)=9 delta,
    A=D^6+R, deg_t R=16,
    W(R)<54 delta.

Writing R=LD+E and using monic division in the associated graded gives

    W(L)<45 delta,               W(E)<54 delta.            (1)

Put

    Pi=(3/8)[L^2/D]_+,
    N =[L Pi/D]_+,
    Q =[L N/D]_+,
    R2=L Pi-DN,
    R3=L N-DQ.

Monic division gives the general bounds

    W(Pi)<=2W(L)-9delta,
    W(N) <=W(L)+W(Pi)-9delta,
    W(Q) <=W(L)+W(N)-9delta.                              (2)

## 2. First-five equations improve N,Q and R3

At the corrected beta=9 frontier the valid first-five relation is

    E=A0 L+B0 Pi+C0 N+D0,                                (3)

with B0,C0 nonzero complex constants. Therefore

    W(N)<=max(W(E),W(L),W(Pi),0)<81delta.                 (4)

The polynomial H=[F2/D]_+ has

    F2=(3/4)LE+(2a4/3)E+(2a8/9)L^2+(a3/2)L+a_-2.

By (1),

    W(H)<90delta.                                         (5)

The exact first-five form

    H=alpha Pi+beta1 N+gamma Q,

has gamma!=0, so

    W(Q)<90delta.                                         (6)

Consequently

    W(R3)<126delta.                                       (7)

Already this improves the natural 162delta bound without crossing the forced scalar.

## 3. The R2 identity gives a dichotomy

The valid first-five expression for R2 is

    R2=6 kappa E+6 lambda L+6 mu
       +(10a5/9)H-6A5C4 Pi+6Omega,

where, in the present range,

    Omega=o_N N+o_Q Q

with fixed constants. Equations (1),(4)-(6) imply

    W(R2)<90delta.                                        (8)

Let L_* be the first nonzero infinity associated-graded symbol of L.

If

    [(L_*^2)/D_*]_+=0,                                    (9)

then, since D_* is monic of t-degree 9 and deg_t L_*<=7,

    deg_t L_*<=4.                                        (10)

This is the DEGREE-DROP branch.

Assume instead that the quotient in (9) is nonzero. Then the top quotient survives and

    W(Pi)=2W(L)-9delta.                                   (11)

Set l=W(L)/delta. We bootstrap l using (3)-(8).

First, (8), W(DN)<90delta and R2=LPi-DN show

    3l-9<90,

hence

    l<33.                                                 (12)

With l<33, (11) gives W(Pi)<57delta. Relation (3) gives W(N)<57delta; (5) sharpens to W(H)<78delta; then (6) gives W(Q)<78delta and (8) sharpens to W(R2)<78delta. Since W(DN)<66delta,

    3l-9<78,

so

    l<29.                                                 (13)

Now W(Pi)<49delta, W(N)<54delta, W(H)<74delta, W(Q)<74delta and W(R2)<74delta. Thus

    3l-9<74,

so l<83/3<28. In this range W(N)<54delta and the direct F2 estimate gives

    W(H)<(l+45)delta.

Hence W(Q),W(R2)<(l+45)delta, while W(DN)<63delta. If l>=27, then

    W(LPi)=(3l-9)delta >=72delta

and for l>27 it is strictly larger than (l+45)delta; at l=27 it equals 72delta whereas W(R2)<72delta. In either case neither DN nor R2 can cancel its leading symbol in LPi-DN=R2. Therefore

    **W(L)<27delta.**                                     (14)

Equations (11),(3),(5),(6) now give

    W(Pi)<45delta,
    W(N)<54delta,
    W(H)<72delta,
    W(Q)<72delta.

Finally

    **W(R3)<81delta.**                                    (15)

## 4. Consequence for r0

Write

    R3=sum_(j=0)^8 r_j(z)t^j.

In the NON-DEGREE-DROP branch, (15) gives

    deg_z r0<81delta.                                    (16)

Source-root invariance gives r0 in C(x), x=z^9. The signed strip gives delta<=alpha. Hence

    **deg_x^+(r0)<=9alpha-1.**                            (17)

This sharpens the previous general upper bound 18alpha-1 by almost a factor two.

## 5. Exact remaining branch

The only escape from (14)-(17) is not an arbitrary cancellation. It is the concrete associated-graded condition

    [(L_*^2)/D_*]_+=0,

which is equivalent here to

    deg_t L_*<=4.                                        (18)

Thus the infinity frontier has become a two-branch problem:

1. a nondegenerate quotient branch with W(L)<27delta and deg_x^+(r0)<=9alpha-1;
2. a first-symbol degree-drop branch in which the infinity-leading part of L lives entirely in t-degrees <=4.

The next infinity task is to propagate the degree-drop branch to the next graded L-symbol and determine whether it either remains invisible to the quotient chain (hence cannot support the top r0 coefficient) or eventually enters the nondegenerate branch at a lower filtration level.

No sector exclusion is claimed here.
