# Hostile-input packet: the R27 trace identity

## The claim under test
For polynomials P, Q in C[x,y] and f in C[x,y]:

    Tr(f)(c,d)  =  - sum_gamma Res_gamma( f dQ/(Q-d) )

Tr(f) is computed from the fibre P = c (a shape basis, no parametrization).
The right side is a sum of residues along a rational parametrization of that
fibre, taken at listed punctures.

Your job: propose inputs that make this FAIL. One genuine failure matters;
a thousand confirmations do not.

## What you must supply per case
- P, Q, f as sympy expressions in x, y (strings, python syntax)
- param: (x(t), y(t)) as strings in t and c, a rational parametrization of
  the curve P(x,y) = c. THIS IS CHECKED: P(x(t),y(t)) - c must simplify to 0
  identically. A case failing this is discarded, not counted.
- punctures: list from [0, oo] -- where the parametrization degenerates

## Known-good examples (all agree; do not resubmit)
P=x+y^3,   Q=y,            param=(c-t^3, t),        punctures=[oo]
P=x+y^2,   Q=y+(x+y^2)^2,  param=(c-t^2, t),        punctures=[oo]
P=x*y,     Q=x,            param=(t, c/t),          punctures=[0, oo]
P=x+x^2*y, Q=y,            param=(t, (c-t)/t^2),    punctures=[0, oo]
f tried so far: x, y, x^2, x*y

## Where to attack
The identity's content is that NOTHING is lost at the punctures. So target:
1. higher-degree escape: fibres whose parametrization has a pole of order
   3 or more at a puncture (the known cases reach order 2)
2. Q sharing structure with P: Q a power of P, Q = P + something, Q constant
   on the fibre, or Q with the same leading form as P
3. f of higher degree than anything tried: degree 3 and 4, and f divisible
   by Q, and f vanishing on the fibre
4. several punctures at once, or a fibre that is reducible/singular
5. Q of degree 0 or 1 in the parameter where the residue can hide

Prefer cases where the fibre is still RATIONAL (so a parametrization exists)
but as degenerate as you can make it. Keep coefficients small integers.

## Output
JSON list of 24 objects:
{"name":"...", "P":"...", "Q":"...", "f":"...",
 "param":["x(t)","y(t)"], "punctures":["0","oo"]}
