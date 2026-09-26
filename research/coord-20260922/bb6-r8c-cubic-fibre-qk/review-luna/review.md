# Independent Luna review: cubic one-coordinate Keller theorem (C3)

- **Verdict:** INDEPENDENT-PASS-WITH-SCOPE for Theorem C3, and for its stated row-8c consequence conditional on the exact marked bb2 chart.
- **Scope:** For `P,Q in C[f,u]`, with `deg_u(P)=3` and `J_(f,u)(P,Q)=k in C*`, the stated normal form and polynomial inverse follow. The same applies with `P,Q` interchanged (use `Q,-P`). There is no bound on the mate degree or condition at infinity. Thus an actual row-8c realization supplying the original global plane coordinates `(f,u)` with `deg_u(P)=3` or `deg_u(Q)=3` is excluded.
- **Outside scope:** Production of that marked chart for every residual row-8c source remains open. The bookkeeping `z=(1,6,1) => p_2=deg_u(P)=3` is imported from the stated twig formula, not reproved here. The composite-degree cases `p_2=4,6`, other row-8c patterns, and unrestricted JC2 are not settled. The prime-degree remark in section 5 is not needed for this verdict.
- **First invalid bridge:** None found in sections 1–4 or in the conditional chart application.

## Reconstruction

Write `P=A u^3+B u^2+C u+D`, and let `q_n(f)u^n` be the leading term of a nonconstant mate. The `u^(n+2)` coefficient of the constant Jacobian is `n A' q_n - 3 A q_n' = 0`, so `q_n^3/A^n` is a nonzero constant. Whenever `3|n`, subtract the corresponding constant multiple of `P^(n/3)` to lower the mate's `u`-degree without changing its Jacobian. At the first remaining degree, `3∤n`, orders at every zero of `A` show that each multiplicity of `A` is divisible by three. Hence `A=a^3`. The depressed coordinate `v=a u+B/(3a^2)` gives `P=v^3+p v+q` and `J_(f,v)(P,Q)=k/a`.

For `t=P`, put `t=tau^3` and expand the chosen cubic root `v(tau)` at infinity. The coefficientwise derivation in `f`, holding `tau` fixed, satisfies

```
delta Q = -J(P,Q)/P_v = -(k/a) dv/dt,    dv/dt = v'(tau)/(3 tau^2) = O(tau^-2).
```

Thus every coefficient of `tau^m` for `m>=-1` in `Q(v(tau))` is constant. The monic Faber polynomials `Phi_m(v;p,q)` have `Phi_m(v(tau))=tau^m+O(tau^-1)`. Subtracting their constant-coefficient terms successively leaves a polynomial in `v` that is `O(tau^-1)`, hence zero because a nonzero polynomial in `v(tau)~tau` has a nonnegative leading power. Therefore `Q=sum kappa_m Phi_m`, with constant `kappa_m`. Terms with `3|m` are polynomials in `P` and can be removed; call the remainder `Qtilde`, and let its top index be `n`, with `3∤n`.

At a proposed root `f=r` of `a`, set `x=f-r` and take the maximal pole weight `mu=max(-ord(p)/2,-ord(q)/3)>0`. The leading forms are `P_+=x^(-3mu)g(W)` and `Qtilde_+=x^(-nmu)psi(W)`, where `W=x^mu v`, `g=W^3+p_0 W+q_0`, and `psi=kappa_n Phi_n(W;p_0,q_0)`. If their Jacobian vanished, then `psi^3=c g^n`. Since `3∤n`, every root multiplicity of the cubic `g` would be divisible by three, forcing the depressed monic cubic to be `W^3`, contrary to `(p_0,q_0)!=(0,0)`. The leading Jacobian is consequently nonzero. Comparing it with `k/a` gives

```
n g'(W)psi(W)-3g(W)psi'(W)=K,    K!=0,
```

so every root of `g` is simple and is not a root of `psi`.

The decisive plane input is the original polynomial section `u=0`, which is `v=b=B/(3a^2)`. Since `D=P(f,0)=b^3+p b+q` is polynomial, the pole of `b` is at most `mu`, and its leading scaled value is a root of `g`. Since `Q(f,0)` is also polynomial and the removed `E(P)` term is regular there, the top weighted term of `Qtilde(x,b)` forces that same value to be a root of `psi`, a contradiction. This rules out every zero of `a`, so `A` is a nonzero constant and `p,q in C[f]`.

At `f=infinity`, the same leading-form noncancellation gives `(n+2)mu=1`, where `mu=max(deg(p)/2,deg(q)/3)>=1/3`. Thus `n=1`, `mu=1/3`: `p` is constant and `q=lambda f+c_0` with `lambda!=0`. The reduced mate is `s v`, with `s!=0`; therefore `P=v^3+c_1v+lambda f+c_0`, `Q=E(P)+s v`, and `a lambda s=k`. Solving `v=(Q-E(P))/s`, then solving for `f`, followed by `u=(v-b(f))/a`, gives polynomial inverse coordinates and all four inverse identities.

Fractional weights cause no exception: the pole weights have denominator dividing six. If the section `b` has strictly smaller pole than `mu`, its scaled leading value is zero, which is still a root of `g`. The divisibility argument uses all cubic factor multiplicities, not a generic-root assumption.

## Interface, controls, and computation

The row-8c deduction applies to an actual polynomial Keller pair on the original plane. It is valid once the marked bb2 chart supplies global polynomial coordinates `(f,u)` and the stated `u`-degree. It does not establish that every abstract marked twig is realized in such a chart. At that exact interface, the result goes beyond the reviewed `p_N<=47` degree transfer: it excludes the whole degree-three-in-`u` slice regardless of `p_N` or mate degree, including the `p_N=38` checkpoint.

The dimension-two step is essential. The Faber argument differentiates the single algebraic relation `P(f,v)=tau^3` to obtain one scalar equation for the one mate; the section `u=0` then supplies the pole contradiction. In the cited 3D normalization control, fibres have dimension two and a `3x3` Jacobian does not provide this one-variable equation or a distinguished plane section. The proof therefore makes no inference from that control and is not dimension-free.

The author's symbolic Faber checks and finite-field mate searches are consistency checks, not proof of the universal statement. Opus's independent finite-field oracle follows a separate code path and adds corroboration for selected cases, but it also does not establish C3. The verdict rests on the algebraic reconstruction above; no computation is needed to close any step.

## Frozen inputs

- Base commit: `baea9c093f1054a160de8ccd77bc97c6c58c07ce` (also `origin/main` at review start).
- Proof blob: `4902b61dcdae2ed0e5b0ba6047a4c820931c6b8a`; SHA-256 `1ed80650ad35692e1fd485b685748f6c78bd54b2db470ea2a438320a28c0a0a1`.
- Opus review blob: `4692f2406dc8feca93ebfddc5e2f84f6c25ca424`; SHA-256 `97ad78b39a53e6f6dbdd772b9ceb555c0180b770f2a729fe56a5ad1d5fe05f50`.
- Oracle/code SHA-256: `faber_check.py` `5374670761b71a92f032cf4a8cbea8f926494cdcc08e98f297c0c6b352227db9`; `mate_oracle.py` `950261bde5c8067e1589054d190c058653f29a68b631a601bbb945cd21504797`; Opus `oracle.py` `bec6142fc4e4b1b987fde594d2f91772dabb57dbabd3c62eb41a7226336ef4d0`.
