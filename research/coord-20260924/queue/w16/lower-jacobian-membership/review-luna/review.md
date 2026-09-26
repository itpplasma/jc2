# Independent Luna Max review: W16 lower Jacobian and membership fragment

24 September 2026. Fresh algebraic audit of the frozen candidate.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** The coefficient extraction, the first three
exact common-chart membership rows, and the proposed leading-term fragment
control are correct under the stated conditional hypotheses. The fragment
does not produce an actual pair and closes no full source-pair branch. The
first unresolved bridge is exactly the full relation
`B(z)^h-lambda*A(z)^k=z^(p+q-1)G(z)`.

## Frozen inputs

- Candidate `result.md` SHA-256:
  `dfcec39b42b61aa98ced7f0f18b6d7b570991726f9525898a58f540b3ac7adbf`.
- Candidate patch SHA-256:
  `719d6c8dd4c95584922c051a71b251141d10641aea6592a272ef46cb7d4cffa7`.
- Both match `freeze.json`; the recorded base `6b873915d00f6c70edf8d09a14684ee74e97df5c`
  and verification head `1438fad0608a57f81dfb561c9d7a735971924fc7` resolve.
- All nine dependency-file SHA-256 values in `freeze.json` were recomputed and
  match: terminal-keyform result and review; exact-Jacobian-keyform result
  and review; strict-residual result and review; equality-residual result and
  review; equality-dispute review.

## Coefficient extraction

With `z=t^(-1)`, direct differentiation gives

```text
J(P,W)=t^(p+w-1) sum_(i,j>=0)
  ((w-j)*a_i'*g_j-(p-i)*a_i*g_j') z^(i+j).
```

Since `p+w-1=q(h-1)`, comparison with
`h*kappa*t^(q(h-1))*B(z)^(h-1)` gives the stated all-order equations.
Likewise, `J(Q,W)` has prefactor `t^(q+w-1)=t^(p(k-1))`, yielding the
second all-order equation exactly. For `n=1`, the first equation has the two
terms `(i,j)=(0,1),(1,0)` and right side
`h*kappa*(h-1)*b_0^(h-2)*b_1`. For `n=2`, its three pairs yield the displayed
left side, and the right side is
`h*kappa*((h-1)*b_0^(h-2)*b_2+binom(h-1,2)*b_0^(h-3)*b_1^2)` if `h>=3`, or
`2*kappa*b_2` if `h=2`. The second identity gives the symmetric equations
with `a_i`, `b_i` interchanged in the left side and right coefficient
`lambda*k*kappa*[z^n]A^(k-1)`. Thus the extracted equations are coupled
identities, not free equations in the `g_i`.

## Membership rows

Substitution `s=u^(-1)`, `t=u^3*c-u^2` gives the stated coefficient of
`c^j`, so simultaneous polynomiality in `s,t` and `u,c` is precisely the
polynomiality of all `H_j`. For the first three descending rows, the displayed
powers and binomial coefficients follow by taking `i=D,D-1,D-2`.

Under `D>=2` and `deg(f_0)<=2D`, the `H_D` row has no negative powers. In
`H_(D-1)`, the `f_0` term has lowest exponent at least `D-1>=1`; hence this
row is polynomial exactly for `deg(f_1)<=3D-3`. Given that bound, the `f_1`
term in `H_(D-2)` has lowest exponent `-1`, while the `f_0` term has lowest
exponent at least `D-2>=0`. The `f_2` term can reach exponent `-1` exactly
when `deg(f_2)=3D-5`; exponents below `-1` cannot cancel. Consequently the
claimed necessary-and-sufficient condition
`deg(f_2)<=3D-5` and
`[s^(3D-5)]f_2=(D-1)[s^(3D-3)]f_1` is exact. It applies to `P,Q,W` here,
since `p,q,w>=2`.

For the control-triple membership assertion, every monomial `s^e*t^D` with
`0<=e<=2D` has one of the two displayed factorizations in
`C[t,st,s^2*t,c]`. Its coefficient degrees are within this bound in both
cases: `0,0,1` for `M=0`, and `hM<p`, `kM<q`, `ML+1<w` for `0<M<d`.

## Fragment control and scope boundary

The top differential equation is
`w*r'*gamma-d*r*gamma'=C*r^(L+1)`, where
`C=kappa*beta^(h-1)/alpha`. For `M=0`, it gives
`gamma'=-(C/d)*a^L`; for the one-root case, substituting
`r=a(s-s0)^M`, `gamma=b(s-s0)^(ML+1)` gives
`b=C*a^L/(M-d)`. These are the reviewed equality-residual forms. Multiplying
the equation by `h*alpha*r^(h-1)` proves
`J(P0,W0)=h*kappa*Q0^(h-1)`. Multiplying by `k*beta*r^(k-1)` and using
`lambda=beta^h/alpha^k` proves
`J(Q0,W0)=lambda*k*kappa*P0^(k-1)`. They are full polynomial identities;
therefore their lower Jacobian coefficients, including orders one and two,
hold as well. Since the triple lies in `I`, all displayed membership rows
hold. When `M>0`, the stated order-two root vanishings of `b_1` for `h=2`
and `a_1` for `k=2` are compatible: the control has these lower
coefficients zero.

The scope guard is correct and essential:
`Q0^h-lambda*P0^k=0`, whereas `W0=gamma*t^w` is nonzero. Thus this control
violates `W=Q^h-lambda*P^k`; it is not a candidate source pair. No coefficient
control is promoted to a full pair. The first missing bridge is the stated
deep-coefficient/power-cancellation identity together with the remaining
membership rows. No bad bridge occurs within the claims audited here.

**Disposition:** `INDEPENDENT-PASS-WITH-SCOPE` for the conditional fragment
characterization only. The `M=0` and `0<M<d, h,k>=3` full residual branches
remain open; there is no exclusion, contradiction, chart-admission result,
transfer, or unrestricted JC2 conclusion.
