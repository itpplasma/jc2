# R27-A packet 09 — leakage-pole cancellation control

18 September 2026. **AUTHOR-PROOF / NEGATIVE CONTROL.** JC2 remains OPEN.

## Question

Packet 08 identifies the first noncanonical orbit-resolved trace weight in the even-`Delta` branch as

[
  ((h_1/g)'(w_i))/A'(w_i).
]

The immediate proposed attack was that a pole of `h_1/g` at a zero of
`g=gcd(A',B')` might force an extra vertical pole in the pushed-forward trace,
contradicting the fact that the global trace has poles only on the non-proper
target curve.

That inference is false without additional native/original-plane input.

## Exact cusp control

Take the birational polynomial normalization

[
 A(W)=W^2,qquad B(W)=W^3.
]

Then `C(A,B)=C(W)` and

[
 A'=2W,quad B'=3W^2,quad g=W,quad a=2,quad b=3W.
]

Choose the primitive-tangent leakage scalar `h_1=1`.  Thus `g\nmid h_1` and

[
 (h_1/g)'=-W^{-2}.
]

For a generic fibre `A(W)=p`, the packet-08 orbit weight (suppressing the
common nonzero scalar `kappa alpha^{-ell-1}`) is

[
 S(p,D)=sum_{W^2=p}
 rac{-W^{-2}}{2W(D-W^3)}.
]

Writing the two roots as `q,-q`, `q^2=p`, gives exactly

[
egin{aligned}
S(p,D)
 &= -rac1{2q^3(D-q^3)}
    +rac1{2q^3(D+q^3)}\\
 &= rac1{p^3-D^2}.
end{aligned}
]

Hence the apparent pole at `g=0` does **not** survive as a vertical divisor
`p=0`.  It is absorbed exactly into the cusp target equation

[
 D^2=p^3.
]

The leakage differential therefore produces only the ordinary target-curve
pole in this control.

## Consequence

The following proposed implication is blocked:

[
 g\nmid h_1
 Longrightarrow
 	ext{an extra vertical pole of the trace}.
]

A denominator argument that factors `Res(A-p,g)` before performing the full
orbit sum is unsafe: cancellation against the normalization/conductor data can
turn that factor into the defining equation of the target image.

This is not a Keller counterexample and not an original RNS realization.  It
is a terminal-normalization control satisfying the exact field condition
`C(A,B)=C(W)`, so any universal leakage exclusion must use information absent
from the normalization alone.

## Sharpened next target

The leakage lane should now test **native/original polynomiality before
push-forward**, not pole location after push-forward.  At the first leakage
order `m`, pull

[
 A_m=a h_m,qquad B_m=b h_m
]

back through the literal R24 chart and combine it with the finite support
interval for the global approximate root.  The useful invariant must
distinguish an actual RNS coefficient row from the cusp control above.  In
particular, a successful argument must force `ord_omega(h_m)>=ord_omega(g)`
from a literal source-support/Jacobian equation, rather than from target
normalization or trace-pole geometry alone.

This negative control prevents spending the next run on a false resultant-pole
closer and narrows R27-A to the native divisibility problem already isolated by
R24.
