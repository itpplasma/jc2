# Luna Max review: Y2 conormal recurrence replay

Date: 20 September 2026
Reviewer: Luna Max (fresh independent review)
Frozen base: main@4f118bfa2c47d15bad87d3893b56ce3afce0abd5
Verdict: PASS WITH SCOPE

## Frozen inputs

Note SHA-256:
5b1b809b6e492097c68eac543ae8d86ad37768885e8af024e4e42245524ab05c

Checker SHA-256:
7ae290bbfa410d7736b361074396d26895da49dad9a9f0c9386855f31b310d92

Receipt SHA-256:
9176438e2a3c80fa1076bcd12214bf19c1bcad1c5d640ece75a83f1342c1f6f4

## Independent replay

The checker returns PASS_EXACT_CONORMAL_RECURRENCE_REPLAY. From
W^2=H A and K=V H/W, the exact recursion gives

    h2=1, h3=-3V, h4=15V^2, h5=-91V^3,
    h6=612V^4-2, h7=-4389V^5+28V.

Independent recomputation of

    D=(dP/dW)(dQ/dV)-(dP/dV)(dQ/dW)

gives [W^0]D=[W^1]D=[W^2]D=0, [W^3]D=-1 and [W^4]D=12V.
The P0 and Q0 corrections are genuine source-generator polynomials; modulo
H they restrict to x and y, so their source Jacobian is 1 modulo H.

On K=0 the correction has dP=0. The dQ correction has zero conductor action
and tangent determinant modulo a^4+1; its displayed central expression has a
factor (z^4+1)^3. The original control remains non-Keller because
P_c=H(1+yK), Q_c=H^2(1/4+W(28+27H^2)), hence H^2 divides its original-plane
Jacobian.

## Scope

The first unsupported bridge is:

    finite compatible conormal recurrences
        -> an all-order source-global conclusion,

meaning either an exact J=1 pair in S or an obstruction beyond every finite
W-jet. The replay does not establish convergence, polynomial completion, or a
Keller pair, and it does not close the positive-essential endpoint or JC2.
