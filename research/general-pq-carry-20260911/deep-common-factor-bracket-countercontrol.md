# Deep common-factor bracket countercontrol

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This is a deeper version of the extra-jet controls. It tests whether
successive intermediate bracket rows necessarily reject a zero-resultant
square lift. The answer is no through order nine in the displayed ansatz;
the first unavoidable obstruction is the constant part of order ten.

## 1. Exact square lift

Work over characteristic zero with `gamma^3=36`, variables `x,w`, and

    H=w+gamma*x/6,
    U=H*V,
    R=H*S,
    Q=H*V^2-x^2*S.                                  (1)

Then `U^2=H*Q+x^2*R` identically. Take

    V=gamma^2*w/6+(w+1)*x,

and

    S=sum_(j=0)^10 s_j(w)x^j,

where

    s_0 = w^3,
    s_1 = gamma*(w^3+w^2)/2,
    s_2 = gamma^2*(w^3/48+w^2/6+w/12),
    s_3 = -4*w^3/3-5*w^2/8+w/2,
    s_4 = -3*gamma*w^3/16-gamma*w^2/2-3*gamma*w/16,
    s_5 = 11*gamma^2*w^3/96+gamma^2*w^2/32
          -gamma^2*w/24-gamma^2/96,
    s_6 = 37*w^3/32+15*w^2/8+9*w/16,
    s_7 = -11*gamma*w^3/32-gamma*w^2/192
          +5*gamma*w/32+gamma/32,
    s_8 = -17*gamma^2*w^3/96-7*gamma^2*w^2/32
          -65*gamma^2*w/1152,
    s_9 = 51*w^3/64-17*w^2/32-21*w/32-19/192,
    s_10 = 935*gamma*w^3/1024+187*gamma*w^2/192
           +91*gamma*w/384.                         (2)

The leading data are

    H_0=w, U_0=gamma^2*w^2/6, Q_0=gamma*w^3, R_0=w^4,

so the lift lies on a proper-power, zero-resultant stratum and `R_0` is not
a square.

## 2. Ten exact bracket rows

Use the normalized bracket at `delta=3`, `rho=2`:

    B=(x*U_x-4U)Q_w-U_w(x*Q_x-5Q)
      -2*((x*H_x-3H)R_w-H_w(x*R_x-6R)).             (3)

Direct exact expansion modulo `gamma^3-36` gives

    [x^j]B=0,   0<=j<=9,

while

    [x^10]B=gamma/72.                                (4)

The construction is recursive: at each order `j=3,...,10`, the displayed
`s_j` cancels the entire polynomial part of the row. The nonzero constant in
(4) cannot be removed by fresh order-ten polynomial jets. Indeed, replacing
`V` by `V+v_10(w)x^10` and `S` by `S+s_10^new(w)x^10` changes the order-ten
row by

    -3*gamma*w^4*v_10' -13*gamma*w^3*v_10
    +6*w^2*(s_10^new)' +14*w*s_10^new,                 (5)

which has zero constant coefficient for polynomial `v_10,s_10^new`.

## 3. Boundary

This is not a Keller pair: it is a finite formal square/bracket lift whose
scalar and later rows are not supplied. It refutes the stronger but tempting
transport claim

    leading saturation + zero resultant + rows through order nine
    => first-jet alignment or an earlier universal obstruction.

The surviving suffix remains conditional: a genuine producer must still use
all bracket rows, both endpoints, source characters, and original-plane
descent. In particular, this control does not establish a formal all-order
Keller lift and does not challenge the terminal quantifiers.

Replay:
`check_deep_common_factor_bracket_countercontrol.py`.
