# Shape of the first zero-end remainder slice

11 September 2026. AUTHOR PROOF combining
`zero-end-remainder-slice-vanishing.md` and
`zero-end-root-correction.md`; independent review pending. This is an endpoint
shape theorem, not a sector exclusion or unrestricted JC2 proof.

## 1. First nonzero remainder slice

Keep p=6,beta=9,s=7 and Delta=beta-alpha. Let

    a=ord_x Rhat=ord_x Lhat,

where the equality follows from monic division

    Rhat=Lhat Dhat+Ehat:

if Rhat has zero slices below a, its quotient and remainder do as well, and a
nonzero Lhat_a implies Rhat_a is nonzero.

Write

    U(w)=Lhat_a(w) !=0,
    R_a(w)=[x^a]Rhat.

Assume a<=5. The marked-multiplicity theorem gives

    (w-kappa)^M divides R_a,
    M=(6-a)Delta.                                        (1)

Since deg_w Rhat<=16,

    R_a=(w-kappa)^M K(w),
    deg K<=16-M.                                         (2)

At x=0 let

    H(w)=Dhat(0,w),      deg H=9.

Because a is the first nonzero remainder order, the x^a Euclidean division is
simply

    R_a=U H+E_a,       deg E_a<9,                        (3)

so U is the monic polynomial quotient of R_a by H. In particular

    deg U=deg R_a-9                                     (4)

because U is nonzero.

## 2. Shallow root-correction bound

The root-correction dichotomy proves

    either a>=ceil((3Delta+1)/2),
    or deg U<=5.                                         (5)

Suppose the shallow alternative

    a<ceil((3Delta+1)/2).                                (6)

Then (4)-(5) give

    deg R_a<=14.                                         (7)

Combining (1)-(2) with nonzero R_a therefore yields the necessary inequality

    (6-a)Delta=M<=14,                                    (8)

and more precisely

    deg K<=14-M.                                         (9)

This is stronger than the bare global degree-sixteen bound.

## 3. Consequences for the beta=9 coprime endpoint slopes

For the admissible values

    Delta in {1,2,4,5,7,8},

the already proved baseline x-orders are

    Delta :       1  2  4  5  7  8
    a >=          1  1  2  3  4  4.

Applying (8) whenever that baseline value is shallow gives:

### Delta=8

At a=4,

    M=(6-4)8=16>14,

contradiction. Hence

    ord_x Lhat=ord_x Rhat >=5.                           (10)

### Delta=7

At a=4,

    M=14.

The shallow case is possible only with

    R_4=c (w-kappa)^14,                                  (11)

for one nonzero scalar c. Its quotient U has degree exactly five. Any degree
15 or 16 first slice is impossible at a=4.

### Delta=5

At a=3,

    M=15>14,

so a=3 is impossible and

    ord_x Lhat=ord_x Rhat >=4.                           (12)

### Delta=4

At a=2,

    M=16>14,

so a=2 is impossible and

    ord_x Lhat=ord_x Rhat >=3.                           (13)

At a=3 the shallow bound requires

    R_3=(w-kappa)^12 K(w),      deg K<=2.                (14)

### Delta=2

At a=1, M=10 and the shallow bound gives

    deg K<=4.                                             (15)

### Delta=1

At a=1, M=5 and the shallow bound gives

    deg K<=9.                                             (16)

Here nonzero quotient additionally requires deg R_1>=9, so deg K>=4.

## 4. Interpretation

The first endpoint correction is no longer an arbitrary polynomial of degree
at most sixteen. Original descent fixes a large marked factor, while the tail
quotient equations cap the quotient degree. In the steep endpoint cases this
either raises the x-order of the first correction or leaves a very small
finite-dimensional slice, e.g. the one-scalar form (11).

The Delta=7,a=4 case is especially sharp: the complete first remainder slice
is fixed up to one scalar before the full Jacobian mode equation is imposed.
The universal endpoint-mode theorem then determines the compatible first B
correction up to the corresponding fixed Magnus mode.

## 5. Next target

The immediate finite calculations are:

1. insert (11) into the full endpoint Jacobian mode equation for Delta=7;
2. insert the degree-at-most-two K in (14) for Delta=4;
3. compare the resulting fixed-Magnus endpoint modes with the marked factor
   H=(w-kappa)^Delta J(w) and the first-five relation.

Any contradiction in these small slices removes a complete alpha/beta endpoint
case. No such contradiction is asserted in this note.