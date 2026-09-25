# Hostile algebra check: W16 equality strictness

Disposition: **PASS of checked algebra; no symbolic counterexample found.**
This is not the independent full proof review and does not promote the
candidate. Scope is only the Wronskian factorization, differential identity,
and the four specialized-fibre computations in the frozen candidate.

## Frozen inputs and replay

- Base: `d8e6952f4591741faedeaf6854de2a6246be9545` (present and ancestor of
  the checkout used for this check).
- Starting proof blob at that base:
  `1efa8eebb76e13f70202718f4111aed3d9a49a1c`, matching the freeze.
- Candidate SHA-256:
  `bc684b0404a95068a39320fdd4724ab635b2dbd1173ad7e97c2109c583c54382`,
  matching the freeze.
- Checker SHA-256:
  `ba4e35ecae1de8e573ddb77b6961f60a674593997ece4f565475942dee0edf2d`,
  matching the freeze.
- Replayed `check_candidate.py`: **48 exact algebra/control checks passed**.

## Independent identity checks

Under the candidate's assumptions, `a0=alpha*r^h` and `b0=beta*r^k` are
nonzero in `C(s)`, so `A` and `B` are units in `C(s)[[z]]`. From
`B^h-lambda*A^k=z^N G`, the unit
`X=B^h/(lambda*A^k)` has `X-1` of exact order `N`, with leading coefficient
`gamma/(lambda*a0^k)`. In characteristic zero,
`ord_z((log X)_z)=N-1`. Directly,

```
D/(AB) = k*A_z/A - h*B_z/B = -(log X)_z.
```

Thus `D` has exact order `N-1`. Its degree is at most `p+q-1=N`; the only
possible `z^N` coefficient is `(kp-hq)*[z^p]A*[z^q]B=0`, since `p=dh` and
`q=dk`. Hence `D=Delta*z^(N-1)` exactly, with
`Delta=-N*a0*gamma/b0^(h-1)` in `C(s)`. Since `Delta` is also a coefficient
of the polynomial `D`, it lies in `C[s]`; it is nonzero. This checks both
degree loss and the sign/scalar in (1), without dividing by a factor of `r`
in `C[s]`.

Comparing the leading coefficient of `J(P,W)=h*kappa*Q^(h-1)` gives
`w*r'*gamma-d*r*gamma'=(kappa*beta^(h-1)/alpha)*r^(L+1)`. Substitution of
`gamma=-(beta^(h-1)/(N*alpha))*Delta*r^L` and `w-dL=1` yields exactly
`d*r*Delta'-r'*Delta=N*kappa*r`. No division by `r` or `Delta` is needed in
this final polynomial identity. If `Delta` were a nonzero constant, its
left side would be `-Delta*r'`; degree comparison (including constant `r`)
contradicts the nonzero multiple `N*kappa*r`. Therefore a root `s0` exists
over `C`.

At this root, the specialization cases check as follows.

1. **Both `A0,B0` nonzero.** The specialized Wronskian equation implies
   `(A0^k/B0^h)'=0` in `C(z)`. UFD valuations and `gcd(h,k)=1` give
   `A0=a R^h`, `B0=b R^k`; degree bounds give `deg R<=d`. A nonzero root of
   `R` makes `A0,B0,A0',B0'` vanish, so the exact-J expression `E(s0,z)` is
   zero there, contradicting `E=kappa*z^N`. If all roots of `R` are zero,
   `R=c*z^m` (including `m=0`); then both specialized outputs are constants
   or powers of `t` of degrees at least two. In either case both `t`
   derivatives vanish at `t=0`, contradicting `J=kappa`.
2. **Both `A0,B0` identically zero.** Both specialized outputs vanish
   identically, so their `t` derivatives vanish and `J(s0,t)=0`.
3. **`A0=0`, `B0!=0`.** Exact Jacobian gives
   `P_s(s0,t)=K/c` and `Q(s0,t)=ct+e` with `c!=0`, `K=kappa`. Thus
   `A_s=(K/c)z^p`, `B0=z^(q-1)(c+ez)`. Differentiating the full Wronskian
   identity, retaining both surviving terms,

   ```
   D_s = k*A_zs*B0 - h*As*B0_z
       = K*(kp-h(q-1))*z^(N-1) + K*(kp-hq)*(e/c)*z^N
       = h*K*z^(N-1).
   ```

   So `Delta'(s0)=h*K`. Since `r(s0)=0`, if its multiplicity is `m>=1`,
   the lowest coefficient of the polynomial differential identity requires
   `(d-m)h=N`. But `N-h(d-m)=dk+hm-1>0`.
4. **`B0=0`, `A0!=0`.** Here `P(s0,t)=ct+e`, `Q_s(s0,t)=-K/c`; hence
   `A0=z^(p-1)(c+ez)`, `B_s=-(K/c)z^q`. Differentiating gives

   ```
   D_s = k*A0_z*Bs - h*A0*Bz_s
       = K*(hq-k(p-1))*z^(N-1) + K*(hq-kp)*(e/c)*z^N
       = k*K*z^(N-1).
   ```

   Thus `Delta'(s0)=k*K`; the lowest coefficient would require
   `(d-m)k=N`, contradicted by `N-k(d-m)=dh+km-1>0`.

These computations cover constant `r`, roots of `r` of arbitrary
multiplicity, and specializations where either or both coefficient
polynomials vanish identically. They use `kappa!=0`, `alpha,beta!=0`,
`r!=0`, exact degrees `p=dh,q=dk`, `h,k>=2`, `gcd(h,k)=1`, and the asserted
exact equality degree `deg_t(W)=dL+1`. Dropping these hypotheses is not
checked here. In particular the UFD power conclusion uses coprimality, and
the contradiction at `R`'s nonzero roots uses both exponents at least two.

## Boundary

No first algebraic failure was found. This check establishes neither the
candidate's separate degree-floor input nor chart admission, membership in
the two-chart ring, strict-degree cases, or source coverage. The full
scope-matched independent proof review remains necessary.
