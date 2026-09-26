# Quintic-simple Q cap retained; J2 gate corrected

25 September 2026. **Correction packet; fresh review pending.** This packet
preserves the earlier
`children/qcap-j2-20260925/` artifact and supersedes only its J2 right-hand
side and `F2` definition. The uniform Q-side cap implication is unchanged.

Keep the conditional selected carrier
`q_chart=1,n=3,beta=s`,
`rho=(s-a)^5(s-b)`, `a!=b`, even `d>=4`, coprime `h,k>=2`,
`p=dh`, `q=dk`, `w=d(hk-h-k)+2`, `D=d(h+k)-2`, the original coordinate
`s`, and one same pair with `kappa!=0`. No root is identified with `s=0`.

## Valid uniform Q-cap implication

From the literal P-side `H^P_(p-2)` cap, the infinity coefficients in

```text
A0=alpha*s^(3p)*(1+a0/s+O(s^-2)),
A1=p*alpha*s^(3p-2)*(1+a1/s+O(s^-2)),
A2=binom(p,2)*alpha*s^(3p-4)*(1+a2/s+O(s^-2))
```

satisfy `a2=2*a1-a0`. The cap also gives the displayed degree bounds and
leading coefficients. With `e=a1-a0`,

```text
A1/A0=p*s^-2*(1+e/s+O(s^-2)),
A2/A0=binom(p,2)*s^-4*(1+2e/s+O(s^-2)).
```

Exact coefficient extraction from `B^h-lambda*A^k=z^D G` gives

```text
B1/B0=(k/h)*(A1/A0),
B2/B0=(k/h)*(A2/A0)+binom(k/h,2)*(A1/A0)^2.
```

Put `r=k/h=q/p`. Then
`r*binom(p,2)+binom(r,2)*p^2=binom(q,2)`, so

```text
B1/B0=q*s^-2*(1+e/s+O(s^-2)),
B2/B0=binom(q,2)*s^-4*(1+2e/s+O(s^-2)).
```

If `B0=beta*s^(3q)*(1+b0/s+...)`, write
`B1=q*beta*s^(3q-2)*(1+b1/s+...)`. R1 gives `b1=b0+e`. The
literal Q-side `H^Q_(q-2)` cap requires the relative next coefficient of
`B2` to be `2*b1-b0=b0+2e`, exactly as R2 supplies. Therefore
`H^Q_(q-2)` follows at this coefficient order from R1, R2, and
`H^P_(p-2)`, uniformly in the stated parameters. This conclusion is
independent of J2 and remains valid in the prior packet.

## Corrected J2 gate

The exact coefficient law is

```text
E_m=h*kappa*[z^(m-1)]B^(h-1).
```

For `m=2`,
`[z]B^(h-1)=(h-1)*B0^(h-2)*B1`. Thus the same-pair J2 equation is

```text
(w-2)*A0'*G2-p*A0*G2'
 +(w-1)*A1'*G1-(p-1)*A1*G1'
 +w*A2'*G0-(p-2)*A2*G0'
 = h*(h-1)*kappa*B0^(h-2)*B1.
```

Define

```text
N2=(w-1)*A1'*G1-(p-1)*A1*G1' + w*A2'*G0-(p-2)*A2*G0',
F2_correct=N2-h*(h-1)*kappa*B0^(h-2)*B1.
```

For `W=rho^((w-2)/2)` and `A0=alpha*rho^(p/2)`, direct
differentiation rewrites the `G2` terms as
`-p*A0*W*(G2/W)'`; hence J2 requires
`(G2/W)'=F2_correct/(p*A0*W)`. If `G2` is polynomial, `G2/W` has pole
order at most `ord(W)` at either marked root, and its derivative has pole
order at most `ord(W)+1`. The exact necessary gate is therefore

```text
(s-a)^(5p/2-1)*(s-b)^(p/2-1) divides F2_correct.
```

The root exponents from the earlier packet were correct, but for `h>2` the
polynomial to which they apply changes by the factor `h-1`. For `h=2` the
old and corrected J2 equations agree. The correction does not establish that
the globally forced `G2=[z^(D+2)](B^h-lambda*A^k)`, with `D+2=p+q`,
satisfies J2. All later `R_m,J_m`, lower membership rows, both ordinary-t
endpoints, and source/chart admission remain unresolved. No full pair,
uniform obstruction, or W16/JC2 result follows.

## Exact check and review status

The adjacent verifier reruns the exact two-root R2/H-cap sample and its
mutated-K control from the preserved packet. It also expands `[z]B^(h-1)`
exactly for `h=2,3,5`; for symbolic `B0,B1` and `kappa!=0` at `h=3`,
omitting `h-1` changes the right side by `3*kappa*B0*B1`, a nonzero
polynomial. The root
order arithmetic is checked on the same admissible `(d,h,k,a,b)=(4,3,2,2,5)`
sample. These are exact consistency checks, not a solution or exclusion.

Fresh independent Luna review is required before this correction is
integrated or treated as reviewed. No graph, queue, plan, status, or prior
packet file is changed.
