# Independent Luna review: Theorem C_cop and Theorem T consumer

- **Verdict:** `INDEPENDENT-PASS-WITH-SCOPE` for Theorem C_cop and its prime-
  `deg_u` corollary. Any plane Keller pair in the original polynomial ring
  `C[f,u]` satisfying the stated hypotheses is an automorphism, with the four
  polynomial inverse identities. This includes reduced mate degree `n=1` and
  requires no bound on the mate degree.
- **Theorem T:** The stated numerical implication passes conditionally in the
  exact bb2 chart with `p1=2`, given the cited pole-degree transfer and
  HEIT90-T223 as `QUOTED-CHECKED`. It is not a chart-free theorem. I did not
  review the broader planning/no-go claims in section 5.
- **First bad bridge:** None found in C_cop, including the prime-degree
  corollary. No hypothesis or step used a bound on `deg_u Q`.
- **Novelty:** Not assessed as established. The proof packet itself records the
  relevant Magnus/Nagata/Appelgate-Onishi comparisons as recalled rather than
  checked; this review validates the mathematics at its stated scope, not
  priority or literature novelty.

## Frozen input

- Review base: `dd735cccc59ad19b62ad58b725eefcf6deb04a75` (`origin/main` matched
  at review start; the shared checkout has unrelated concurrent edits).
- Proof: `proof.md`, SHA-256
  `4c860ea1de5d19a4d9f1e8fe14a43714ee6f58559eb6bb6af499abadcfa00365`.
- Opus review read: `review-opus/review.md`.
- Controls read: the independently reviewed degree-three theorem in
  `research/coord-20260922/bb6-r8c-cubic-fibre-qk/` and the original-plane
  three-dimensional control in `docs/control-normalization.md`.

## Reconstruction of the decisive proof

Write `P=A u^d+...` and let the current mate have top term `q(f)u^m`. The
coefficient of `u^(m+d-1)` in the constant Jacobian is
`m A' q-d A q'=0`, so `q^d/A^m` is a nonzero constant. If `d|m`, the quotient
is a constant multiple of `A^(m/d)` and subtracting that multiple of
`P^(m/d)` lowers the mate degree without changing the Jacobian. Degree zero
cannot occur for a mate: `J(P,q_0(f))=-P_u q_0'` is either zero or has positive
`u`-degree. Thus reduction ends at a nonzero mate `Q~` of degree `n>0` with
`d` not dividing `n`. At any root of `A`, the valuation identity implies
`(d/g)|ord(A)`, where `g=gcd(d,n)`. In the coprime case `A=a^d`.

The translation `v=au+B/(d a^(d-1))` depresses `P` and gives
`P=v^d+p_2v^(d-2)+...+p_d`, with coefficients in `C(f,1/a)`, and
`J_(f,v)(P,Q~)=k/a`. On the formal branch `P(v(tau))=tau^d`, one has
`dv/dP=(1/d)tau^(1-d)(1+O(tau^-2))`. Differentiating at fixed `tau` gives
`delta Q~=-(k/a)dv/dP`. Its powers have exponent at most `1-d`, so every
coefficient of `tau^m` for `m>=0` is killed by `d/df` and is a complex
constant. The Faber polynomials `Phi_m` are monic in `v` and satisfy
`Phi_m(v(tau))=tau^m+O(tau^-1)`. Subtracting the finite sum of their
nonnegative-power terms leaves a polynomial in `v` with only negative
`tau`-powers; a nonzero such polynomial has a nonnegative leading power.
Consequently `Q~` is a constant-coefficient Faber sum. This argument handles
every `d>=2`; in particular the derivative range does include all nonnegative
powers when `d=2`.

Suppose `a` has a root `f=r`. The Faber coefficient weights show that if all
the depressed coefficients are regular there, then `J(P,Q~)` is regular,
contrary to `k/a`. Otherwise let `mu>0` be the largest pole weight and take
the leading forms `x^(-d mu)g(W)` and `x^(-n mu)psi(W)`, `x=f-r`,
`W=x^mu v`. If their Jacobian vanished, then `psi^d=c g^n`. Since
`gcd(d,n)=1`, every root multiplicity of `g` would be divisible by `d`;
monicity and depressedness force `g=W^d`, contrary to the nonzero leading
depressed coefficient. Thus the leading Jacobian is nonzero. Matching it to
the leading term of `k/a` yields
`n g' psi-d g psi'=K`, with `K!=0`. At each root of `g`, this identity
forces both `g'` and `psi` to be nonzero.

Now use the original polynomial section `u=0`, so `v=b=B/(d a^(d-1))`.
Polynomiality of `P(f,0)` forces the pole order of `b` to be at most `mu`,
and its scaled leading value `b_0` (possibly zero) obeys `g(b_0)=0`. Every
term in the Faber expansion has weight at most `n mu`, so the leading term of
`Q~(f,0)` is `x^(-n mu)psi(b_0)`. This coefficient is nonzero by the root
identity, hence is a pole. But `Q~` itself is a polynomial in `(f,u)` after
subtracting `E(P)`, so its restriction to `u=0` must be polynomial. This
contradiction excludes every root of `a` and is the plane-specific step.

At `f=infinity`, the same leading-form divisibility argument prevents
cancellation of the leading Jacobian. If `mu=max_i(deg(p_i)/i)` is positive,
the leading Jacobian weight is `(d+n-1)mu-1`, which must be zero. Since
`mu>=1/d`, this forces `n=1` and `mu=1/d`. Thus all `p_i` for `i<d` are
constant and `p_d` has degree one. Hence `P=h(v)+lambda f`, `Q~=s v`, with
`lambda,s` nonzero. If `mu=0`, then `P=h(v)` and a nonzero constant Jacobian
is impossible because `P_v` has positive degree. Substituting
`v=(Q-E(P))/s` and solving linearly for `f`, then for `u`, gives polynomial
inverse coordinates. Their two coordinate identities give all four
composition identities.

## Prime-degree cases, applicability, and controls

For prime `d`, the reduction guarantees `d` does not divide the final `n`,
so `gcd(d,n)=1`. The proof then applies without restriction on the original
mate degree. If `deg_u Q` is prime instead, apply the same theorem to
`(Q,-P)`, whose Jacobian is again a nonzero constant. This is an exact
application to the original plane pair in `C[f,u]`; no chart or source change
is needed. The proof's section `u=0` and its one-variable Faber expansion are
essentially two-dimensional ingredients.

The reviewed cubic theorem is precisely the `d=3` specialization, and its
independent reconstruction confirms the same reduction, Faber expansion,
root-of-leading-coefficient contradiction, and no-mate-bound endpoint. The
original three-dimensional normalization control has a three-variable source,
two-dimensional fibres and no corresponding distinguished polynomial line
section. It therefore does not satisfy the one-variable argument's premises;
no dimension-free inference is made here.

As a bounded exact control, I ran
`review-opus/check_T_and_control.py` (0.4 seconds). It reproduces the
`C[f,1/f,u]` Keller control `P=f^6u^3+c/f`, `Q=s f^2u`, for which the weighted
root equations survive but `P(f,0)=c/f` is not polynomial. This isolates the
polynomial section hypothesis; the computation is a control, not proof.

For T, from `deg P=rG>=16r` and `deg P<=2+4d=2+4rg`, one gets
`G<=4g+2/r<=4g+1` and `g>=4` since `r>=2`; the last inequality follows
integrally from `16r<=2+4rg`. The reported `d=8` possibilities
`(g,r,G)=(4,2,16)` or `(4,2,17)` follow. These statements depend on the exact
chart and cited transfer; they do not imply global closure of composite
`u`-degrees.
