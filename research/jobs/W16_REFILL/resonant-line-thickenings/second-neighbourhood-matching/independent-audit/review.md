# Independent audit: affine weighted Wronskian obstruction

26 September 2026. Fresh hand reconstruction of the frozen `result.md` at
base `8d79d4c75b1371c08145689836c485408e20c8ab`. This review is scoped to
its same-source polynomial theorem, its full delta-one adapter, and the
simple-root application. It does not promote a parent status.

## Verdict

**PASS within the stated simple-root scope.** I find no invalid bridge in
the affine-slope theorem or in its transport from the complete finite
arrays. The argument uses the unchanged pair in `C[s,t]` and its exact
nonzero constant Jacobian. It does not settle repeated-root slopes, actual
chart admission, other source fields, or W16.

## Reconstructed source theorem

Assume `J(P,Q)=kappa != 0`, `h,k >= 2`, and
`K=k P_t Q-h P Q_t=A(s)t+B(s)`. At a proposed simple root `a` of `A`,
first suppose `B(a)=0`, and set `p=P(a,t), q=Q(a,t)`. Then
`k p' q-h p q'=0`. If both outputs are nonzero, `(p^k/q^h)'=0`; since
`gcd(h,k)=1`, factor valuations give `p=c R^h`, `q=e R^k`. A nonconstant
`R` has a complex root where both t-derivatives vanish, while constant
`R` makes them vanish everywhere. Either contradicts the restricted
Jacobian. If both outputs are zero the contradiction is immediate. If
only `p=0`, the restricted Jacobian gives `P_s(a,t)q'=kappa`; hence
`q'` and `P_s` are nonzero constants, `P_{st}=0`, and differentiating
`K` in `s` gives `K_s(a,t)=-h kappa`. This is constant, contradicting
`A'(a) != 0`. If only `q=0`, the same calculation gives
`K_s(a,t)=-k kappa`. Therefore `B(a) != 0`.

Define the polynomial derivation by pulling back the weighted Euler field:

```text
D = U d_s+V d_t,
U=(h P Q_t-k Q P_t)/kappa=-K/kappa,
V=(k Q P_s-h P Q_s)/kappa.
```

Direct expansion gives `D(P)=hP`, `D(Q)=kQ`, and
`U_s+V_t=H=h+k`. With `x=s-a`, write `U=F(x)t+G(x)`, so
`F(0)=0`, `F'(0)=f != 0`, `G(0)=g != 0`. Integrating the divergence
identity in `t` yields the exact expression

```text
D=(Ft+G)d_x+(-F'/2*t^2+(H-G')t+C(x))d_t.
```

For a polynomial eigenfunction `R` of positive t-degree `r`, its top
coefficient `c_r(x)` obeys `F c_r'-(r/2)F'c_r=0`. If
`c_r=x^u v`, `v(0)!=0`, the lowest x coefficient gives `u=r/2`.
Thus `r` is even and the monomial `x^(r/2)t^r` occurs. Under weight
`wt(x^i t^j)=j-i`, the top weight `M` satisfies `M>=r/2>0`.
The weight-raising part and weight-preserving part are

```text
Delta=(fxt+g)d_x-(f/2)t^2 d_t,
D0=(f2*x^2*t+g1*x)d_x+(-f2*x*t^2+(H-g1)t)d_t.
```

All omitted terms lower weight, including `C(x)d_t`. The explicit
coordinate `Z=xt^2+(2g/f)t` gives
`C[x,t,t^-1]=C[Z,t,t^-1]` and
`Delta=-(f/2)t^2*d_t` at fixed `Z`. Hence the kernel is `C[Z]` and the
highest component must be `R_M=c Z^M`. The next equation is
`Delta(R_(M-1))=(ell-D0)(cZ^M)`. Direct substitution gives a nonzero
`t^1` coefficient `c M H (2g/f) Z^(M-1)` on its right side. The `t^1`
coefficient of `Delta(L)` is zero for every Laurent polynomial `L` in
`C[Z,t,t^-1]`, since only its `t^0` term could contribute and
`Delta(t^0)=0`. Contradiction. A t-degree-zero eigenfunction is constant
because its t coefficient is `F R'=0`. Applying the lemma to nonconstant
`P` proves the theorem. The localization is injective and does not alter
the source pair.

## Complete-array adapter and endpoints

For the frozen resonant delta-one arrays, use `P=t^p A(s,1/t)` and
`Q=t^q B(s,1/t)`, with `p=dh`, `q=dk`, `kp=hq` and the complete finite
arrays retained through indices `p,q,w`. The differentiated full power
identity for `W=Q^h-lambda P^k` gives

```text
J(P,W)=h*kappa*Q^(h-1),
Q^(h-1) U = P W_t-k W P_t,  U=h P Q_t-k Q P_t.
```
The right side of the second identity has exact degree `p+w-1`, with
leading coefficient `(w-kp)*alpha*r^h*gamma != 0`; the multiplier has
degree `(h-1)q=p+w-2`. Degree additivity in `C[s][t]` therefore gives
`deg_t U=1`, including its constant coefficient. Direct differentiation
of `A,B` gives

```text
K=kP_tQ-hPQ_t=-t^(p+q-2) Omega(s,1/t),
Omega=k A_z B-h A B_z.
```
Thus `Omega=z^(D-1)(Xi0+Xi1*z)` is exactly equivalent to
`K=-Xi0(s)t-Xi1(s)`, with `D=p+q-2`; no top or bottom array entry is
removed. The frozen full-array identity has `Xi0=C0(s-a)`, `C0 != 0`,
so its coefficient of `t` has a simple root. This supplies all hypotheses
of the source theorem on the original pair. The membership equations are
not needed for this contradiction; retaining them as additional constraints
is harmless. No source-to-cover identification is used.

## Boundary and next falsifier

The proof needs a *simple* root: for multiplicity at least two,
`F'(0)=0` and the `t^(r+1)` valuation and weight-leading decomposition
used above no longer yield the same `Delta` and forbidden coefficient.
The next falsifier is therefore a full repeated-root affine-slope case on
the same polynomial source with `kappa != 0`: derive a new local leading
operator and test whether its polynomial eigenfunctions can be excluded,
while retaining the full adapter and actual degrees. A repeated root in an
ODE profile alone is not such a source pair. The audited result also does
not authorize repeating the already dominated simple-root prefix work.
