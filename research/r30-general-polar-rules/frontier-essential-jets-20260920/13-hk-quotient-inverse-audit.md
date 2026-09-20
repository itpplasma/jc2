# Y2 HK quotient inverse audit

20 September 2026. This is an exact audit of the concurrent
12-luna-hk-quotient.md packet at main@2dcffc027a56ebe38e2bcc31ced4cfe1ba46b541.
It preserves that note and tests only the displayed source-chart inverse.

## Tested chart

Use exactly the source chart from the packet:

    x=z^(-2),  y=z^(-3)+z+z^6 w,
    H=y^2-x^3-2x,  K=xH-1,  V=yHK,  W=yH^2.

Direct expansion gives

    V=2w+4w^2 z+O(z^4),
    W=z+4wz^2+4w^2z^3+O(z^4).

Set t=V and s=W. The concurrent note states

    z=s-t s^2+3t^2s^3+O(s^4),
    w=t/2-(t^2/2)s+(3t^3/2)s^2+O(s^3).

## Exact result

Substitution into the exact source expressions gives instead

    V=t+12t^4s^3+O(s^4),
    W=s+t s^2-2t^2s^3+O(s^4).

Thus the displayed inverse is not an inverse even to its stated order. Solving
the same equations gives the corrected initial coefficients

    z=s-2t s^2+9t^2s^3+O(s^4),
    w=t/2-(t^2/2)s+2t^3s^2-11t^4s^3+O(s^4),

which substitute to V=t+O(s^4) and W=s+O(s^4).

## Scope and consequence

This is a direct coefficient-level refutation of the displayed inverse, not
a refutation of the abstract completed-quotient idea. The transformed
alpha, control-form and collision-class expansions in the concurrent note
depend on that inverse and therefore require recomputation before promotion.
The exact local quotient formulas may still survive after repair, but they
are not established by the current packet.

The first invalid bridge is:

    the stated source chart inverse
        -> the displayed transformed differential expansions and quotient classes.

No conclusion about JC2, a Keller pair, or the repaired quotient is claimed.
