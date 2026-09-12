# Shared-root closure at beta5 a=12

12 September 2026. AUTHOR PROOF; the scope was independently audited by Sol.
Original unrestricted JC2 remains OPEN.

This supplies the shared-root lemma left by
`primitive-zero-lambda-beta5-a12-off-defect-closure.md`.  At a simple root of
the quadratic defect, the first bracket row and the first four square rows
exclude the only shared-root multiplicities that can occur after the
off-defect result.  No second bracket row, scalar row, or post-scalar row is
used.

## 1. Global beta5 setup

The beta5,s14 low-balance saturation and the off-defect closure give

    G=D T^3,       r_0=D,
    q_0=gamma D T, n_0=c D T^2,
    gamma^3=36,    c=gamma^2/6,                         (1)

with `deg D=2`, `deg T=6`, and `rad(T)|D`.  Thus every root of `T` is a root
of `D`.  The quadratic `D` is squarefree: if it had a double root, then
`rad(T)|D` and `deg T=6` would force `T` to be supported at that one root,
so `G` would be a scalar multiple of a twentieth power, contradicting the
primitive endpoint hypothesis.

Let the two roots of `D` have multiplicities `m_1,m_2` in `T`.  Then
`m_1+m_2=6`, and the corresponding multiplicities in `G` are
`1+3m_1,1+3m_2`.  If the `m_i` were odd, both multiplicities of `G` would be
even and `G` would be a proper square.  Hence the primitive possibilities
are exactly

    (1,19), (7,13), (13,7), (19,1),                    (2)

for the ordered multiplicities in `G`.  Their `T`-multiplicities are

    (0,6), (2,4), (4,2), (6,0).                        (3)

Every pair in (3) contains a root at which `M:=ord_u(T)` is `4` or `6`.

## 2. Regular congruence at a shared root

Fix such a root and use a local parameter `u`.  Since `D` is squarefree,
`ord_u(D)=1`; write `M=ord_u(T)`.  Unit factors in `D=u*unit` and
`T=u^M*unit` do not affect the initial `u`-forms below.

Use the following `x`-independent congruence, with
`c=gamma^2/6`, so `c^2=gamma` and `c^3=6`:

    [ H  n ]   [ T  1 ] [ A  B ] [ T  c ]
    [ n  q ] = [ c  0 ] [ B  C ] [ 1  0 ].              (4)

Its determinant is a nonzero constant, so this change of variables is
regular even when `D` and `T` share the root.  At `x=0`, (1) gives

    A_0=D T,       B_0=C_0=0,                          (5)

and `ord_u(A_0)=M+1`.

Because the determinant of the left matrix in (4) is `c^2=gamma`, the square
identity

    n^2=Hq+x^4r

becomes

    B^2-A C=x^4r/gamma.                                 (6)

Write

    A=A_0+xA_1+x^2A_2+...,
    B=xB_1+x^2B_2+x^3B_3+...,
    C=xC_1+x^2C_2+x^3C_3+x^4C_4+...,
    r=D+xr_1+... .                                      (7)

The first four coefficients of (6) are

    C_1=0,
    B_1^2=A_0C_2,
    2B_1B_2=A_0C_3+A_1C_2,
    2B_1B_3+B_2^2-A_0C_4-A_1C_3-A_2C_2=D/gamma.          (8)

These are used as polynomial identities in `C[[u]]`; no zero coefficient is
discarded.

## 3. The first bracket row

For

    B_4(P,Q)=(xP_x-4P)Q_u+P_u(4Q-xQ_x),                 (9)

the reduced pre-scalar equation is
`B_4(n,q)-2B_4(H,r)=O(x^8)`.  Its coefficient of `x` after (4), (5), and
`c^3=6` is

    2*( 13 A_1 D T T' + 3 A_1 T^2 D' - 4 D T^2 A_1'
       -17 B_1 D T' - 3 B_1 T D' + 4 D T B_1'
       + 4 D T^3 r_1' - 9 D T^2 T' r_1 - 3 T^3 D' r_1 )=0. (10)

Put `a=ord_u(A_1)`, `b=ord_u(B_1)`, and `w=ord_u(r_1)`, with the order of
zero equal to infinity.  The three groups in (10) have orders

    2M+a,       M+b,       3M+w,                         (11)

and, after removing nonzero unit factors, initial coefficients

    13M+3-4a,  4b-17M-3,  4w-9M-3.                     (12)

For `M=4` or `6`, none of the factors in (12) vanishes for a nonnegative
integer order: their possible zero numerators are respectively nonzero
modulo `4`.  Thus a uniquely lowest group in (10) is impossible.

## 4. Square-row valuation argument

Assume first that `B_1` is nonzero.  Let `c_2=ord_u(C_2)`.  The second row
of (8) gives

    2b=M+1+c_2.                                        (13)

Since `M+1` is odd, `c_2` is odd.  If `c_2=1`, then
`b=(M+2)/2`, and the `B_1` group in (11) is strictly below the `A_1` and
`r_1` groups, even when the latter have order zero.  This contradicts
(10) and (12).  Consequently

    C_2 in (u^3),       B_1 in (u).                    (14)

We now retain both strata for `B_2`.

### `B_2` a unit

Modulo `u`, the fourth row in (8) forces both `A_1` and `C_3` to be units:
all other terms vanish modulo `u`, while `B_2^2` is a unit and the right
side is divisible by `u`.  Thus `a=ord(C_3)=0`.  In (11), the `A_1` group
has order `2M`, the `B_1` group has order `M+b`, and the `r_1` group has
order at least `3M`.  The first bracket row therefore forces `b=M`.
Equation (13) then gives `c_2=M-1`.  In the third row of (8), the term
`A_1C_2` has order `M-1`, strictly below the orders `M` and `M+1` of the
other two sides.  This is a contradiction.

### `B_2` divisible by `u`

The third row of (8), together with (10), implies

    ord_u(A_1)+ord_u(C_3) >= 2.                         (15)

For completeness, the only cases that could violate (15) are
`(a,ord C_3)=(0,0),(0,1),(1,0)`.  In the first case, the two right-side
orders in the third row are `c_2` and `M+1`: if they are unequal, the
smaller one is unique below `ord(B_1B_2)`, while equality
`c_2=M+1` makes the `A_1` group in (10) uniquely lowest.  In the second
case the right-side orders are `c_2` and `M+2`, of opposite parity, and in
the third they are `c_2+1` and `M+1`, also of opposite parity; in either
case the unique smaller order is below `ord(B_1B_2)`.  Here we used
`c_2>=3`, (13), and `ord(B_2)>=1`.  Hence (15) holds, including all zero
strata.

Now every term on the left of the fourth row of (8) lies in `(u^2)`:
`B_2^2` and `A_1C_3` do by (15), `A_0C_4` has order at least `M+1`,
`A_2C_2` lies in `(u^3)`, and `B_1B_3` lies in `(u)`, in fact in
`(u^4)` by (14).  The right side `D/gamma` has exact order one.  This is
a contradiction.

It remains to treat `B_1=0`.  The second and third rows of (8) give
`C_2=C_3=0`.  If `B_2` is a unit, the fourth row is already impossible
modulo `u`; if `B_2` is divisible by `u`, its entire left side is in
`(u^2)` while `D/gamma` has order one.  Thus this zero stratum is also
excluded.

Therefore no shared root can have `M=4` or `M=6`.  By (3), all four
multiplicity types in (2) are impossible.  Combined with the off-defect
result, this proves:

    **The primitive beta5,s14 balance a=12,rho=4 is empty.**

This is a branch closure only.  The unrestricted JC2 target, beta5 `a=15`,
the higher-band families, nonprimitive endpoints, and the arbitrary-`p,q`
digit-defect producer remain open.
