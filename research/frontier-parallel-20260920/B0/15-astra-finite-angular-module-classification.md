# B0-15 — Astra finite angular-module classification

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
No CAS or repository certification is claimed. This note attacks the open
native implication `full RNS equations => finite Euler orbit` and does not
prove B0 or JC2.

## 1. Three mechanisms and verdicts

Let `C=r+s`, `E=x partial_x`, and
`dS=rP dQ-sQ dP-Cx dy`, `X=C E-J(S,-)`. For a Keller pair,
`XP=rP`, `XQ=sQ`, and `XS=CE S`.

**A. Covariant spectral filtration.** For every polynomial `S` of x-degree
`d_x`,
`prod_(i=0)^(d_x)(X+ad_S-Ci)S=0`, because `X+ad_S=CE`.
This is an exact finite identity for the wrong operator. Removing `ad_S`
is unsupported and is falsified by the infinite-orbit control below.

**B. Legal shear descent.** A target shear `Q -> Q+psi(P)` changes `S` by
`Theta(P)`, where `Theta'(t)=rt psi'(t)-s psi(t)`. Thus its class modulo
`C[P,Q]` is unchanged, and for `psi=ct^k`,
`Delta S=c(rk-s)P^(k+1)/(k+1)`. Coprime `r,s>1` has no resonance. No
well-founded decreasing invariant or legal generator insertion is derived,
so this is not a closure.

**C. Coupled angular module.** Put
`W=rV-beta*s*H^(s-r)U`. Direct expansion gives
`dS=H^r dW-s H^(r-1)W dH+rU dV-sV dU-Cx dy`, whose exterior derivative is
`C[H^(r-1)J(H,W)+J(U,V)-1] dx wedge dy`. Also, with `Z=H-XH`,
`(X-r)U=rH^(r-1)Z`, `(X-s)V=beta*s H^(s-1)Z`, and
`(X-s)W=beta*s(s-r)H^(s-r-1)UZ`.
This is the strongest route, but no finite-module conclusion follows yet.

## 2. Exact finite-module theorem

Let `m,n>=1`, `m != n`, `delta=m-n`, `z=xy`, `N=x^m y^n`, `L=rm+sn`,
`a != 0`, and let `Phi` be any polynomial. Set
`S=-s z+a z N+Phi(N)` and `X=Cx partial_x-J(S,-)`.
Then the `X`-orbit of `S` is finite-dimensional exactly when

`Phi` is constant if `m>1`, and
`Phi(T)=b0+c(aT^2-sT)` if `m=1`.

In every finite-orbit case, `X(X-C)(X-C-L)S=0`; if `S(0)=0`, the factor
`X` may be omitted.

The identities driving the proof are
`XN=N(L+a delta N)` and
`Xz=(C-a delta N)z-delta N Phi'(N)`, hence
`(X-C)(X-C-L)S=C R_Phi(N)`, where

`R_Phi(T)=m T^2(L+a delta T) Phi''
 -((mC+L)T+a delta T^2) Phi' +(C+L) Phi`.

For nonconstant `f(N)` of degree `d`, the leading coefficient of `X^k f`
is multiplied by `(a delta)^k d(d+1)...(d+k-1)`, so a polynomial in `N`
has finite orbit only when constant. The degree `d+1` coefficient in
`R_Phi` is `a delta d [m(d-1)-1] lc(Phi)`. For `m>1` it never vanishes;
for `m=1` only `d=2` survives, and direct substitution gives
`R_Phi=-delta(s b2+a b1)T^2+(C+L)b0`, proving the classification.

This is a theorem only for the displayed angular module. It does not assert
that an arbitrary literal RNS potential has this form.

## 3. Exact infinite-orbit control

Take `Phi(T)=bT`, `b != 0`. Then
`S=-sxy+a x^(m+1)y^(n+1)+b x^m y^n`, with constant divergence and the
literal northeast corner. For every `k>=2`, the leading monomial of `X^k S`
under every positive weight is
`-C b a^(k-1) delta^(k-1)(k-1)! N^k`; hence no constant-coefficient
annihilator exists. Taking `|m-n|=1` removes the elementary angular-period
obstruction.

This is not a Keller counterexample. At
`N_*=-L/(a delta)` and `z_*=delta*b*N_*/(C+L)`, a torus point is a zero of
`X`; using `(N,z)` as local coordinates, the eigenvalues of `DX` are `-L`
and `C+L`, incompatible with a polynomial Keller eigenpair of positive
eigenvalues `r,s`. It therefore defeats the finite-support/divergence/origin
linearization shortcut while preserving its other formal features.

## 4. Controls and first unsupported implication

- The southwest control with `H=xy^2,r=2,s=3,U=x,V=y+x^2y^4` has an
  independently chosen uncoupled comparison `W_0=2x`, but the displayed
  coupled definition actually gives
  `W_c=2y+2x^2y^4-3 beta x^2y^2` and
  `J(P,Q)=1+4x^2y^3+2xy^4+6 beta x^3y^5`; no spectral conclusion transfers.
- Automorphisms give the finite endpoint `S=-sxy`; legal shears do not create
  a source coordinate. The localized Keller pair `P=x^d,Q=y/(d x^(d-1))`
  has a finite orbit but is not a whole-plane polynomial source.
- Full support, axis, `a=0`, and `m=n` strata are outside the theorem or
  require separate treatment. No signed-weight or genericity claim is used.

**FIRST UNSUPPORTED IMPLICATION:**
`full coupled RNS equations and reviewed filters => the actual canonical S
belongs to a finite angular module (or satisfies the displayed Phi condition)`.
The coupled identities are exact, but they provide no decreasing valuation or
source adapter forcing that conclusion.

**Finite Luna checks:** replay the coupled `W` expansion and recurrence;
verify `R_Phi` and the all-degree leading-tail argument; check the torus fixed
points/eigenvalues; replay the southwest and localized controls. 

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
