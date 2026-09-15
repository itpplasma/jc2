# R9-07 fixed-source origin jet before the first `q` row

Status: AUTHOR PROOF of the source-free origin recurrence specialized to the ACTUAL source value `c=-3b`. No terminal exclusion.

Assume the full `m0=0` fixed-source system of the preceding checkpoint and put

    k=ord_0(q)>=2.

Thus

    A=by+cy^2+O(y^3),
    c=-3b,
    b!=0.                                                   (1)

## 1. Exact window in which `q` cannot contribute

Let `E` be the left side of the corrected equation (2) of the preceding checkpoint. Let `E0` be the specialization obtained by setting `q=0` while retaining the same `A,b,c`. Direct expansion gives

    E-E0=(-3A+3by/2)q^2+3q^4/8.                            (2)

Since `A=by+O(y^2)` and `ord_0 q=k`,

    ord_0(E-E0)=2k+1,                                     (3)

and its leading coefficient is `-(3/2)b q_k^2`, hence nonzero. Therefore the rows through degree `2k` are EXACTLY the source-free rows, while degree `2k+1` is the first row at which `q` necessarily enters.

This proves the maximality of the window directly from the full corrected equation; no support or genericity hypothesis is used.

## 2. Universal recurrence

Set

    x=(c/b)y,
    A=by F(x),
    F(0)=F'(0)=1.                                          (4)

The source-free part of the equation is

    E0=2b^2 y^2 [F^2-2xFF'-F+x].                          (5)

Write

    F=1+sum_(n>=1) v_n x^n.

For `n>=1`, the coefficient of `x^n` in the bracket in (5) is

    (1-2n)v_n +(1-n) sum_(i=1)^(n-1) v_i v_(n-i)
      + delta_(n,1).                                      (6)

Indeed `[x^n](2xFF')=n[x^n]F^2` by symmetrizing the convolution. The `n=1` row gives `v_1=1`; for `n>=2`,

    v_n=-(n-1)/(2n-1) sum_(i=1)^(n-1) v_i v_(n-i).        (7)

Define positive rational numbers

    f_1=1,
    f_n=(n-1)/(2n-1) sum_(i=1)^(n-1) f_i f_(n-i).         (8)

Induction gives

    v_n=(-1)^(n-1) f_n,

and every `f_n` is nonzero because (8) is a sum of positive rational terms.

Combining (3)-(8), every full solution satisfies, for

    2<=j<=2k-1,

    [y^j]A=(-1)^(j-2) f_(j-1) c^(j-1)/b^(j-2).           (9)

## 3. ACTUAL fixed-source specialization

Now use `c=-3b`. The signs in (9) collapse:

    [y]A=b,
    [y^j]A=-3^(j-1) f_(j-1) b,
             2<=j<=2k-1.                                 (10)

Thus every coefficient in the maximal source-free window is a NONZERO explicit rational multiple of the same source scalar `b`, independent of the leading branch.

The first values are

    [y]A   = b,
    [y^2]A= -3b,
    [y^3]A= -3b,
    [y^4]A= -(36/5)b,
    [y^5]A= -(783/35)b,                                   (11)

whenever the displayed index lies in the window. Here

    f_1=1, f_2=1/3, f_3=4/15, f_4=29/105.

In particular `k>=2` always gives the new fixed-source identity

    [y^3]A=-3b.                                           (12)

For larger origin order, (10) supplies progressively more nonhomogeneous source marks which a high-row reconstruction must reproduce.

## 4. Support consequence, without claiming sufficiency

In the registered descending reconstruction at `m0=0`, `[y^j]A` is weighted homogeneous of weight `2d-j` in the active top-drop variables. Therefore (10) forces every integer

    2d-(2k-1), ..., 2d-2, 2d-1

that corresponds to the displayed nonzero coefficients to belong to the active support semigroup. This recovers the mandatory consecutive high-weight band for the actual source and shows that, here, the coefficients themselves are fixed, not merely nonzero.

The semigroup condition is only necessary. Supports containing low drops can satisfy it, so (10) is not an emptiness proof.

## First gap

The first `q`-dependent row at degree `2k+1` can absorb the recurrence through `q_k^2`; hence extending (10) one more step while ignoring `q` would be false. The live problem is to combine the exact values (10), especially in the low-order cases `k=2,3`, with the high-row reconstruction or with the differential cover, not to extrapolate the source-free recurrence.

## PERSISTENCE DECISION

FOLLOW THROUGH. The fixed source supplies a stronger origin jet than mere `bc!=0`, but low-drop supports can still realize the required weights. Next executable step: derive the first `q`-dependent compatibility at `k=2` and the selected-factor differential identity; if neither yields a branch-uniform obstruction, pivot to the `m0!=0` relation-module sector while preserving this exact zero-source checkpoint.
