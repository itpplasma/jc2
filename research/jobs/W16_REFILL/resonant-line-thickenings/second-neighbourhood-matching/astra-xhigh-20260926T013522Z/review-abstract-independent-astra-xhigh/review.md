# Independent audit of the two frozen algebraic theorems

26 September 2026. User-requested Astra xhigh audit; no subagents, author
edits, commits, pushes, or state promotion. The two verdicts concern distinct
theorems. Neither verdict closes W16 or JC2, or supplies source admission.

The review inputs are the two immutable files in
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-1/review-abstract/`.
Both hashes match its `freeze.json`, whose SHA-256 is
`f001fd0a8b6b38492a793f30801e5b690e7132dc642c3247139186ebe3954e7f`.
The frozen base is `8d79d4c75b1371c08145689836c485408e20c8ab`.
The original candidate patches also match their author freezes. Exact input
hashes, read scopes, independent computation, and output digest are retained
in `provenance.json`. No other reviewer's proof or verdict is used as evidence.

## Scope 1: simple root of the affine Wronskian slope

**VERDICT: PASS.**

**REVIEWED SCOPE:** Over `C`, let `J(P,Q)=kappa!=0`, with polynomial `P,Q`
in the same `C[s,t]`, and coprime integers `h,k>=2`. If
`K=k*P_t*Q-h*P*Q_t=A(s)*t+B(s)`, then the slope `A` has no simple root.
Here “leading coefficient” means the coefficient of `t`; if `A=0`, this
does not assert anything about roots of the actual degree-zero coefficient.
The stated simple-root delta-one application also passes, by the complete
adapter reconstructed below.

**FIRST BAD BRIDGE:** none within this scope.

**EVIDENCE — specialized fibre, including the zero-output alternatives.**
Suppose `A(a)=0`, `A'(a)!=0`, and first suppose `B(a)=0`. Put
`p=P(a,t)`, `q=Q(a,t)`. Then `k*p'*q-h*p*q'=0`.
If both are nonzero, differentiation in `C(t)` gives
`(p^k/q^h)'=0`, so this ratio is a nonzero scalar. At each irreducible
factor its exponents obey `k*ord(p)=h*ord(q)`. Coprimality gives
`p=c*R^h`, `q=e*R^k`, for one polynomial `R` and nonzero scalars.
If `R` is constant, both derivatives vanish everywhere. Otherwise a root
of `R` exists over `C`, and both derivatives vanish there since `h,k>=2`.
Either event contradicts the specialized nonzero Jacobian. The case
`p=q=0` similarly has both derivatives identically zero.

If `p=0` and `q!=0`, the full Jacobian on this fibre reads
`P_s(a,t)*q'(t)=kappa`. The units of `C[t]` are nonzero scalars, so
`q'=c!=0`, `P_s=kappa/c`, and `P_st=0` on the fibre. Differentiating the
full `K`, not just its specialization, gives `K_s(a,t)=-h*kappa`.
Thus `A'(a)=0`, a contradiction. If `q=0`, the equation
`-p'*Q_s=kappa` instead gives `K_s(a,t)=-k*kappa`, with the same
contradiction. All alternatives have been covered; consequently `B(a)!=0`.

**EVIDENCE — pullback and finite leading-weight calculation.**
With `x=s-a`, define the normalized polynomial derivation

```text
D = U*d_x+V*d_t,
U=(h*P*Q_t-k*Q*P_t)/kappa=-K/kappa,
V=(k*Q*P_s-h*P*Q_s)/kappa.
```

Direct cancellation gives `D(P)=hP`, `D(Q)=kQ`, and
`U_x+V_t=h+k=H`. No inverse of the Keller map is assumed; only its
scalar determinant is inverted. Write `U=F(x)t+G(x)`, with
`F(0)=0`, `F'(0)=f!=0`, `G(0)=g!=0`. Polynomial integration of the
divergence identity gives exactly

```text
D=(F*t+G)*d_x+(-F'/2*t^2+(H-G')*t+C(x))*d_t.
```

For any hypothetical nonconstant polynomial eigenfunction `D(R)=ell R`,
degree zero in `t` would imply `F R'=0`, hence a constant. If its degree
is `r>0`, with leading coefficient `c_r(x)`, the coefficient at `t^(r+1)`
is `F c_r'-(r/2)F'c_r=0`. Put `c_r=x^u v(x)`, `v(0)!=0`.
The coefficient of `x^u` is `f*v(0)*(u-r/2)`, so `u=r/2`.
In particular `r` is even, and the monomial `x^(r/2)t^r` occurs.

Assign weight `j-i` to `x^i t^j`. The finite polynomial has a largest
weight `M>=r/2>0`. If `F=fx+f2*x^2+...`, `G=g+g1*x+...`, the
weight-raising and weight-preserving parts of `D` are exactly

```text
delta=(f*x*t+g)*d_x-(f/2)*t^2*d_t,
D0=(f2*x^2*t+g1*x)*d_x+(-f2*x*t^2+(H-g1)*t)*d_t.
```

All other terms have strictly negative weight change: the higher terms
of `F,G` have the stated lower weights, and every `C(x)*d_t` term lowers
weight. Thus the highest equation is `delta(R_M)=0`; the next is
`delta(R_(M-1))=(ell-D0)R_M`, even if `R_(M-1)=0`.

**EVIDENCE — localization kernel and the absent image coefficient.**
Set `rho=2g/f` and `Z=x*t^2+rho*t`. Then `delta(Z)=0`, and the explicit
inverse `x=(Z-rho*t)/t^2` proves an isomorphism

```text
C[x,t,t^-1]=C[Z,t,t^-1],    delta=-(f/2)*t^2*d_t at fixed Z.
```

This is an injective localization of the same identity. A Laurent
polynomial has a finite, unique expansion in `t` over `C[Z]`; its derivative
vanishes exactly when it is in `C[Z]`. Hence the localization kernel, and
also the kernel on `C[x,t]`, is `C[Z]`. Since `Z` is homogeneous of weight
one, `R_M=c*Z^M` for a nonzero scalar `c`.

Recomputing the weight-zero action gives

```text
D0(Z)=(2H-g1+f2*rho)Z-H*rho*t-f2*Z^2/t,
(ell-D0)(c Z^M)
 =c*(ell-M*(2H-g1+f2*rho))*Z^M
  +c*M*H*rho*Z^(M-1)*t+c*M*f2*Z^(M+1)/t.
```

For `L=sum_j L_j(Z)t^j`, the `t^1` coefficient of
`delta(L)=-(f/2)sum_j j L_j(Z)t^(j+1)` is zero: its only possible index
is `j=0`. The displayed right side instead has coefficient
`c*M*H*rho*Z^(M-1)!=0`. This contradicts the next-weight equation.
It proves the eigenfunction lemma for every scalar `ell`, in every finite
polynomial degree. Applying it to `P`, which is nonconstant because
`J(P,Q)!=0`, proves the theorem.

**REPLACEMENT ARGUMENT:** none needed; the details above reconstruct the
candidate's implications, without adding hypotheses.

**CONDITIONAL SUFFIX THAT SURVIVES:** the full simple-root profile is
excluded whenever the same polynomial pair satisfies the delta-one adapter
below. A finite prefix or a formal series without a largest weight is outside
the argument. The computation does not remove an omitted source fibre.

**UNNECESSARY DEPENDENCIES:** chart membership, degree cutoffs, line
injectivity, resonance constants, and earlier prefix obstructions. In the
abstract statement, coprimality can be weakened to positive integer weights
with neither dividing the other: the reduced power exponents are then both
at least two. The stated coprime version needs no such extension.

**NON-CLAIMS / REOPENING CONDITION:** repeated-root slopes and source
admission are not settled. Reopen a transfer only with an actual same-source
full affine identity and a simple slope root; a profile name or a solved
first-correction ODE alone is not that input.

## Scope 2: nonzero constant Wronskian slope

**VERDICT: PASS.**

**REVIEWED SCOPE:** For the same polynomial Keller hypotheses and coprime
`h,k>=2`, if `U=h*P*Q_t-k*Q*P_t=a*t+b(s)` with `a in C*`, then both
`t`-degrees are at most one. Consequently the frozen constant-leading-term
delta-one claim, with `p=dh`, `q=dk`, `d>=3` and exact residual degree
`w=d(hk-h-k)+2`, is impossible. The source-to-unit-slope step is proved below.

**FIRST BAD BRIDGE:** none within this scope.

**EVIDENCE — polynomial coordinate change.**
Set `V=h*P*Q_s-k*Q*P_s`, `tau=(h+k)kappa`, `mu=hk*kappa^2`.
Direct differentiation gives `U_s-V_t=tau`. Since the slope `a` is a
constant, `V=(b'-tau)t+c(s)`. The derivation `X=U*d_s-V*d_t`
satisfies `X(P)=h*kappa*P` and `X(Q)=k*kappa*Q`.

The map `(s,t)->(s,v)`, `v=a*t+b(s)`, has polynomial inverse
`t=(v-b(s))/a`. It changes the source Jacobian of the reexpressed pair
to `kappa/a`, a nonzero scalar. Computing the action on the coordinates,
rather than assuming a normal form, gives

```text
X(s)=v,
X(v)=b'*U-a*V=tau*v+f(s),
f=b*b'-tau*b-a*c.
```

Thus this is exactly `X=v*d_s+(tau*v+f(s))*d_v` on the same polynomial
source. The actual bottom coefficient `c(s)` remains in the formula.

**EVIDENCE — every equilibrium and polynomial divisibility.**
If `f(r)=0`, then `X(r,0)=0`. The two nonzero eigenvalues in the
eigenfunction equations imply `Pbar(r,0)=Qbar(r,0)=0`. Differentiating
the equations at that point cancels all terms containing `X(r,0)` and gives

```text
M DX = diag(h*kappa,k*kappa) M,
DX = [[0,1],[f'(r),tau]],    det(M)=kappa/a != 0.
```

Therefore `DX` is similar to the displayed diagonal matrix and
`-f'(r)=mu`. This applies to every root, not merely to a selected
equilibrium, and uses no surjectivity of `(P,Q)`.

If `f` is nonconstant, all its roots over `C` are simple because
`f'(r)=-mu!=0`. Each root vanishes in `f'+mu`, so the squarefree
polynomial `f` divides `f'+mu`. The latter has smaller degree unless it
vanishes identically. Thus `f'=-mu` and `f=-mu*(s-r)`.

**EVIDENCE — constant potential, including the zero potential.**
If `f=c0`, put `w0=v+c0/tau`, `y=s-w0/tau`. Both changes are affine
automorphisms since `tau!=0`, and
`X=tau*w0*d_w0-(c0/tau)*d_y`. For a polynomial eigenfunction of
eigenvalue `h*kappa`, expansion as `sum_j F_j(y) w0^j` gives

```text
-(c0/tau) F_j'+(j*tau-h*kappa) F_j=0.
```

The scalar `j*tau-h*kappa=kappa*(j(h+k)-h)` is nonzero for every
integer `j>=0`. A nonzero polynomial `F_j` has a highest `y` term which
its derivative cannot cancel in this equation. This also applies when
`c0=0`. Thus there is no nonzero polynomial eigenfunction of the required
eigenvalue, contradicting `Pbar`. The case `c0!=0` has no equilibria;
the proof handles it independently. For `c0=0` there is a line of
equilibria, and the same coefficient argument remains valid.

**EVIDENCE — linear spectrum arithmetic.**
For `f=-mu*(s-r)`, put `u=s-r`. Explicit eigen-coordinates are

```text
x=v-k*kappa*u,    y=v-h*kappa*u,
X(x)=h*kappa*x,   X(y)=k*kappa*y.
```

Their determinant is `(h-k)kappa!=0`. A polynomial monomial `x^i y^j`
has eigenvalue `kappa*(hi+kj)`. The equation `hi+kj=h` allows only
`(i,j)=(1,0)`: if `i=0`, it would require `k|h`; if `i>=1`, positivity
leaves only `i=1,j=0`. Likewise `hi+kj=k` allows only `(0,1)`.
The hypotheses exclude both divisibilities. Hence
`Pbar=c1*x`, `Qbar=c2*y`, with nonzero constants by the Jacobian condition.

Returning to `v=a*t+b(s)` proves both degrees are at most one, in fact
exactly one. The argument also exhibits an automorphism: the pair is an
invertible linear change after the polynomial triangular coordinate change.
Explicitly `c1*c2*a*(h-k)=1`, consistently with its original Jacobian.
No inverse-map theorem is imported.

**REPLACEMENT ARGUMENT:** none needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** the constant-profile nonexistence
claim follows once its full source-to-unit-slope calculation holds. Quartic
and sextic repeated-root slopes do not become units under this argument.

**UNNECESSARY DEPENDENCIES:** chart membership, R/J/H prefix calculations,
source degree filters, and any assumption that the Keller map has a zero.
Coprimality is stronger than needed for the spectral arithmetic: positive
integer weights with neither dividing the other suffice. The abstract
theorem itself needs no `d`; the degree hypothesis is used only in its
application to contradict the degree-one conclusion.

**NON-CLAIMS / REOPENING CONDITION:** if `a=a(s)` is nonconstant, the
inverse `(v-b)/a` is only rational and omits its zero fibres. The proof cannot
be transferred across those fibres without a new global argument. Constant
nonzero slope alone, without the constant nonzero Jacobian, is insufficient.

## Both source adapters, reconstructed from the full pair

These are conditional implications on the original `C[s,t]` pair, not
assertions that an arbitrary Keller source enters the selected chart.
Use `p=dh`, `q=dk`, `L=hk-h-k`, `w=dL+2`,
`D=kp-w=p+q-2>0`, and the exact polynomial
`W=Q^h-lambda*P^k` of degree `w`. Write

```text
lc_t(P)=alpha*r^h, lc_t(Q)=beta*r^k, lc_t(W)=gamma,
alpha,beta in C*, r,gamma in C[s] nonzero,
lambda=beta^h/alpha^k.
```

Differentiating the full power identity gives, without any row cutoff,

```text
J(P,W)=h*kappa*Q^(h-1),
Q^(h-1)*U=P*W_t-k*W*P_t,
U=h*P*Q_t-k*Q*P_t=-K.
```

The right side of the second identity has exact `t`-degree `p+w-1`:
its leading coefficient is `(w-kp)*alpha*r^h*gamma`, which is nonzero.
The multiplier on its left has degree `(h-1)q=p+w-2`. Additivity of
degree in the integral domain `C[s][t]` proves `deg_t(U)=1` and

```text
U=a(s)*t+b(s),
a(s)=-D*alpha*gamma/(beta^(h-1)*r^L).
```

This computation may compare leading coefficients in `C(s)`, but `U`
already belongs to `C[s,t]`; no assertion divides by `Q` or `r` on a
special fibre. It gives the entire affine identity, including its constant
term and all polynomial endpoints, not only an asymptotic expansion.

The coefficient at `t^(p+w-1)` in the first identity is zero because its
right side has degree `p+w-2`. It is
`w*(alpha*r^h)'*gamma-p*alpha*r^h*gamma'`, giving

```text
w*r'*gamma-d*r*gamma'=0.
```

Consequently `gamma^d/r^w` is a nonzero scalar. If `r` has roots `a_i`
with multiplicities `m_i`, `gamma` has exactly those roots, of
multiplicities `m_i*w/d=m_i*L+2m_i/d`. Their integrality implies
`nu_i=2m_i/d` is a positive integer. Therefore, up to a nonzero scalar,

```text
gamma=c0*r^L*S_ode,
S_ode=product_i (s-a_i)^nu_i,
a(s)=-D*alpha*c0/beta^(h-1) * S_ode(s).
```

For constant `r`, the differential identity says `gamma'=0`; the empty
root product is a nonzero constant. If the selected carrier supplies
`deg(r)<=3d`, then `deg(S_ode)<=6`. This proves the relation between the
actual slope and the ODE root polynomial, rather than inferring it from
any profile's name.

The frozen simple-root statement uses `P=t^p A(s,1/t)` and
`Q=t^q B(s,1/t)`. With `z=1/t`, direct differentiation gives exactly

```text
Omega=k*A_z*B-h*A*B_z,
K=t^(p+q-1)*(kp-hq)*A*B-t^(p+q-2)*Omega(s,1/t)
 =-t^D*Omega(s,1/t).
```

Since `U=-K=a(s)t+b(s)`, this is equivalent to
`Omega=z^(D-1)*(a(s)+b(s)z)`. Thus `Xi0=a(s)`, `Xi1=b(s)`, and
the sign in the frozen transport `K=-Xi0*t-Xi1` is correct. Conversely,
the displayed `Omega` identity immediately gives the full affine identity
by the same substitution. These are identities on finite arrays and then
in an injective Laurent localization; equality extends to the polynomial
ring. Neither source endpoint is dropped.

For the frozen simple-root capsule, `r` is a scalar multiple of
`(s-a)^(d/2)`, so `S_ode` and `Xi0` each have exactly a simple root at
the marked `a`. This verifies its claimed `Xi0=C0*(s-a)`, `C0!=0`,
and the simple-root theorem applies to the unchanged pair.

For the frozen constant-profile claim, both leading coefficients are
already constants. The top coefficient of `J(P,W)` is specifically
`-p*alpha*gamma'`, so `gamma in C*`. The formula for the slope becomes
`a=-D*alpha*gamma/beta^(h-1) in C*`, exactly as claimed. This separately
establishes every hypothesis needed for the polynomial change in Scope 2.
The conclusion `deg_t(P),deg_t(Q)<=1` contradicts `p=dh,q=dk`, `d>=3`.

### Exact delta-one profile transfer

The criterion is a simple zero of `S_ode`, equivalently a root of `r`
of multiplicity exactly `d/2`. It applies to every full pair meeting the
preceding identities, regardless of resonance constants. For a simple root,
`d` is necessarily even. No new lower bound on `d` is introduced by the
abstract proof; any separate source filters retain their original scope.

Among the displayed degree-at-most-six rational ODE survivor shapes, the
simple-root transfers are exactly the following, with `c!=0` and the
stated roots distinct:

| Actual `S_ode` | Simple roots used | Verdict for the full delta-one pair |
|---|---|---|
| `c*(s-a)` | `a` | excluded by Scope 1 |
| `c*(s-a)^3*(s-b)`, `a!=b` | `b` | excluded by Scope 1 |
| `c*(s-a)^5*(s-b)`, `a!=b` | `b` | excluded by Scope 1 |
| `c*(s-a)^4*((s-a)^2-b^2)`, `b!=0` | `a-b`, `a+b` | excluded by Scope 1 |
| `c` | none; slope is a unit | high-degree profile excluded by Scope 2 |

The fourth shape is the ODE-compatible quartic root with two symmetric
simple roots. Scope 1 itself needs no symmetry: any actual slope with any
simple root is excluded. Coalescing the displayed roots changes their
multiplicities and invalidates the indicated simple-root premise.

The remaining listed shapes `c*(s-a)^n`, `n=3,4,5,6`, and
`c*(s-a)^3*(s-b)^3` have no simple roots and nonunit slopes. Neither
theorem excludes them. In particular, a quintic root alone is different
from a quintic root plus a distinct simple root. The table is an application
to the explicit survivor shapes, not a new proof of their exhaustive ODE
classification. The algebraic transfer criterion applies independently of
that classification's completeness.

An ODE solution or finite R/J/H prefix is not a full pair. The implication
proved here is that a proposed complete pair with one of these slope
profiles cannot exist. Literal membership in
`I=C[t,st,s^2t,s+s^3t]` can be retained because impossibility is proved in
the larger original polynomial ring. This supplies no admission map for an
arbitrary source, no `q_chart>1` field identification, no `delta>=2`
affine-slope statement, and no literal-ring integrality or JC2 conclusion.

## Independent exact checks and limits

I read the two author verifiers but did not use their reported successes
as an oracle. A separate exact SymPy computation, retained verbatim with
its hash in `provenance.json`, passed. It checked the localization and
`D0(Z)` identities, the absent Laurent coefficient at named degrees, the
polynomial pushforward, explicit linear eigenforms, and the signs and
exponents in the `z/t` transport. It also substituted rational solutions
for all four simple-root ODE shapes. These named checks supplement the
universal coefficient proofs; no finite test is used as a degree cutoff.

The following independently constructed controls distinguish hypotheses:

- `P=s+t+s^2`, `Q=2s+3t+3s^2` has `J=1`, slope `a=-3`, and
  transforms to affine linear polynomials, as Scope 2 requires. Replacing
  `Q` by `Q+s^3` preserves that unit slope but gives `J=1-3s^2` and
  destroys the constant-divergence premise.
- With `X=s*t^2`, `P=X^2+1`, `Q=X^3+(3/2)X`, the entire power
  residual is `W=-(3/4)s^2*t^4-1`, and `U=6s*t` has a simple slope
  root. Its Jacobian is zero. Thus full power cancellation, finite
  polynomiality, and a simple root without the Keller premise do not suffice.
- Omitting `H!=0` gives the first integral `Z` for `delta`; omitting
  `g!=0` permits the eigenfunction `x*t^2` of eigenvalue `2H`.
- With dividing weights `h=2,k=4`, the Keller pair
  `P=s+t`, `Q=t+(s+t)^2` has `U=2s-2t` and `deg_t(Q)=2`.
  This tests the nondividing condition in the linear spectrum argument.

**Final scope boundary:** both frozen algebraic theorems and their stated
source adapters pass. The first unproved bridge toward a source-wide result
is actual admission of the relevant unchanged source into these full
polynomial hypotheses; repeated-root and other-delay profiles also remain.
No shared mathematical status has been changed.
