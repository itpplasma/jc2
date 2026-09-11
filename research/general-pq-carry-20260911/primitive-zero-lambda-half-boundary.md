# Exclusion of the lower edge s=g/2 in the primitive lambda=0 square core

11 September 2026. AUTHOR PROOF; independent review pending. This continues
`primitive-zero-lambda-square-reduction.md`,
`primitive-zero-lambda-intermediate-band.md`, and
`primitive-zero-lambda-remainder-degree-collapse.md`.

Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 square system

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J,                                (1)

where

    deg_t H=g,
    deg_t N=s,
    deg_t R<g,
    J!=0

and the first intermediate-band theorem gives

    R in C[t^beta].                                      (2)

Assume the lower edge

    **s=g/2.**                                            (3)

We prove that no actual branch satisfying (1)-(3) exists.

## 2. The Euclidean quotient is scalar

Let

    u=lc_t(N) !=0.

Since deg N^2=2s=g=deg H and H is monic, Euclidean division gives

    **Q=u^2 in K^*.**                                    (4)

Put

    N=u M,

where M is monic of t-degree s.  Then (1) gives

    **H=M^2-R/u^2.**                                     (5)

If R is t-constant, then [H,R]=0 and (1) reduces to

    [N,Q]=(8/3)J !=0.                                    (6)

But Q=u^2 is t-constant, so

    [N,Q]=-N_t (u^2)_z.

For s>1 this is either zero or has t-degree s-1>0 and cannot be a nonzero
scalar.  The residual applications have s=g/2>1.  Therefore R cannot be
constant.

Write

    r=deg_t R>0.                                         (7)

The degree-collapse theorem gives

    r<=3s-g=s,
    deg_t H_z<=s-r<s.                                    (8)

## 3. Case r<s

Differentiate (5):

    H_z=2 M M_z + 2 R u'/u^3.                            (9)

If M_z were nonzero, then

    deg_t(M M_z)>=s,

whereas the second term in (9) has degree r<s and the left side has degree
strictly below s by (8).  Hence

    **M_z=0.**                                           (10)

Thus

    H_z=2R u'/u^3.                                       (11)

Using Q=u^2, the bracket identity becomes

    (8/3)J
      =-2u^2u'M_t -4(u'/u^3) R R_t
      =-(2u'/u^3)(u^5 M_t+2RR_t).                       (12)

Since J!=0, u'!=0.  Therefore every nonconstant t-coefficient of

    u^5 M_t+2RR_t                                        (13)

must vanish.

Now

    deg M_t=s-1,
    deg(RR_t)=2r-1.

If s!=2r, the larger of these degrees occurs in exactly one summand of (13),
with nonzero leading coefficient, contradiction.

If s=2r, write c=lc(R).  The coefficient of t^(s-1) in (13) is

    s u^5 +2r c^2=s(u^5+c^2).

Hence

    u^5=-c^2 in C^*.

Differentiating gives u'=0, contradicting J!=0 in (12).

Thus r<s is impossible.

## 4. Case r=s

Now (8) gives

    deg_t H_z<=0.                                        (14)

From (9), if deg M_z>0 then deg(MM_z)>s and no term can cancel it.  Therefore

    M_z=v'(z)                                            (15)

is t-constant.  Write c=lc(R).  The positive-degree part of (9) must vanish:

    v' M +(u'/u^3)R is t-constant.                       (16)

If u'=0, the monic positive-degree part of M forces v'=0, and then the left
side of (1) is zero, impossible.  Hence u'!=0.  Comparing leading terms in
(16) gives

    v'=-c u'/u^3.                                        (17)

Consequently all positive-degree coefficients of R-cM vanish, so

    R-cM=d(z)                                            (18)

is t-constant.  Since R has constant coefficients, differentiating (18)
recovers (17).

Equation (9) becomes t-constant, and using R_t=cM_t the bracket identity gives

    (8/3)J
      =-2u^2u'M_t -4(u'/u^3)(R-cM)cM_t
      =M_t * K(z)                                        (19)

for a coefficient-field scalar K(z).

But deg M_t=s-1>0.  A nonzero multiple of M_t cannot be t-constant, while
K=0 would make the right side of (19) zero.  Both contradict J!=0.

Thus r=s is impossible.

## 5. Conclusion

Every possibility for R has been excluded.  Therefore:

**Half-boundary theorem.**  In the primitive lambda=0 square core, with
satisfying the first intermediate-band hypotheses, the lower edge

    **deg_t N=s=g/2**

admits no actual branch.

This includes the cheapest genuine beta=5,d=4,g=20 case at s=10 in one
all-parameter argument.  It is independent of resultant parity and does not
set any post-scalar tail coefficient to zero.

The next unresolved degree is therefore strictly above g/2.  For
(beta,d,g)=(5,4,20) the remaining first-band values are s=11,12,13; for
(beta,d,g)=(7,3,21) the integer lower edge is already s=11>g/2 and is not
covered by this theorem.
