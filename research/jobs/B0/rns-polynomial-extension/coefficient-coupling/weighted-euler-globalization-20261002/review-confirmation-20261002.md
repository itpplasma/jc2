# Repaired input confirmation

VERDICT: PASS

REVIEWED SCOPE: Base `70ba71815804c3649a44be6be37e56e8fcd9eea0`;
repaired patch SHA256
`930987ef81ad7de918d290635ff9f2a85564d074ac4eba42bab451301f2a0e26`;
result SHA256
`ee1ad6e5cc1fd8a374ed0b1ec945c889637e1fd063377b9bb50385d715607b61`;
freeze SHA256
`3f4ba7e923407704777e5b10cecf42ef363f0c6fcab2100201f5588a3f303116`.

The normalization gap identified in the original review is repaired. At a
simple root of `1+t^n`, the stated valuation relation gives ramification index
divisible by `r`, proving irreducibility of the degree-`r` pullback. The
Bézout expression `z=P^A0*(Q/beta)^B0` places `z` in its function field and
gives `z^r=P`, `z^s=Q/beta`; adjoining it is finite and birational. The
displayed curve is smooth and normal.

Its complete finite omitted locus is `t=0, z^r=1`, consisting of exactly
`r` points. At each, `z-z0` has order `n` in the local parameter `t`, so the
finite missing ramification sum is exactly `r(n-1)`. The `n` points above
`z=0` are retained, and any other projective completion points lie over
`z=infinity`.

The other reviewed scopes remain as before: the Euler inverse result is
conditional on local finiteness, and the positive-node example's Laurent
argument covers rational functions with negative powers. The verifier is
unchanged; its bounded checks remain corroborative rather than universal.
