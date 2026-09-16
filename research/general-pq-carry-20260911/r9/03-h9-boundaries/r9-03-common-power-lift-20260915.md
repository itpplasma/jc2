# R9-03 lemma: a strict commuting first face has a polynomial common root

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

## Statement

Let `a,b,D,E,W` be positive integers except possibly `E>=0`, with `gcd(a,b)=1` and

```
D=bW-aE>0.
```

Let `1<m<n`, `gcd(m,n)=1`. Suppose `H,K in C[delta,t]` are complete first faces for the weight

```
wt(delta)=-a,
wt(t)=b,
```

of weights `mD,nD`, respectively; the old exposed endpoint monomials

```
delta^(mE)t^(mW) in H,
delta^(nE)t^(nW) in K
```

occur with nonzero coefficient and have maximal `t` exponent on these faces. If

```
J(H,K)=0,
```

then there is a polynomial weighted-homogeneous `Q in C[delta,t]`, of weight `D`, with old endpoint `delta^E t^W`, and nonzero constants `lambda,mu`, such that

```
H=lambda Q^m,
K=mu Q^n.                                        (1)
```

If the first face is nontrivial, `Q` is nonmonomial and has the unique form

```
Q=delta^k t^l psi(delta^b t^a),
psi(0)!=0,
R=deg psi>=1,
W=l+aR,
E=k+bR,
D=bl-ak,
k>=0,l>=1.                                      (2)
```

No squarefree or primitive-effective-root condition is imposed.

## Proof

Use the angular substitution

```
delta=tau^(-a),
t=tau^b v.
```

Every monomial of `H` has tau exponent `mD`; every monomial of `K` has exponent `nD`. Hence

```
H=tau^(mD) h(v),
K=tau^(nD) kappa(v),                            (3)
```

where `h,kappa` are ordinary polynomials because the face exponents in `t` are nonnegative. Their degrees are exactly

```
deg h=mW,
deg kappa=nW,                                  (4)
```

because the old exposed endpoint has maximal `t` exponent.

The transformed face Jacobian is a nonzero monomial coordinate factor times

```
mD h kappa' - nD h' kappa.
```

Thus `J(H,K)=0` gives

```
m h kappa' - n h' kappa=0,
(kappa^m/h^n)'=0.                               (5)
```

So

```
kappa^m=c h^n                                  (6)
```

for a nonzero constant `c`. Unique factorization in `C[v]`, together with `gcd(m,n)=1`, gives a polynomial `q(v)` and nonzero constants with

```
h=lambda q^m,
kappa=mu q^n.                                  (7)
```

By (4),

```
deg q=W.                                        (8)
```

Now use the exact face lattice. If `zeta^a=1`, every monomial exponent `s` of `h` satisfies `s=mW mod a`; hence

```
h(zeta v)=zeta^(mW)h(v).
```

Similarly

```
kappa(zeta v)=zeta^(nW)kappa(v).
```

From (7), for each `zeta` there is a constant character value `chi(zeta)` with

```
q(zeta v)=chi(zeta)q(v),
chi^m=zeta^(mW),
chi^n=zeta^(nW).                                (9)
```

Choose integers `A,B` with `Am+Bn=1`. Then

```
chi=chi^(Am+Bn)=zeta^(W(Am+Bn))=zeta^W.         (10)
```

Therefore every exponent `s` occurring in `q` satisfies

```
s=W mod a.                                      (11)
```

Let `l` be the least exponent of `q`. Then

```
q(v)=v^l psi(v^a),
psi(0)!=0,
W=l+aR,
R=deg psi.                                      (12)
```

For an exponent `s` of `q`, define

```
r=(bs-D)/a.                                     (13)
```

It is integral by (11) and `D=bW-aE`. Since `r` increases with `s`, its minimum occurs at `s=l`. If that minimum were negative, the least-exponent term of `q^m` would uniquely produce in `H` a monomial with delta exponent `m r<0`, contradicting `H in C[delta,t]`. Thus

```
k=(bl-D)/a>=0.                                  (14)
```

Every exponent of `q` has the form `s=l+aj`; equation (13) then gives `r=k+bj`. Hence

```
Q=delta^k t^l psi(delta^b t^a) in C[delta,t]   (15)
```

maps to `tau^D q(v)`, and (7) pulls back to (1). Its maximum exponent `s=W` gives `r=E`, so its old endpoint is exactly `delta^E t^W`.

Because `D=bl-ak>0` and `k>=0`, one has `l>=1`. A genuine first break adds a face term beyond the old endpoint; then `q` and `Q` are nonmonomial, so `R>=1`. This proves (2). QED.

## Nonprimitive content

If `Q=B^g` for some `g>1`, equation (1) remains an identity in the unreduced polynomial `Q`. The proof never extracts `B`, never divides the source character by `g`, and never quotients the H6 deck action. Repeated factors are therefore retained exactly.

## Persistence decision

**FOLLOW THROUGH.** The polynomial common-root lift used by the strict transition is now explicit. Continue the adversarial audit of source-order budgets and exact pullback/mark preservation, then issue final delivery.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
