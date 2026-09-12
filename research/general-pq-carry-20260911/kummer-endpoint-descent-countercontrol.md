# Endpoint power charts do not give Kummer field descent

12 September 2026. AUTHOR PROOF / EXACT HOSTILE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This is a deliberately separate Kummer-cover control for the missing step in
the nonprimitive endpoint route. It shows that polynomial Keller coordinates,
proper-power endpoint symbols, and a regular negative Laurent tail do not by
themselves imply that the complete retained expression lies in the original
plane fraction field.

## 1. Exact control

Take the genuine plane Keller pair

    A=x,
    B=y+x^6+(3/2)x^2,

so `det J(A,B)=1` and `C(A,B)=C(x,B)`.

On the separate Kummer cover

    Y^4=x^4+1,
    T=y+Y^6,

write

    T=B+S_-,
    S_-=Y^6-x^6-(3/2)x^2.

The radicand has proper-power endpoint symbols: at `x=0` it equals `1^4`,
and at infinity its leading symbol is `x^4`. The infinity expansion is

    S_-=(3/8)x^(-2)-(1/16)x^(-6)+O(x^(-10)),

so the negative tail is regular at the displayed endpoint chart.

## 2. The missing descent fails exactly

The deck transformation `sigma(Y)=iY` fixes `x`, `y`, `A`, and `B`, hence
fixes the base field `K=C(A,B)`. But

    sigma(T)-T=(y-Y^6)-(y+Y^6)=-2Y^6 != 0.

Therefore `T` is not in `K`, despite the polynomial Keller base and the two
endpoint power symbols. The obstruction is a nontrivial Kummer character, not
a failure of the endpoint Laurent expansion.

This is not a JC2 counterexample: the Kummer radicand and its deck action are
an auxiliary cover, deliberately not identified with the Keller-sheet cover.
It also does not say that the actual Magnus expression has this character; it
states the missing hypothesis that a source-equivariant two-ended argument
must supply or rule out.

## 3. Scope

The conditional common-power descent remains valid once the complete retained
expression is known to lie in `Frac(C[x,y])`. This control only falsifies the
shortcut from endpoint powers and finite Laurent regularity to that field
membership. Replay:

    check_kummer_endpoint_descent_countercontrol.py
