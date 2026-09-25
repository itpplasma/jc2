# Injective-line closure of the selected W16 one-bottom-zero branch

25 September 2026. Conditional source-theorem adapter; independent review
pending. This closes one coefficient stratum only if the cited actual-source
and chart hypotheses are retained.

## Hypotheses retained from the reviewed packet

Use the exact selected `q_chart=1, n=3, beta(s)=s` source/chart carrier:

```text
X=Spec S,  S=C[s,t],
T=C[u,c],  u=1/s,  c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c].
```

Take the same polynomial outputs `P,Q in I`, with
`J_(s,t)(P,Q)=kappa in C*`, and the one-bottom-zero orientation in the
reviewed `[3,1]`, `delta=1` profile packet. Its exact constant row gives

```text
a_0(s)=0,  a_1=alpha in C*,
b_0(s)=beta*s+gamma_0,  beta in C*,
```

where `P=sum_i a_i(s)t^i` and `Q=sum_j b_j(s)t^j`. In particular, on the
actual affine source line `L={t=0} subset X`,

```text
P(s,0)=0,
Q(s,0)=beta*s+gamma_0.
```

The map `L -> C^2`, `s -> (0,beta*s+gamma_0)`, is injective because
`beta != 0`.

## Apply the primary theorem

Gwoździewicz, *Injectivity on one line*, arXiv:alg-geom/9305008v1,
Theorem 1.1 (printed p. 1; proof pp. 1–2), states: over an algebraically
closed field of characteristic zero, a polynomial map `H:C^2 -> C^2` with
constant nonzero Jacobian whose restriction to one actual affine source line
is injective is a polynomial automorphism. Its hypotheses hold for `(P,Q)`
on `X=Spec C[s,t]`; hence `C[P,Q]=S`.

But `P,Q in I subset T` imply `C[P,Q] subset T`. Automorphy would therefore
put `s` in `T`, while `s=u^{-1}` is not a polynomial in `T=C[u,c]`. This is
a contradiction. Thus no pair satisfies the selected actual-chart and
one-bottom-zero hypotheses.

## Scope and evidence boundary

This is a conditional exclusion of the one-bottom-zero stratum of the
reviewed selected carrier. It bypasses the unresolved higher coefficient
arrays for this stratum. It does not close the `c2 != 0` branch, other
`[h,k]` profiles, other chart classes, q>1, W16 as a whole, or JC2. The
line is the source line in `X=Spec S`; the hyperbola `uc=1` appearing in the
second chart is its image under the birational chart transition, not the
line used in Gwoździewicz's theorem.

Primary-source file checked locally: `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`.
