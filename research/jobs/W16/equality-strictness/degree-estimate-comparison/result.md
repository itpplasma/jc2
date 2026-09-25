# W16 degree-estimate comparison: the equality floor survives

25 September 2026. Scoped comparison for `W16/equality-strictness/degree-estimate-comparison`.

## Claim and scope

Let `P,Q in C[s,t]` satisfy the fixed-pair hypotheses of the reviewed W16
all-r equality packet:

```text
J(P,Q)=kappa in C*,   deg_t(P)=dh,   deg_t(Q)=dk,
d>=1, h,k>=2, gcd(h,k)=1,
[t^(dh)]P=alpha*r^h,   [t^(dk)]Q=beta*r^k,
alpha,beta in C*,   0!=r in C[s].
```

Set `L=hk-h-k`, `W=Q^h-(beta^h/alpha^k)P^k`, `w=deg_t(W)`, and
`rho=deg_s(r)`. The accepted fixed-pair coefficient result excludes
`w=dL+1`; together with the exact-J lower floor, its conclusion is
`w>=dL+2` under exactly the hypotheses above. It does not establish chart
admission, transfer to `q_chart>1`, literal target-ring integrality, or JC2.

This note compares that result with the classical degree estimates. It does
not reprove the coefficient theorem. It shows that the direct legal weighted
specialization of Shestakov--Umirbaev, Makar-Limanov--Yu, and Vénéreau gives
the floor `w>=dL+1`; in the equality case, its residual coefficient
condition is already met by the accepted W16 coefficient identity. Thus
these degree estimates alone do not recover the strict successor.

## Legal partial-degree specialization

The cited results use algebraically independent polynomials and ordinary
total degree (or a positive integral weighted degree). Applying them directly
to `C(s)[t]` is invalid: over `C(s)`, any two polynomials in the single
variable `t` are algebraically dependent. Instead, fix a positive integer
`M` and use the allowed source weights `wt(s)=1`, `wt(t)=M`, equivalently
replace `t` by `v^M` and take total degree in `(s,v)`. Write

```text
rho = deg_s(r),  D_M=d*M+rho,
a=deg_(1,M)(P)=h*D_M,  b=deg_(1,M)(Q)=k*D_M.
```

These equalities hold for every sufficiently large `M`: the leading
`t`-terms then dominate every lower `t`-coefficient, and their `s`-degrees
are `h*rho` and `k*rho`. Also, for sufficiently large `M`,
`deg_(1,M)(W)=M*w+sigma`, where
`sigma=deg_s([t^w]W)`. All quantities `rho,sigma` are fixed as `M` varies.
Put `D_M=dM+rho`; then `gcd(a,b)=D_M` and the `(a,b)`-weighted degree of
`Y^h-(beta^h/alpha^k)X^k` is `hk*D_M`.

## Makar-Limanov--Yu, Proposition 1.2

Their Proposition 1.2 applies because `J(P,Q) != 0` implies algebraic
independence. Their Remark 1.3(3) explicitly permits the positive integral
weights `(1,M)`. After `t=v^M`,

```text
J(P(s,v^M),Q(s,v^M))=kappa*M*v^(M-1),
deg_(1,M)(dP wedge dQ)=2+(M-1)=M+1.
```

Consequently the proposition's factor is

```text
1 - D_M*((h+k)*D_M-(M+1))/(h*k*D_M^2),
```

and its application to `W`, whose polynomial in `(P,Q)` has weighted degree
`hk*D_M`, gives

```text
deg_(1,M)(W) >= h*k*D_M - ((h+k)*D_M-M-1)
                = L*D_M+M+1
                = (d*L+1)*M + L*rho + 1.                 (MLY)
```

This is the explicit weighted form of the partial-`t` estimate; it retains
the contribution `sigma` from the coefficient of `t^w`.

## Shestakov--Umirbaev

The same substitution makes the leading homogeneous forms

```text
Pbar=alpha*rho0^h*(s^rho*v^(d*M))^h,
Qbar=beta*rho0^k*(s^rho*v^(d*M))^k,
```

where `rho0` is the leading coefficient of `r`. They are algebraically
dependent, neither is a polynomial in the other, and the pair itself is
algebraically independent. Thus it is a `*`-reduced pair. If `h<k`, order
the pair as `(P,Q)`: the SU parameter is `p=a/gcd(a,b)=h`, and
`deg_Y(Y^h-lambda*X^k)=p`; the theorem uses `q=1,r_SU=0`. Its Poisson-bracket
degree is `deg[P,Q]=2+deg J(P,Q after substitution)=M+1`. The bound is

```text
p*b-b-a+deg[P,Q] = L*D_M+M+1.
```

If `k<h`, exchange the generators and use the `X^h` term instead; the same
bound results. Hence SU gives exactly (MLY) in this specialization. MLY's
Proposition 1.2 does not need the `*`-reduced hypothesis, but it gives no
larger number here.

## Vénéreau's parachute

For the substituted pair, Vénéreau's two-generator notation has parachute

```text
Delta_par = a+b-2-max(deg J after substitution)
          = a+b-2-(M-1) = a+b-M-1.
```

The top forms above are powers of the same monomial with coprime exponents.
For `Z=s^rho*v^(d*M)`, they are nonzero scalar multiples of `Z^h` and
`Z^k`. Since `gcd(h,k)=1`,
`C(Pbar,Qbar)=C(Z)` and `[C(Z):C(Z^k)]=k`, so the minimal-polynomial
degrees in Vénéreau's theorem are `s_P=k` and, symmetrically, `s_Q=h`.
Applying its bound
`deg G >= deg(f_i)*deg_(f_i)(G) - Delta_par*floor(deg_(f_i)(G)/s_i)`
to either generator gives

```text
k*a-Delta_par = h*b-Delta_par = L*D_M+M+1,
```

again exactly (MLY). This uses Vénéreau's classical total-degree theorem
after the explicit substitution; it does not silently identify total degree
with `deg_t`.

## Exact consequence and obstruction

Substitute `deg_(1,M)(W)=M*w+sigma` into (MLY):

```text
M*(w-(d*L+1)) + sigma >= L*rho+1.                         (1)
```

For all sufficiently large `M`, (1) implies the strict partial-degree
floor `w>=d*L+1`. At equality it says only
`sigma>=L*rho+1`.

The reviewed W16 equality calculation gives, under the equality hypothesis,

```text
[t^w]W = -beta^(h-1)/(N*alpha) * r^L * Delta,
N=d*(h+k)-1,
Delta in C[s] nonconstant.
```

Hence `sigma=L*rho+deg_s(Delta)>=L*rho+1`, so (1) is compatible with the
candidate equality branch. The positive integer-weight degree estimates
therefore supply no contradiction at `w=dL+1`, and cannot by themselves
prove `w>=dL+2`. The accepted strict equality exclusion is an additional
fixed-pair coefficient argument using the full Jacobian and special fibres;
the classical bounds neither replace it nor conflict with it.

This is only an obstruction to obtaining the strict successor from these
direct degree estimates and this coefficient-degree consequence. It is not
a claim that every possible use of the cited theories is exhausted. No
stronger estimate, new coefficient theorem, or broader W16/JC2 conclusion is
claimed.

## References

- Shestakov--Umirbaev, *Poisson brackets and two-generated subalgebras of
  rings of polynomials*, JAMS 17 (2004), Theorem 2,
  [DOI 10.1090/S0894-0347-03-00438-7](https://doi.org/10.1090/S0894-0347-03-00438-7).
- Makar-Limanov--Yu, *Degree estimate for subalgebras generated by two
  elements*, JEMS 10 (2008), Proposition 1.2 and Remark 1.3(3),
  [official paper PDF](https://ems.press/content/serial-article-files/31634?nt=1).
- Vénéreau, *A parachute for the degree of a polynomial in algebraically
  independent ones*, Theorem and two-generator corollary,
  [arXiv:0704.1561 PDF](https://arxiv.org/pdf/0704.1561).

## Review boundary

The derivation is conditional on the fixed-pair hypotheses displayed above
and on the already-reviewed W16 coefficient result cited in
`research/controller-20260925/w16-equality-strictness/review-resolution.md`.
An independent review should check the weighted Jacobian degree, the
`*`-reduced and minimal-polynomial calculations, and the equality coefficient
comparison. No parent state is promoted here.
