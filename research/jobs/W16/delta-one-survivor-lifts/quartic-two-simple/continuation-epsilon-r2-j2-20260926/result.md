# Nonzero-epsilon first layer: exact endpoint reduction, full-array gap

26 September 2026. **Narrowing only.** This continuation audits the explicit
repair in `astra-xhigh-20260926T013522Z/result.md` and couples it to corrected
`R2`, `J2`, both next literal membership rows, and the full power identity.
It does not construct or exclude a complete pair. The unchanged source pair
still has `J_(s,t)(P,Q)=kappa in C*`; all coefficient arrays and source
membership use the original coordinate `s`, with `x=s-a` only as notation.

## Xi/content audit

Keep `F=x^2-delta^2`, `delta*zeta*C!=0`, and the frozen leading coefficients
and exponents from the preceding packet. For

```text
H_epsilon=A1/A0=p/x^2+epsilon/(x^4 F),
B1/B0=(k/h)H_epsilon,
G1/G0=Z+(w/p)H_epsilon,
Z=zeta/x^3,
```

the exact linear factor forced by the full Wronskian identity is

```text
Xi=xi0+xi1*z,
xi0=C*x^4 F,
xi1=C*(x^2 F+epsilon/p+(D+1)*zeta*x F/D).
```

This follows directly from `xi1/xi0=H/p+(D+1)Z/D`; it does not truncate Xi
at an earlier jet. At each of `x=0,+delta,-delta`, `xi0=0` but
`xi1=C*epsilon/p!=0`. Thus the reviewed vertical-content criterion, whose
hypothesis requires both coefficients to vanish on a vertical fiber, gives
no exclusion of this repair. This holds for every nonzero epsilon, not just
the verifier's sample. The epsilon term is essential here: epsilon zero
returns the failed first layer, while the simple-root-only correction
`p/x^2+epsilon/(x^2 F)` has `xi1(a)=0` and is rejected by the central
content derivative condition already recorded in the parent packet.

## Corrected R2 and the two endpoint rows

Since `D>=18`, the `z^2` power row is zero. With
`lambda*A0^k=B0^h`, solving that row gives the corrected formula

```text
B2=(k/h)*(B0/A0)*A2
   +B0/(h*x^4)*(binom(k,2)*p^2-binom(h,2)*q^2).
```

There is **no lambda** in the bracket. Let
`A2=binom(p,2)*A0/x^4+C2(s)`. The exact literal row `H^P_(p-2)` from the
fixed chart is polynomial precisely when the top two polynomial parts match;
for this epsilon repair that condition is

```text
deg C2 <= 3p-6.
```

Indeed the epsilon contribution to `A1` has degree `3p-6` and cannot affect
the two negative powers in `H^P_(p-2)`; the binomial base choice cancels those
two powers. Substitution into corrected `R2`, using `p=dh,q=dk`, gives

```text
B2=binom(q,2)*B0/x^4+(k/h)*(B0/A0)*C2.
```

The identity uses
`binom(q,2)-(k/h)binom(p,2)=(binom(k,2)p^2-binom(h,2)q^2)/h`.
Consequently the `H^Q_(q-2)` endpoint also passes whenever
`(B0/A0)C2` is a polynomial of degree at most `3q-6`. These are necessary
and sufficient conditions for these two *single* rows under the displayed
choice of `A2`; they do not imply any of the other `H_j` rows. For example,
in the retained sample `k>h`, the ratio `B0/A0` is polynomial, so any
`C2` with degree at most `3p-6` passes both endpoint degree bounds. Thus the
two next endpoint bounds alone do not falsify nonzero epsilon.

## The unresolved same-array coupling

The corrected exact `J2` condition remains

```text
(w-2) A0'G2 - p A0G2'
+(w-1) A1'G1 - (p-1) A1G1'
+w A2'G0 - (p-2) A2G0'
=h*kappa*(h-1)*B0^(h-2)*B1.
```

But `G2` cannot be selected as a free polynomial to satisfy this ODE. In
the full finite arrays
`A(z)=sum_(i=0)^p A_i z^i`, `B(z)=sum_(j=0)^q B_j z^j`, it is fixed by

```text
G2=[z^(D+2)](B(z)^h-lambda*A(z)^k),  D+2=p+q.
```

So the live system must jointly impose this support coefficient, `R2`,
`J2`, the two endpoint rows above, every remaining `R_m,J_m,H^P_j,H^Q_j`,
and the literal coefficient endpoints `A_p,B_q`. The old fixed-prefix
`R21-R27` fiber obstruction does not apply after changing `A1`, and its
adjustable-family packet is not a compatible lift.

**Result:** the global Xi/content discriminator excludes the old and weak
repairs but admits every explicit `epsilon!=0` repair at the first layer.
The corrected `R2` formula and both `j=p-2,q-2` endpoint degree constraints
leave a real `C2` family in the sampled `k>h` case. No `J2` solution coupled
to the full power-support coefficient and finite endpoints has been found or
ruled out. The next falsifier is exact elimination in a fixed retained sample
with `epsilon!=0`, beginning from the displayed `C2` form and including the
full `R_(D+2)` support equation and actual `A_p,B_q`; only after a solution
survives that test should one continue higher rows. This packet claims no
source admission, q>1 transfer, integrality, W16 closure, or JC2 conclusion.
