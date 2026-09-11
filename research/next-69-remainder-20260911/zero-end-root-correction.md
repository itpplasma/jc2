# Zero-end root-correction dichotomy

11 September 2026. AUTHOR PROOF conditional on the corrected beta=9 first-five
system, the signed-strip polynomial descent packet, and the endpoint results
recorded in `zero-end-dichotomy.md`. Independent review pending. This is a
structural endpoint lemma, not a sector exclusion or unrestricted JC2 proof.

## 1. Setup

Keep

    p=6, beta=9, s=7, Delta=beta-alpha,

and the hatted monic Euclidean chain

    Dhat, Lhat, Pihat, Nhat

in C[x,w]. At x=0 the exact sixth-power argument gives

    H(w):=Dhat(0,w),          deg_w H=9,
    x | Lhat.

Write

    a=ord_x(Lhat) >=1,
    Lhat=x^a U(w)+O(x^(a+1)),       U!=0,

and let

    d=deg_w U <=7.

Let

    b=ord_x(Pihat).

The exact quotient identities are

    Pihat=(3/8)[Lhat^2/Dhat]_+,
    Nhat=[Lhat Pihat/Dhat]_+,

where [ ]_+ is monic polynomial quotient in w over C[x].

The preceding zero-end dichotomy proves that either

    b>=3Delta+1,                                          (1)

or, if b<3Delta+1,

    ord_x(Nhat)=b+4Delta,
    deg_w(Pi_b)<=3,                                      (2)

where Pi_b is the first nonzero x-slice of Pihat.

## 2. First quotient slice

Because Dhat is monic and Dhat(0,w)=H, the coefficient of x^(2a) in the
quotient Pihat is exactly

    (3/8) quo_w(U^2,H).                                  (3)

If d<=4 this quotient is zero because deg U^2<9.

If d>=5, (3) is nonzero, so

    b=2a,
    deg_w Pi_b=2d-9.                                     (4)

There is no cancellation in (4): H is monic of degree nine and U^2 has
nonzero leading coefficient.

## 3. Second quotient slice rules out degree six or seven in the shallow case

Assume the shallow alternative

    b<3Delta+1.                                          (5)

If d<=4 there is nothing to prove. Suppose d>=5. By (4), b=2a. From (5),

    a<4Delta.                                            (6)

Indeed 2a<3Delta+1 implies a<=floor(3Delta/2), which is strictly below
4Delta for every Delta>=1.

The first possible x-slice of the second quotient Nhat occurs at x^(a+b) and
is

    quo_w(U Pi_b,H).                                     (7)

But (2) says the actual first nonzero Nhat slice is at x^(b+4Delta), which is
strictly later than x^(a+b) by (6). Hence (7) must vanish. Since H is monic of
degree nine and U Pi_b is nonzero,

    deg_w U + deg_w Pi_b <=8.                            (8)

Substituting (4) into (8) gives

    d+(2d-9)<=8,
    3d<=17,
    d<=5.                                                (9)

Thus a shallow Pihat forces

    deg_w U<=5.                                          (10)

Moreover, if d=5, equations (4) give

    b=2a,
    deg_w Pi_b=1.                                        (11)

## 4. Root-correction form of the dichotomy

Combining the preceding argument with (1) gives the stronger endpoint
statement

    either  ord_x(Pihat)>=3Delta+1,
    or      deg_w L_a<=5,                                (12)

where L_a=U is the first nonzero x-slice of Lhat.

A slightly more intrinsic version removes Pihat from the first alternative.
If deg_w U>=6 then (4) applies, so b=2a. Equation (12) therefore forces

    2a>=3Delta+1,

hence

    ord_x(Lhat)=a >= ceil((3Delta+1)/2).                  (13)

Therefore

    **either**  ord_x(Lhat)>=ceil((3Delta+1)/2),
    **or**      deg_w(first nonzero x-slice of Lhat)<=5.  (14)

This lifts the previous quotient-level dichotomy to the actual approximate-root
correction Lhat. The global w-degree of Lhat is at most seven, so the shallow
branch loses at least its two highest possible w-degrees.

## 5. Scope and next step

No endpoint genericity is used. The only ingredients are monicity, the exact
first-five relation, and the already proved x-adic position of the first Nhat
slice in the shallow branch.

The shallow degree-five endpoint is especially rigid: its first quotient slice
Pi_b is linear by (11), while the first Nhat slice is delayed by 4Delta powers
of x. The next useful calculation is to combine this with the marked endpoint
factor

    H(w)=(w-kappa)^Delta J(w),        deg J=alpha,

and the full hatted first-five/Jacobian equations. A proof that the degree-five
slice is impossible would improve (14) to degree at most four or force deep
x-divisibility; either outcome would propagate down the quotient chain.

No such stronger conclusion is asserted here.