# Off-defect local closure at beta5 a=12

12 September 2026. AUTHOR PROOF; the scope was independently audited by Sol.
Original unrestricted JC2 remains OPEN.

This isolates the part of the ordinary even `a=12,rho=4` branch which is
actually forced by the first two pre-scalar bracket rows.  At every root of
the cubic factor `T` which is not a root of the quadratic defect `D`, the
square identity and those two rows are incompatible.  Consequently every
root of `T` must be shared with `D`:

    **rad(T) | D.**

This is a partial closure only.  Primitive leading data can have all roots of
`T` shared with `D`, so the remaining shared-root multiplicity types require a
separate argument.

## 1. Local a=12 setup

Use the beta5,s14 endpoint scales and factor the leading powers of `x` as

    Hhat=H,
    Nhat=x^4 n,
    Qhat=x^8 q,
    Rhat=x^12 r.

The square identity and the pre-scalar bracket rows are

    n^2=Hq+x^4r,
    E:=B4(n,q)-2B4(H,r)=O(x^8),                       (1)

where

    B4(P,Q)=(x P_x-4P)Q_u+P_u(4Q-x Q_x).              (2)

The second equation uses the same reduced `B4` for both pairs: the full
hatted shifts are `(8,12)` for `(Nhat,Qhat)` and `(4,16)` for
`(Hhat,Rhat)`, which both reduce to (2) after the displayed powers of `x`
are removed.  In particular, `E_1=E_2=0`; no post-scalar row is used.

The leading saturation and the degree ladder give

    G=D T^3,       r_0=D,
    q_0=gamma D T, n_0=c D T^2,
    gamma^3=36,    c=gamma^2/6.                       (3)

Fix a root of `T` not shared with `D`, of multiplicity `M`.  After an
`x`-independent formal coordinate change, write `T=u^M` and put `U=u^M`.
Then `d:=D` is a unit in `C[[u]]`, and the leading local data are

    H_0=d U^3,   n_0=c d U^2,   q_0=gamma d U,   r_0=d. (4)

The coordinate change only multiplies every bracket equation by a unit.

## 2. Common-unit factorization

Weierstrass preparation at the root gives

    q=gamma v L,

with `v` a unit and `L` monic of degree `M` in `u`, satisfying

    v=d+xv_1+x^2v_2+...,
    L=U+xL_1+x^2L_2+... .                              (5)

Set

    n=cvf,       H=vF,

and expand

    f=U^2+xf_1+x^2f_2+...,
    F=U^3+xF_1+x^2F_2+...,
    r=d+xr_1+x^2r_2+... .                              (6)

Since `c^2=gamma`, the square equation is exactly

    f^2-LF=x^4 eta,
    eta=r/(gamma v^2),                                (7)

and `eta` is a unit.  The square coefficients before `x^4` give

    F_1=2U f_1-U^2L_1,

    F_2=2U f_2+f_1^2/U-2L_1f_1+UL_1^2-U^2L_2.          (8)

The quotient expression in the second line is interpreted in the fraction
field; the square equation ensures that the actual `F_2` is regular.

## 3. The first bracket row

Put

    delta=f_1-2U L_1.                                  (9)

Substitution of (5)-(8) into `E_1=0`, with no normalization of the arbitrary
unit corrections, gives

    E_1=2u^(M-1) I_1,

    I_1 = -17M d^2 delta + 4u d^2 delta' + u d d' delta
          +9M u^(2M)d(v_1-r_1)
          +u^(2M+1)(4d(r_1'-v_1')-3(r_1-v_1)d').     (10)

If `delta` had first nonzero term `delta_k u^k` with `k<2M`, its unique
lowest term in `I_1` would be

    (4k-17M)d(0)^2 delta_k u^k,

which cannot vanish.  Therefore

    **delta in u^(2M) C[[u]].**                            (11)

## 4. The second bracket row

Define

    epsilon=f_2-L_1^2-2U L_2.                          (12)

After (11), a direct expansion of `E_2=0`, multiplied by the harmless
nonzero factor `-u^(M+1)/2`, has the following reduction modulo `u^(3M)`:

    -u^(M+1) E_2/2
      = U^2 d^2(14M epsilon-4u epsilon'
                 -2u(d'/d)epsilon)       mod u^(3M).  (13)

Every omitted term contains one of `v_1,v_2,r_1,r_2,L_1,L_2` with a factor
of order at least `u^(3M)`, or contains `delta` and has the same order by
(11).  If `epsilon` had first nonzero term `epsilon_k u^k` with `k<M`, the
right side of (13) would have first coefficient

    (14M-4k)d(0)^2 epsilon_k u^(2M+k),

which is nonzero and has order below `3M`.  Hence

    **epsilon in u^M C[[u]].**                            (14)

## 5. Puiseux contradiction

Let `alpha` be a root of the distinguished polynomial `L` in an algebraic
closure of `C((x))`.  Since every nonleading coefficient of `L` is divisible
by `x`,

    ord_x(alpha) >= 1/M.                               (15)

Indeed, if the order were smaller, the term `alpha^M` would have strictly
smaller order than every lower-degree term in `L`, so it could not cancel.

At `u=alpha`, (11), (14), and `L(alpha)=0` give

    f(alpha)
      =(U+xL_1+x^2L_2)^2+x delta+x^2 epsilon+O(x^3)
      =O(x^3).                                         (16)

On the other hand, (7) and `L(alpha)=0` give

    f(alpha)^2=x^4 eta(alpha).                          (17)

The series `eta` is a unit, and remains a unit after substitution because
`alpha` has positive `x`-order.  Thus the right side of (17) has exact order
four, while (16) makes the left side have order at least six.  This is a
contradiction.

Therefore no root of `T` can lie off `D`, proving

    **rad(T) | D.**                                    (18)

## 6. Exact boundary of the result

The unit hypothesis on `d=D` is essential.  Primitive leading data do not
force a root of `T` away from `D`; for example

    D=u(u-1),       T=u^2(u-1)^4,
    G=DT^3=u^7(u-1)^13                               (19)

has `deg D=2`, `deg T=6`, and `G` is not a proper power.  It realizes the
saturated leading equations with `r=D`, `q=gamma DT`, and `n=cDT^2`, while
every root of `T` is shared with `D`.

At such a shared root the leading remainder is not a unit, so `eta` in (7)
is not a unit and the valuation contradiction does not apply.  The first
unsupported implication after this note is a shared-root lemma for the
primitive multiplicity types `(1,19)`, `(7,13)`, `(13,7)`, and `(19,1)`, or a
genuinely global/opposite-end transport theorem.  This note does not close
`a=12`, `a=15`, or unrestricted JC2.

