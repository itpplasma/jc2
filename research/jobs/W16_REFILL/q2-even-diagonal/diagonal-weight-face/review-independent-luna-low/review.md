# Independent Luna Low audit

**Verdict: PASS WITH SCOPE.** The frozen coefficient-array argument is correct as stated. This audit does not promote the parent consumer.

## Frozen inputs

- Base commit: `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294` (the checked-out `HEAD`).
- Candidate: `result.md`, SHA-256 `3a1a349a922a4c54ab518b3e915d9bfbe8ae90a436e8d629b2cc57bb385e1cb8` (matches `freeze.json`).
- Reconstructed the tracked exact q=2 membership theorem at the base from `research/jobs/W16/q2-exact-all-rows-20260925/result.md`, especially its complete chart rows and equivalent weight-by-weight form.

## Audit

1. **Whole-weight root multiplicities and classification.** For fixed chart-row index `ell`, the contribution from weight `nu` is the coefficient of `w^(nu-2ell)`, equivalently the Taylor coefficient `[z^ell]C_(nu,F)(z-1)`. Distinct `nu` give distinct powers of `w`; thus row cancellation cannot mix weights. The exact row bounds give `(z+1)^m | C_nu` with `m=ceil(nu/2)` for `nu>0`. Since every exponent `j` in a weight satisfies `j ≡ nu (mod 2)`, the whole polynomial has parity `C_nu(-z)=(-1)^nu C_nu(z)`, including after any within-weight coefficient cancellation. Reflection transports the root multiplicity at `-1` to `+1`, so `(z^2-1)^m` divides the whole weight polynomial. Its degree is at most the source Y-degree `D`; therefore weights `nu>D` vanish. For even `D`, the `nu=D` face has divisor and degree both `D`, hence is exactly `c_D(z^2-1)^(D/2)`. Its top coefficient is the prescribed nonzero `[X^D Y^D]F`; no cancellation can alter that coefficient. For `nu=p-2r>0`, the residual factor after division has degree at most `2r` and is even. For `nu=p-(2r+1)>0`, it has degree at most `2r` and is odd. At `r=0` in the latter case it must vanish. Thus the adjacent-weight statements, including vanishing of weights `p-1,s-1`, follow without monomialwise assumptions.

2. **Face translation.** In the `nu=p` face, `j=2l` and `a=p/2+l`. The coefficient list of `(-1)^(p/2) a0 [X(1-XY^2)]^(p/2)` is exactly that of `a0(z^2-1)^(p/2)` under `z^j \leftrightarrow X^((p+j)/2)Y^j`. The coefficient at `j=p` is `a0 X^pY^p`, and at `j=p-2` it is `-(p/2)a0 X^(p-1)Y^(p-2)`. The same calculation applies to `Q`. Hence the prescribed leading coefficients and the claimed common polynomial `S=X(1-XY^2)` are correct. Powers of this common `S` have zero Poisson bracket.

3. **Jacobian rows.** Expanding `P_XQ_Y-P_YQ_X` gives the displayed top coefficient `s a'b-pab'`, the stated coefficient at `Y^(p+s-2)`, and
   `J2=(s-2)a'D+(s-1)A'B+s b C'-p aD'-(p-1)AB'-(p-2)Cb'`
   at `Y^(p+s-3)`. In the face truncations `A=B=0`, `C=-(p/2)a0X^(p-1)`, and `D=-(s/2)b0X^(s-1)`. Their four surviving terms sum to
   `(ps/2)a0b0X^(p+s-2)[-(s-2)-(p-1)+(p-2)+(s-1)]=0`.
   This agrees with `{P_face,Q_face}=0`; it does not imply the full lower-array J2 equation is automatic.

4. **Zero-J control and boundary.** With `rho=lambda X^d`, the specified leading coefficients are `a=a0X^p`, `b=b0X^s`; the two face polynomials have the prescribed top Y-terms, satisfy all membership rows (their only weight is the classified positive top weight), and have identically zero bracket. They fail `kappa != 0`, so this is only a face/J2 control. The result correctly leaves arbitrary lower arrays, the nonzero constant Jacobian condition, actual chart admission, and the original W16/JC2 claims unresolved. It retains the `Z=0` branch and the exceptional translated-power possibility `rho=c(X-xi)^d` identified by the prior first-subleading control. It also correctly keeps `C(w^2,Y)` proper in `C(w,Y)`.

No defect found in the audited claims. Scope remains conditional on the stated q=2, e=1, beta=w^2, even diagonal `R=d` setup and coefficient-array hypotheses; no full Keller pair or source realization is established.
