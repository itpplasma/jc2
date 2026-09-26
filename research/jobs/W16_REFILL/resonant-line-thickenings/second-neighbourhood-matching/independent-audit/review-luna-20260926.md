# Independent same-source audit: affine weighted Wronskian

26 September 2026. Audited the frozen all-degree localization proof, its adapter
to the complete delta-one arrays, and both repeated-root fiber branches. This
is an independent reconstruction at base
`9666eb140230b154f3437f1f521cd888a997f8de`; it does not promote any parent.

## Disposition

**Simple-root source theorem and selected complete-array adapter: PASS.** The
contradiction is genuinely all-degree and uses the same `P,Q` with
`J(P,Q)=kappa != 0`. It includes the complete source degrees and array
endpoints. It excludes the stated simple-root delta-one profile, resonant
restriction included. **Repeated-root branch: NARROWED, not excluded.** In
particular, simple-root PASS does not settle repeated roots, chart admission,
other profiles, q>1 source/cover transfer, or W16 integrality.

## Reconstruction of the all-degree theorem

Assume `K=k P_t Q-h P Q_t=A(s)t+B(s)`, `h,k>=2` coprime, and the same
polynomial pair has constant Jacobian `kappa != 0`. At a simple root `a` of
`A`, the fiber equation if `B(a)=0` is
`k p' q-h p q'=0`, for `p=P(a,t), q=Q(a,t)`. If both are nonzero, valuation
factorization gives `p=c R^h, q=e R^k`; a root of nonconstant `R`, or the
constant case, makes both t-derivatives vanish somewhere/everywhere and
contradicts the restricted Jacobian. Both zero is impossible as well. If only
`p=0`, then `P_s(a,t)q'=kappa`, so both factors are nonzero constants and
`K_s(a,t)=-h*kappa`; if only `q=0`, the corresponding value is
`-k*kappa`. Either makes `A'(a)=0`, contrary to simplicity. Thus `B(a)!=0`.

Pull back the weighted Euler derivation on the target through this unchanged
pair. Its coefficients satisfy

```text
U=-K/kappa,  D(P)=hP,  D(Q)=kQ,  U_s+V_t=H=h+k != 0.
```

Writing `x=s-a`, `U=F(x)t+G(x)`, gives `F(0)=0`, `F'(0)=f!=0`, and
`G(0)=g!=0`. Integration of the exact divergence gives

```text
D=(Ft+G) d_x+(-F'/2*t^2+(H-G')t+C(x)) d_t.
```

For a polynomial eigenfunction of positive t-degree `r`, the top row is
`F c_r'-(r/2)F'c_r=0`, hence `c_r` is a scalar multiple of `F^(r/2)` and
`r` is even. With weight `wt(x)=-1, wt(t)=1`, its top weight `M` is positive.
The weight-raising part is
`delta=(fxt+g)d_x-(f/2)t^2 d_t`; the weight-preserving part is
`D0=(f2*x^2*t+g1*x)d_x+(-f2*x*t^2+(H-g1)t)d_t`.
Set `Z=xt^2+(2g/f)t`. In the injective localization
`C[x,t,t^-1]=C[Z,t,t^-1]`, `delta=-(f/2)t^2 partial_t|_Z`, so its polynomial
kernel is `C[Z]` and the top component must be `c Z^M`. The next weight row
requires `delta(R_(M-1))=(ell-D0)(cZ^M)`. Direct differentiation gives the
right-hand side a `t^1` coefficient
`c M H (2g/f) Z^(M-1)`, nonzero. Every `delta(L)` has zero `t^1`
coefficient: only the `t^0` Laurent term could contribute and `delta` kills
it. Contradiction. For t-degree zero the eigen-equation has t coefficient
`F R'=0`, so the polynomial is constant. Since the actual `P` is
nonconstant by `kappa!=0`, `D(P)=hP` contradicts the lemma. Localization is
only an injective calculation on the same source polynomial; it changes no
field or pair.

## Complete-array adapter and endpoints

For the dispatched strict delta-one profile retain the actual finite arrays
`P=t^p A(s,1/t)`, `Q=t^q B(s,1/t)`, and
`W=Q^h-lambda P^k=t^w G(s,1/t)`, with
`p=dh`, `q=dk`, `w=d(hk-h-k)+2`, and `D=p+q-2`. The leading coefficients
`A_0=alpha*r^h`, `B_0=beta*r^k`, `G_0!=0` certify the actual degrees
`p,q,w`; no degree is inferred from a truncated array. The relation
`J(P,W)=h*kappa*Q^(h-1)` gives

```text
Q^(h-1) U = P W_t-k W P_t,    U=h P Q_t-k Q P_t=-K.
```

The right side has degree `p+w-1` with leading coefficient
`(w-kp)*P_p*G_0=-D*P_p*G_0 != 0`, where `P_p=alpha*r^h` and `G_0`
is the actual nonzero leading coefficient of `W`, while
`deg_t Q^(h-1)=(h-1)q` and `p+w-1=(h-1)q+1`. Hence `deg_t U=1`
on the actual source. Independently, differentiating the complete arrays gives

```text
Omega=k A_z B-h A B_z,
K=-t^(p+q-2) Omega(s,1/t).
```

The full factorization `Omega=z^(D-1)(Xi0+Xi1*z)` therefore gives exactly
`K=-Xi0(s)t-Xi1(s)`, retaining the constant and linear t terms. Here
`Xi0=C0(s-a)`, `C0!=0`, so the slope has a simple root. This uses the
low-index endpoint `A_0,B_0,G_0`, the actual high endpoints through indices
`p,q,w` (including the nonzero leading coefficients), and the exact zero
padding/full coefficient identities; no endpoint is dropped. The literal
membership rows and all power/Jacobian rows concern those same arrays. They
are additional constraints and are not replaced by free transverse germs.
The contradiction needs only their exact same-source consequences above.

The hostile check is the already recorded independent-germ prefix: its line
weighted Wronskian is nonconstant, so it fails the exact affine adapter even
though some local Jacobian rows pass. A constant line Wronskian control shows
why the actual global affine identity and polynomial termination matter.
This does not invalidate that prefix's scoped calculations.

## Repeated-root branches on the same pair

Let `ord_a A=m>=2`, `x=s-a`, and continue to assume the exact affine identity
and `kappa!=0`. For the pullback operator, `F=-A(a+x)/kappa` has order `m`.

If `B(a)=0`, the exact fiber equation forces exactly one restriction to
vanish. In the case `P(a,t)=0`, `Q(a,t)=d t+e` with `d!=0` and
`P_s(a,t)=kappa/d`; in the swapped case, `Q(a,t)=0`, `P(a,t)=c t+e`,
`Q_s(a,t)=-kappa/c`. These are consequences of the same pair's Jacobian,
not chosen germs. Differentiating the same `K` gives respectively
`K_s(a,t)=-h*kappa` or `-k*kappa`, so `B'(a)` has exactly that value.
The derivation has an invariant fiber: in the first case
`U(a,t)=0`, `U_s(a,t)=h`, `V(a,t)=k(t+e/d)`; in the second these are
`U_s=k`, `V=h(t+e/c)`. This is compatible with a multiple slope root and
does not contradict it. In the complete arrays, `P(a,t)=0` forces every
coefficient of that restriction to vanish; also
`W(a,t)=Q(a,t)^h` (or `-lambda P(a,t)^k`) has degree `h` (or `k`), imposing
the corresponding endpoint vanishings on the actual `G_j(a)`. The current
full-array record does not derive a contradiction from those rows and all
membership conditions. Since the source ring contains `C[t]`, the fiber
values alone do not violate literal membership.

If `B(a)!=0`, then `G(0)=-B(a)/kappa!=0`; the fiber is not invariant.
For an actual polynomial eigenfunction of positive t-degree `r`, the top row
still gives `c_r=const*F^(r/2)`. This forces `r` even, but for even `r` the
vanishing order `mr/2` is polynomial and admissible. Both actual outputs
must meet their own such leading condition and the exact same-pair lower
rows/Jacobian, but this condition alone excludes neither. This is exactly
where the simple-root weight argument stops: `F'(0)=0`, so its linear
weight-raising operator and forbidden Laurent coefficient do not follow.

The first hostile case to any attempted repeated-root exclusion is therefore
the exact `B(a)=0` fiber: a proof must eliminate the forced
zero/affine restriction and invariant-fiber operator on the actual full
arrays, rather than reuse the simple-root step `B(a)!=0`. The next
same-source discriminator is to insert each forced fiber form into every
coefficient of `B^h-lambda A^k=z^D G`, every Jacobian row, and every literal
membership row, retaining indices `0..p`, `0..q`, `0..w` and all actual
missing-prime/source markings. In the `B(a)!=0` branch, couple both actual
even-leading eigenfunctions to those same full rows and the constant
Jacobian. No new finite-prefix calculation is needed or claimed.

The W16_INTEGRALITY edge remains: this work is a conditional source-pair
exclusion for the selected simple-root profile. It neither proves that a
chart is admitted (selected-chart admission is separate) nor produces
literal-ring integrality for all actually admitted charts. Repeated roots,
other profiles, universal q>1 source fields, and the W16 consumer remain
open.

## Frozen inputs

Base commit: `9666eb140230b154f3437f1f521cd888a997f8de`.
The exact input file SHA-256 values are recorded in the adjacent
`freeze-luna-20260926.json`. The prior candidate's own frozen base is
`8d79d4c75b1371c08145689836c485408e20c8ab`; its reviewed result and inputs
were byte-identical in this refreshed checkout where hashes were compared.
