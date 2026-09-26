# Independent review: W16 chart transport

Verdict: the corrected transition and divisor calculations are algebraically
valid under the stated setup. This review validates only the scoped
coordinate-transport claim; it does not promote the result or decide the
underlying strict-pair problem.

## Independent derivation

At fixed `u`, `s=1/u` is fixed and `t=u^3 c-u^2=u^2(uc-1)`. Thus
`dt/dc=u^3`, and for `z=1/t`,

```text
 dz/dc = -u^3/t^2 = -u^3*z^2,
 d/dz = (dc/dz)d/dc = -u^(-3)*z^(-2)*d/dc.
```

Differentiating `A=P/t^p` and `B=Q/t^q` at fixed `u` gives the claimed
normalization identity: the terms from differentiating `t^(-p)` and
`t^(-q)` cancel in `k*A_c*B-h*A*B_c`, since `kp=hq`. The residual is
`t^(-(p+q))*H`. Therefore

```text
Omega = -u^(-3)*z^(-2)*t^(-(p+q))*H
      = -u^(-3)*t^(2-p-q)*H
      = -u^(-3)*t^(1-N)*H.
Xi = t^(D-1)*Omega
   = -u^(-3)*t^(-epsilon)*H
   = -u^(-3-2*epsilon)*v^(-epsilon)*H,
```
where `t=u^2*v`, `N=p+q-1`, and `epsilon=N-D`. The reciprocal in the
chain rule is essential and is correctly used in the active result.

The affine rational divisor identity follows directly from that last factor:
`div(Xi|chart)=div(H)-(3+2*epsilon)V(u)-epsilon V(v)`. The displayed
pole orders correctly take the positive part after subtracting the
multiplicity of `H`; `u=0` and `v=0` are disjoint in this affine chart.
For generic `u!=0`, `t` has a simple pole at `c=infinity`. If
`m=deg_c(H)`, then the order is `epsilon-m`. Since `deg_c(P)=p` and
`deg_c(Q)=q` on this chart and the top terms of `H=kP_cQ-hPQ_c` cancel
by `kp=hq`, `m<=p+q-2=N-1`; hence the pole bound is at most
`max(0,N-1-epsilon)=D-1`.

Finally, `det(d(s,t)/d(u,c))=(-u^(-2))*u^3=-u`, so
`J_(u,c)=-u*kappa`, as stated.

The active result has no incorrect `Omega=-u^3*z^2*(...)` or
`Xi=-u^3*t^(-epsilon)*H` formula. Such obsolete formulas appear only in
the erratum as explicitly labeled superseded material. The active result
makes no assertion of intrinsic regularity and does not exclude or construct
a strict pair; its scoped nonclaims are consistent with this review.

## Freeze and provenance audit

SHA-256 checks against `freeze.json`:

| Frozen path | Recorded | Observed | Status |
|---|---|---|---|
| strict-wronskian-divisor/result.md | `2caf6abb2c80c10d03f3036569c69c250dd722bf327afd3ec80fdee4a7029be2` | same | match |
| strict-wronskian-divisor/review-independent-luna/review.md | `7243d2dbcaee0d543bb568a702ad844f1502ec6ddbdc56a1d2b73b12cf10c23d` | same | match |
| vertical-content/result.md | `afd74091d5b250016ed4de679caaa28063487585379e62751fa550d2f1914e47` | same | match |
| vertical-content/review-independent-luna/review.md | `31fb4d7ff374a9552fb4bc3308d8612bed0fc19842e8a790664efe5b3d25efec` | same | match |
| docs/proof-graph.yaml | `57cec741e715cb84cff862d4d50a13e1d9c7923da47f44105dad1841e69d8632` | `2fcf67dd97d1a01f5ff4c10e27b921f7a35ebda187c570564b8ce6a46e298aa9` | mismatch |
| docs/queue/w16.yaml | `8fe6b9942ad89580e2497f99c1189791622e8ff28c7280248708e16e09c3e98d` | `2f678de9b4456efd9ba653d35ef2d840986ba61e6a4990bad4ced3339a7e40dc` | mismatch |
| chart-transport/result.md | `ceaea7a96161b309065c832fc57e4949ba16bbf679df1177d1ce0655eae8f86b` | same | match |
| chart-transport/candidate.patch | `504d9c8c4e9349da4d14a095018670658a87867e33dc7d632364b108f93f368a` | same | match |
| chart-transport/erratum.md | `1b1e09f5f2fe9c563dd51500723d63ae903314978fa7c0f010db4bf6e4926a25` | same | match |

The two mismatching shared-state files are already modified in the worktree;
their current contents and the contents at the recorded base commit do not
match the freeze digests. I did not edit them. The freeze's superseded result
digest is `db534d543742ac10fcdf346e52ea203a0bd26268f244d8081e74a125d71296d7`;
the old result artifact is not present in this packet, so that historical
payload digest cannot be recomputed from the available files. The erratum
records it consistently, and the corrected result, patch, and erratum digests
are independently verified above. Recorded base commit:
`5dbb226b9f7143bef11317388d5f2f844c87bd3f` (matches repository `HEAD`).
