# Fractional endpoint powers can have nonzero polynomial parts

12 September 2026. AUTHOR PROOF / EXACT HOSTILE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This control identifies the first invalid bridge in the earlier nonprimitive
mode-lattice argument. The full endpoint symbol `A_0^(r/p)` can be genuinely
fractional while its polynomial part, which is the actual target column, is
nonzero.

## Exact local model

Take

    d=4, p=8, q=12, e=2,
    J=t^4+t+1, G=J^2, A_0=G^2=J^4.

The polynomial `J` is not a proper power: `gcd(J,J')=1`. Here

    d_0=d/gcd(d,e)=2,

so the index `r=1` is outside the claimed eligible lattice `d_0 Z`.
Nevertheless,

    A_0^(1/8)=J^(1/2)

has the exact infinity expansion, with `u=t^(-1)`,

    u^(-2) + (1/2)u + (1/2)u^2 - (1/8)u^4
      - (1/4)u^5 - (1/8)u^6 + O(u^7).

Therefore

    [A_0^(1/8)]_+ = t^2 != 0,

although the complete endpoint symbol is not a polynomial.

## Consequence for the proof graph

The UFD statement “the complete power `A_0^(r/p)` is polynomial iff
`d_0|r`” remains correct. The unsupported promotion was:

    complete endpoint power is non-polynomial
      => its polynomial target column cannot survive.

The exact model above refutes that promotion. Thus the downstream claims that
all surviving positive indices lie in `d_0 Z`, that two endpoints intersect
those lattices, and that `c_*=1` removes every lower positive column are not
currently established. They require a full Kummer-character/tail argument,
not endpoint polynomiality of an individual fractional power.

This is not a JC2 branch or counterexample. It is a local coefficient control
against an endpoint-support inference. Replay:

    check_nonprimitive_positive_part_countercontrol.py
