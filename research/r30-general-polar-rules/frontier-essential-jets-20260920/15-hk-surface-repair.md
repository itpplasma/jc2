# Corrected HK quotient form replay

**Status: EXACT-COMPUTATION-SCOPED; independent Luna review required.**

The previous HK quotient packet used a source-chart inverse that fails its
own `V,W` equations. This replay does not use that inverse. It solves the
exact surface relations

```text
H A=s^2,  K A=t s,
A=(1+K)^3+2(1+K)H^2+H^4,
x=(1+K)/H,  y=s/H^2
```

as formal series in `s`, then recomputes the primitive form
`alpha=x dy-d((3/5)xy-(8/5)yH)` and the two controls from the packet.

Through the quotient order relevant to the `s^2 dt` layer, the exact result
is

```text
alpha_dt = 8/5 -(16/5)t*s +(96/5)t^2*s^2 + O(s^3),
alpha_ds = -(8/5)t^2 +(64/5)t^3*s + O(s^2),
Lambda_1(alpha)=Lambda_2(alpha)=0.
```

For `P_c=H+V`, `Q_c=H^2/4+W H^2(28+27H^2)`, the corrected class of
`P_c dQ_c-alpha` has both `s dt` and `s^2 dt` functionals zero. For
`P_*=L`, `Q_*=H`, the `s dt` functional is zero and the `s^2 dt` functional
is `-2t`.

Thus the old `16/5*t^2` contributions in the concurrent quotient packet are
not valid after repairing its inverse. The controls remain non-Keller at their
recorded scope; this replay does not produce a Keller pair or a source-global
obstruction. The abstract completed-quotient idea remains untested beyond the
recomputed order.

Replay:

```text
python3 research/r30-general-polar-rules/frontier-essential-jets-20260920/check_hk_surface_repair.py
```
