# Independent Luna Low review: W16 positive-M equality exclusion

24 September 2026. Fresh audit of the revised, exact-control freeze.

## Verdict

**PASS WITH SCOPE.** The positive-M equality coefficient system is incompatible under the stated conditional `q_chart=1, n=3, beta=s` hypotheses. The D/E identities and all special-fibre branches are valid. No bad bridge occurs within that scope.

## Reviewed object and freeze

- `result.md` SHA-256: `57e1c3edaf6a8babf6fe0077ba98321183378696f24c378b51a0daa24b272aa7`.
- `candidate.patch` SHA-256: `30c92e73fc4f0af82ecd99e1c77c819eee87c68f8cd1589dbb8125b955fb6e98`.
- Candidate `freeze.json` SHA-256: `fd6513d4dfc7eab810c53b2de5b05f8e2e287343f1fdbddb2a926cb018b78dd7`.
- Frozen base `608cbe36ec7d0fa6b5958ff065f3b2368058a3eb` exists. Eleven non-AGENTS pinned inputs match their recorded hashes in the worktree; the pinned AGENTS hash matches `base:AGENTS.md` exactly. Live `AGENTS.md` has since changed, so I treated the frozen base version as the input.
- The exact-control addition is present in this reviewed result. Its arithmetic checks: for `A=1+z^2`, `B=1+3z^2/2`, `B^2-A^3=z^4(-3/4-z^2)` and `3A_zB-2AB_z=3z^3`.

## D and E identities

Set `N=p+q-1`, with `qh=pk=N+w=dhk`. From
`B^h-lambda*A^k=z^N G`, the unit
`X=B^h/(lambda*A^k)` satisfies
`X-1=z^N G/(lambda*A^k)`. Since `lambda*a_0^k=b_0^h`, its logarithmic derivative gives

```text
D_z/(AB) = -(log X)_z,
D_z = (k A_z B-h A B_z)
    = -N*a_0*gamma/b_0^(h-1) * z^(N-1) + O(z^N).
```

`deg_z(D_z)<=N`; its `z^N` coefficient is `(kp-hq)a_p b_q=0`. Thus it is exactly the displayed scalar times `z^(N-1)`. Substituting `r=a(s-s0)^M`, `gamma=b(s-s0)^(ML+1)`, and the reviewed scalar for `b` gives
`delta(s)=N*kappa*(s-s0)/(d-M)`, with the sign as stated.

Direct differentiation of `P=t^pA(t^-1)`, `Q=t^qB(t^-1)` gives
`J=t^N E`; hence `J=kappa` is exactly `E=kappa*z^N`. These are polynomial identities and may be specialized at `s=s0`, including if `s0=0`.

## Special-fibre audit

The constant terms of `A0=A(s0,z)` and `B0=B(s0,z)` vanish because `M>0`.

1. **Both zero polynomials.** Then `P(s0,t)=Q(s0,t)=0`, so both t-derivatives vanish and `J(s0,t)=0`, impossible.

2. **Only A0 is zero.** At `s0`, `P_t=0` and `P_s Q_t=kappa` in `C[t]`. Units in `C[t]` are constants, so `Q_t=c`, `P_s=kappa/c`, `Q=ct+e`; consequently `A_s=(kappa/c)z^p` and `B0=z^(q-1)(c+ez)`. Differentiating D's identity at `s0`, the `z^(N-1)` coefficient is `kp*kappa-h(q-1)*kappa=h*kappa`; the `e z^N` coefficient cancels by `kp=hq`. Equality with `delta'=N*kappa/(d-M)` would give `N=h(d-M)`, but `N-h(d-M)=dk+hM-1>0`.

3. **Only B0 is zero.** Here `Q=0`, so `-P_t Q_s=kappa`; thus `P=ct+e`, `Q_s=-kappa/c`, `A0=z^(p-1)(c+ez)`, and `B_s=-(kappa/c)z^q`. Differentiating D gives coefficient `k*kappa` at `z^(N-1)`; its `e z^N` term again cancels. This would give `N=k(d-M)`, contradicted by `N-k(d-M)=dh+kM-1>0`.

4. **Neither zero.** Since `delta(s0)=0`, `k A0' B0-h A0 B0'=0`; equivalently `(A0^k/B0^h)'=0` in `C(z)`, so `A0^k=c0 B0^h`. Coprimality and unique factorization give `A0=alpha0 R^h`, `B0=beta0 R^k` for a common polynomial `R`; `R(0)=0` and `deg R<=d`. At any nonzero root `rho` of `R`, both values and both z-derivatives of A0,B0 vanish because `h,k>=2`; therefore `E(s0,rho)=0`, contradicting `kappa*rho^N!=0`. Hence all roots of R are zero and `R=c z^m`, `1<=m<=d`. If `m=d`, P and Q specialize to constants. If `m<d`, their t-degrees are `h(d-m), k(d-m)`, both at least two. In either edge, `P_t(s0,0)=Q_t(s0,0)=0`, contradicting the constant Jacobian.

This exhausts the cases. The degree/valuation requirements used are explicit: `d>M>=1`, `N=dh+dk-1`, `h,k>=2`, `gcd(h,k)=1`, and nonzero leading scalars. Thus both positive constants in the two exact-one-zero inequalities are indeed positive integers.

## Applicability and surviving scope

The reviewed result is conditional on the frozen one-root positive-M equality lemma and the exact selected-chart key-form coefficient hypotheses. The D/E proof is hand-checkable and does not depend on CAS. The full H_j membership rows and the stated common-power prefix `A=a0 R^h, B=b0 R^k mod z^N` are unnecessary for the contradiction; they are valid extra system data, not proof gaps. The exact control is only a power-identity/D control, with zero Jacobian and `d=1`; it is not a positive-M solution or Keller pair.

No actual normalizer-chart entrance, `M=0` case, strict-degree branch, `q_chart>1` transfer, literal `C[P,Q]` integrality, or unrestricted JC2 conclusion is proved. The complete-diagram entrance and global Keller realization remain conditional.

## Required audit fields

- **FIRST BAD BRIDGE:** none within the stated positive-M conditional coefficient system.
- **REPLACEMENT ARGUMENT:** none required.
- **CONDITIONAL SUFFIX THAT SURVIVES:** the full special-fibre exclusion above, conditional on the reviewed equality lemma and selected-chart source identities.
- **UNNECESSARY DEPENDENCIES:** full H_j rows and the common-power prefix are not used by the contradiction.
- **NON-CLAIMS:** no chart admission, no other branch transfer, and no global JC2 conclusion.
- **REOPENING CONDITION:** a changed pinned input/hypothesis, a counterexample to either exact D/E identity under these hypotheses, or a failure in the cited one-root lemma would require a fresh audit.
