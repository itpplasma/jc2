# Root-support reduction for the beta5 a=9 odd core

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This pushes the common odd sixth-power family one jet deeper at `rho=3`.
It proves `rad(U)|D`, reducing `a=9` to the same finite two-root geometry that
appeared at `a=6`. It does not yet exclude the shared-root strata and does not
apply unchanged to `rho=5`.

## 1. Odd leading data and the first two square jets

Write `c=gamma`, with `c^3=36`. The odd-core theorem gives

    G=D U^6,             r=D,
    q=c D U^2,           n=(c^2/6)D U^4,
    deg D=2, deg U=3,    D squarefree.                  (1)

For `rho=3` write the relative jets as `h_i,s_i,q_i`. The first square row is

    2n s_1=G q_1+h_1q.                                  (2)

It gives exactly

    h_1=(c/3)U^2s_1-(1/c)U^4q_1.                       (3)

The second square row is

    s_1^2+2ns_2=Gq_2+h_1q_1+h_2q.                      (4)

Reduction modulo `U^2` first forces `U|s_1`; put `s_1=Ut`. Substituting (3)
in (4) and reducing modulo squarefree `D` gives the perfect square

    (Uq_1-c^2t/6)^2 ==0 mod D.                          (5)

Hence `D|Uq_1-c^2t/6`. For a polynomial `l`, the first jets have the exact
parametrization

    **s_1=(6/c^2)U^2q_1+DUl,**
    **h_1=(1/c)U^4q_1+(c/3)DU^3l.**                    (6)

Equation (4), now reduced modulo `U`, also gives

    h_2 == D l^2/c mod U.                               (7)

## 2. A root of U outside D is impossible

Let `pi|U`, `pi` not divide `D`, and put `M=ord_pi(U)`. The relative third
square row is the first one containing the leading remainder `D`. Reducing it
modulo `pi` and using (7) gives

    **l^2 q_1 == -c mod pi.**                            (8)

Thus both `l` and `q_1` are units at `pi`.

The first bracket row, at total x-order ten, is

    B_NQ(3,7;n,q_1)+B_NQ(4,6;s_1,q)
      -2B_HR(0,10;G,r_1)-2B_HR(1,9;h_1,D)=0.           (9)

Using (6),(8), the unique lowest pi-order is `3M-1`. It is shared only by
the `DUl` part of `s_1` and the `(c/3)DU^3l` part of `h_1`. Their respective
leading multipliers are

    -4(2M)+6M=-2M,
    -2*7*(3M)/3=-14M.                                  (10)

Their sum is

    **-16M c D(pi)^2 l(pi) u_0^3 !=0,**                 (11)

where `u_0` is the leading unit of `U`. All other terms have order at least
`4M-1` or `6M-1`. This contradicts (9).

Therefore

    **rad(U)|D.**                                       (12)

## 3. Finite surviving geometry and scope

Since `deg U=3` and `D` is squarefree quadratic, the multiplicities of `U`
on the two roots of `D` are

    (1,2), (2,1), (3,0), (0,3).                         (13)

Equivalently the two multiplicities in `G=DU^6` are

    (7,13), (13,7), (19,1), (1,19).                     (14)

After choosing the marked root, these are the familiar three oriented types.
They still require a shared-root jet or opposite-end contradiction.

For `rho=5`, the relative third square row has no remainder term; the same
calculation yields only `U|l^2q_1`. Thus (12) is presently specific to `a=9`.
The first unsupported implication is a shared-root closure of (13), or a
deeper `rho=5` theorem.
