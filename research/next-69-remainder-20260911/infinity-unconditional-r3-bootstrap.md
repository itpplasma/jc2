# Unconditional infinity bootstrap for the third remainder

11 September 2026. AUTHOR PROOF at the corrected p=6,beta=9,deg R=16 frontier; independent review pending. This strengthens `infinity-r3-support-drop.md` without assuming that the first associated-graded quotient of L^2 by D is nonzero. It uses only the valid first-five system and the previously proved strict infinity filtration drop.

## 1. Weighted degree inputs

Let W=W_delta be the infinity filtration

    W(sum f_j(z)t^j)=max_j(deg_z(f_j)+delta*j),

where delta>0 is the actual infinity slope. The infinity proper-power theorem gives

    W(D)=9delta,
    W(L)<45delta,
    W(E)<54delta.                                        (1)

For

    Pi=(3/8)[L^2/D]_+,
    N=[L Pi/D]_+,
    Q=[L N/D]_+,

monic division gives

    W(Pi)<81delta.                                       (2)

The valid first-five relation

    E=A0 L+B0 Pi+C0 N+D0

has C0!=0, so

    W(N)<=max(W(E),W(L),W(Pi),0)<81delta.                 (3)

The direct expression for H=[F2/D]_+ gives

    W(H)<90delta,                                        (4)

and

    H=alpha Pi+beta1 N+gamma Q,
    gamma!=0,

therefore

    W(Q)<90delta.                                        (5)

## 2. The R2 relation forces W(L)+W(Pi)<90delta

The exact valid first-five identity for

    R2=L Pi-DN

is

    R2=6 kappa E+6 lambda L+6 mu
       +(10a5/9)H-6A5C4 Pi+6Omega,

with

    Omega=o_N N+o_Q Q.

Equations (1)-(5) imply

    W(R2)<90delta.                                       (6)

Also

    W(DN)<9delta+81delta=90delta.                         (7)

Suppose W(LPi)>=90delta. Since weighted degree is additive on the nonzero product LPi, while DN has strictly smaller weight, the leading symbol of LPi cannot cancel in

    R2=LPi-DN.

This would give W(R2)>=90delta, contradicting (6). Hence

    **W(L)+W(Pi)=W(LPi)<90delta.**                        (8)

This statement is independent of whether the top graded quotient [L_*^2/D_*]_+ vanishes.

## 3. Unconditional R3 bound

Monic division gives

    W(N)<=W(L)+W(Pi)-9delta<81delta.                      (9)

We now use both (3) and (8). Put l=W(L)/delta and p1=W(Pi)/delta. Then

    l<45,      l+p1<90,

and

    W(N)/delta < min(81, max(54,l,p1)).                  (10)

In every case

    W(L)+W(N)<99delta.                                   (11)

Indeed, if the maximum in (10) is 54, use l<45; if it is l, use 2l<90; if it is p1, use l+p1<90.

Likewise (5) gives

    W(DQ)<9delta+90delta=99delta.                         (12)

Therefore for

    R3=LN-DQ

one has the unconditional strict bound

    **W(R3)<99delta.**                                    (13)

## 4. Laurent support consequence

Write

    R3=sum_(j=0)^8 r_j(z)t^j.

Equation (13) implies

    deg_z r0<99delta.                                    (14)

Since r0 is source-root invariant, r0 belongs to C(x), x=z^9. The signed strip gives delta<=alpha. Hence every positive x-exponent of r0 satisfies

    **deg_x^+(r0)<=11alpha-1.**                           (15)

Combined with the zero-end bound,

    supp_x(r0) subset [-14Delta+3, 11alpha-1].            (16)

This is valid in BOTH infinity branches.

If the first graded quotient [L_*^2/D_*]_+ is nonzero, the stronger theorem in `infinity-first-quotient-dichotomy.md` gives

    W(R3)<81delta,
    deg_x^+(r0)<=9alpha-1.                               (17)

Thus the only loss in the degree-drop branch is two possible x-degrees at the upper end; it is no longer an uncontrolled branch.

## 5. Scope

No tail after the prescribed nonzero scalar is set to zero. The argument uses only the strict infinity composition drop, monic division, and identities already contained in the valid first-five zero-tail range.

The result does not yet force r0 to vanish. It converts the infinity problem from an arbitrary rational-function question to a substantially shorter finite Laurent band, and leaves the first-symbol t-degree<=4 branch as a refinement problem rather than a separate functional escape.
