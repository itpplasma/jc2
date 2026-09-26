# Notation addendum: inverse chart pullback

25 September 2026. The corrected result is pinned to base
`7e1db32b30944d129a72fed76bbfc66fb66c661d`. Its SHA-256 is
`2002948d2bcd998300f81b52b6cd98bcfa5f0bdc2d7746be66b753f42fef6f9f`, and
its result-only patch SHA-256 is
`426e1d60c690ce125964cae2bac73746205ba21b6020b3e27fef1ecbf6287efd`.
The original review SHA-256 is
`79b73aab6495451242a029065d8f40820d911ac91d808cac13166f77817f6896`.
`HEAD` and `main` both resolve to the pinned base; the three supplied hashes
recompute exactly.

The explicit inverse chart map
`iota(u,c)=(s,t)=(u^(-1),u^3(c-beta(u^(-1))))` resolves the pullback
direction. In coordinate order `(c,u)`,

```text
Jac_(c,u)(s,t) = s_c*t_u - s_u*t_c
                = 0 - (-u^(-2))*u^3
                = u.
```

Thus `Jac_(c,u)(P o iota,Q o iota)=kappa*u` whenever
`Jac_(s,t)(P,Q)=kappa`. The derivative of beta occurs only in `t_u` and is
annihilated by `s_c=0`. The correction fixes notation only; the reviewed
coefficient proof and its scope are unchanged.
