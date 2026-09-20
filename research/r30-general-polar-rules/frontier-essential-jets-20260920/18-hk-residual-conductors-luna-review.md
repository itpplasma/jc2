# Independent Luna review: HK residual conductors

**Frozen base:** `main@cb68afa798922456d987b4fa5f1e7a42d109cb97`
**Verdict:** PASS WITH SCOPE.

The exact checker returns `PASS_EXACT_HK_RESIDUAL_CONDUCTORS`. Independently,
the residual `K=0` curve has
`A_C=C[z^2,z(1+z^4)]=C[H]+z(1+H^2)C[H]` inside its normalization `C[z]`.
For `q=a(H)+z b(H)`, both `q` and `zq` lie in `A_C` exactly when
`1+H^2` divides both `a` and `b`. Hence the normalization conductor is
`(1+H^2)C[z]`, with contraction `(1+H^2,W)`.

The curve `C_H: U^2=L^3+2L` is smooth because its equation and gradient have
no common zero. It has `K=-1` and is disjoint from `E` (`K=0`); the residual
`K=0` curve meets `E` only at
`H=K=V=W=L=U=0`. The conductor support is `1+H^2=0`, not the HK collision
`V=W=0`.

**First unsupported bridge:** transferring the residual conductor and
incidence facts into a global `C[V]` coefficient adapter, conductor/infinity
obstruction, or boundary-constancy theorem. No JC2 conclusion follows.

Reviewed note SHA-256:
`ad22313544922f67a404d3273f7f4c2fb24057d7b45ed0ee8d687a7fd51d1c5a`.
Reviewed checker SHA-256:
`77d495688e617195eb5af4d7589379015455bd1586bfa4ae6ed1294687448734`.
