# Independent review: q=2 residual control

**Decision: PASS WITH SCOPE.** Reviewed 25 September 2026 against the frozen packet and its named inputs.

The coefficient of `Y^(p+s-1)` is `s a'b-pab'`; with `a=alpha rho^h`, `b=gamma rho^k`, and `p=dh`, `s=dk`, it vanishes. Direct expansion of the next coefficient gives

```text
(s-1)a'B + s b A' - p a B' - (p-1)A b' = 0.
```

After division by `ab`, substituting `U=A/a`, `V=B/b`, the derivative terms are `dk U' - dh V'`; the remaining terms are `(rho'/rho)(kU-hV)`. Thus `Z=kU-hV` satisfies `dZ'+(rho'/rho)Z=0` exactly.

At a root of `rho` of multiplicity `m`, a nonzero rational solution has order `-m/d`. Hence every root multiplicity is divisible by `d`. For `0<R<d`, this is impossible. For `R=d`, it forces one root of multiplicity `d`, so `rho=c(X-xi)^d`; the stated even-`d` branch is the only residual diagonal exception. The `R=0` statement also follows directly, since then `Z'=0`.

The lower membership criterion bounds the coefficient degrees as stated: for the `Y^(p-1)` coefficient, a monomial `X^a` has weight `2a-(p-1)`. The maximal forbidden positive weight gives `a<=p-2` when `p` is even; for odd `p`, the endpoint `a=p-1` is allowed. The same calculation applies to `B`. These bounds are compatible with the forced factor relation for `R<d`; no contradiction is asserted.

The one-weight controls have nonnegative integral `X` exponents and `D>=2M` throughout the stated residual, including `R=d` with even `d`. Their leading `Y` terms are `X^(hR)Y^(dh)` and `X^(kR)Y^(dk)`. The one-weight divisibility criterion proves membership in the fixed `q=2,e=1,beta=w^2` chart ring. The parity of every `Y` exponent matches `D`, so `A=B=0`; consequently the top Jacobian row and the next row vanish. This establishes compatibility of the membership rows with only those two Jacobian equations.

Scope is correctly limited. The constructed pair is not claimed to have nonzero constant Jacobian, satisfy the remaining Jacobian rows, or be an actual Keller pair or an admitted realization of a chart. No q=2 chart-admission result, q=1 consumer, source realization, or full Keller pair follows. The distinct source and cover fields are preserved.

No mathematical defect found in the packet within this scope.
