# Independent capsule check: second-layer exceptional loci

26 September 2026. Scoped coefficient-level result for `W16_INTEGRALITY`.

The capsule verifier passes, and the written specialization yields an exact
second-layer narrowing for `k>h`, `d>=3`. It does not decide whether any of
these jets extend to a full source pair.

For the unchanged finite arrays, write
`f=A0=alpha*r^h`, `b=B0=beta*r^k`, `g=G0=gamma*r^L*S`,
`Z=G1/g-(w/p)A1/f`, `c0=w/p`, and `H=g/S`. The coupled zero-support `R2`
and correctly indexed `J2` rows give

```text
B2 = (k/h)(b/f)A2 + (k/h)(k/h-1)/2 (b/f^2)A1^2,
G2 = c0(g/f)A2 + (w-1)/p(g/f)A1 Z
     + c0(c0-1)/2(g/f^2)A1^2 + C H,  C in C.
```

In the exceptional `(h,k)=(2,3)` case, `L=1`, so `g/f` contains `S/r` and
`g/f^2` contains `S/r^3`. For `d>=3`, the ODE valuations imply that
`A1*Z` and `A1^2/f` are polynomial whenever `r|A1`. If `r` does not divide
`A1`, at any root of `r` of multiplicity `m`, with `ord(A1)=nu<m`, the
quadratic term has order `2nu-3m+2m/d`, strictly below both other terms and
negative; here `c0-1=(2-d)/(2d)` is nonzero. Thus polynomial `G2` forces
`r|A1`. With

```text
F = (w-1)/w * A1*Z + (c0-1)/2 * A1^2/f,
```

polynomiality of `G2` is then exactly `A2 = -F mod (r/S)`. The corresponding
`B2` is polynomial. This congruence is specific to `(2,3), d>=3`; its proof
uses `c0-1 != 0` and does not cover `d=2` or reversed exponents.

For `(2,5)`, retain the distinct general condition. On the reviewed
two-cubic source `r=R^n, S=R`, it is
`ord_a(A1), ord_b(A1) >= ceil((3n-3)/2)`. In particular, the hostile frozen
jet with `d=4,n=2` and nonvanishing `A1` at both roots fails this threshold;
threshold-satisfying jets remain possible at this layer. For every other
`k>h`, the `R2` polynomiality condition
`r^max(2h-k,0) | A1^2` implies the `J2` residue condition, so another `J2`
residue search adds no test.

These constraints must intersect the full finite support, not replace it:
all coefficient equations `R_m,J_m` through the finite arrays, every
literal `H^P_j,H^Q_j` membership row (including the next caps), and both
actual endpoint identities remain imposed on this same pair. In particular
the low endpoint still has `kappa=a0'*b1-a1*b0'` and the high endpoint still
has `A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1)`, with `kappa!=0`; the
mandatory common-power coefficient equality for `G2` also remains. No
compatible full array, endpoint elimination, or source-pair conclusion is
established here.

**Status:** genuine second-layer narrowing, with full-array status open.
`timeout 120 python3 research/jobs/W16_REFILL/d1-obstruction-operator/second-layer-quotient/astra-xhigh-20260926T013522Z/verify.py`
passes its 50 module controls, `(2,3)` congruence and `d=2` mutation, reviewed
square and two-cubic controls, reversed-output control, and `R2` dominance
checks. These are finite arithmetic checks; the valuation argument above
supports the stated uniform specialization. No chart admission, q>1 transfer,
literal target-ring integrality, or W16/JC2 conclusion follows.
