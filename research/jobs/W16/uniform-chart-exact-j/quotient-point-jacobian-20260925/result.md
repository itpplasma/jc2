# Quotient-point Jacobian and differential Fittings

25 September 2026. Scoped local calculation for `W16/uniform-chart-exact-j/quotient-point-jacobian`.

## Verdict

At an admitted singular point, the exact chart Jacobian is compatible with the quotient stabilizer as a canonical two-form. Its divisorial differential-Fitting data also match the two successive local covers in the common Kummer normalization. This yields no new constraint on `q,e,g` or stabilizer characters beyond the existing `g|q`, `gcd(g,e)=1`, and, for `g>1`, the known exact-J bound `e>=g+1`.

The ordinary relative Kähler module at the isolated point has a point-supported contribution that is not determined by the determinant monomial alone. Computing that contribution requires the actual invariant germs of `P,Q`; no universal extra condition on `q,e,g` follows from the local Jacobian/Fitting divisor. This is a local compatibility result only, not a source-pair survivor or a W16/JC2 claim.

## Local rings and actual maps

Fix an admitted `q>1` chart with `n=q+e`, `beta(w) in w*C[w]`, and `kappa=Jac_(x,y)(P,Q) != 0`. On the dense chart overlap the original source coordinates are

```text
x = u^(-q),             y = u^n*(c-beta(1/u)),
K_source=C(w^q,y) subsetneq K_cover=C(w,y),  [K_cover:K_source]=q.
```

These rational source-coordinate expressions have poles at `u=0`; they do not define a source-plane germ at the quotient point. For `q>1`, `u` is generally not in `K_source`, while `u^q=1/x` is.

For `g>1`, the completed local ring of the admitted normalizer at the retained isolated point is

```text
A_g = C[[u,c]]^(mu_g),
epsilon.(u,c)=(epsilon*u,epsilon^(-e)*c), epsilon^g=1,
g|q, gcd(g,e)=1.
```

Its invariant monomials are exactly `u^a*c^b` with `a-e*b=0 (mod g)`. Both weights are nonzero modulo `g`, so the only nonidentity fixed point upstairs is `(0,0)`. The actual finite-normalizer map to the target has completed local homomorphism

```text
D=C[[U,V]] -> A_g,
U |-> Pbar(u,c)-P(p),   V |-> Qbar(u,c)-Q(p),
Pbar,Qbar in A_g.
```

Thus the local map functions are the invariant pullbacks of the *actual* `P,Q`; the auxiliary smooth chart is not the original source surface.

For the reviewed common frame, put `L=lcm(q_i)` and `r=L/q`. The selected smooth normalization branch has ring `B=C[[t,c]]` and map

```text
A_g -> B,   u |-> t^r,   c |-> c.
```

Equivalently, `A_g=B^(mu_(r*g))` for the inherited subgroup acting by `(t,c)->(delta*t,delta^(-r*e)*c)`. The subgroup `mu_r` gives the Kummer ramification; the residual `mu_g` is the quotient stabilizer. `B` is a branch in the common normalization, not `S=C[x,y]`.

## Jacobian and Fitting calculation

The chart identity is

```text
dx wedge dy = -q*u^(e-1) du wedge dc,
J_(u,c)(Pbar,Qbar) = -q*kappa*u^(e-1).
```

After `u=t^r`, the common-branch map has

```text
J_(t,c)(Pbar(t^r,c),Qbar(t^r,c))
  = -q*kappa*u^(e-1) * r*t^(r-1)
  = -L*kappa*t^(r*e-1).
```

On the regular chart `C[[u,c]]`, the relative differential module over `D` has presentation by the two rows `dPbar,dQbar`; hence
`Fitt_0(Omega_(C[[u,c]]/D))=(u^(e-1))` up to a nonzero constant. On the regular common branch,
`Fitt_0(Omega_(B/D))=(t^(r*e-1))`.

The next Fitting ideals on the smooth chart are
`Fitt_1(Omega_(C[[u,c]]/D))=(Pbar_u,Pbar_c,Qbar_u,Qbar_c)` and
`Fitt_2=(1)`; on `B` use the same formula after substituting `u=t^r` and differentiating in `(t,c)`. For `g>1`, invariant functions have no linear terms, so the chart `Fitt_1` is contained in `(u,c)` and its common-branch counterpart is contained in `(t,c)`. This records the rank drop at the isolated point; it only rules out a unit determinant there, consistent with `e>1`.

Downstairs, `Omega_(A_g/D)=coker(A_g^2 -> Omega_(A_g/C))`, with the two relations `dPbar,dQbar`. Since `A_g` is singular, `Omega_(A_g/C)` is not free at the origin; its ordinary point-local Fitting ideal is not obtained by treating `(u,c)` as coordinates on `A_g`. In codimension one the quotient `C[[u,c]] -> A_g` is etale (there are no pseudoreflections), so the divisorial different/Fitting order of `A_g/D` along the boundary is exactly `e-1`.

An exact point-local presentation is available once the germs are named: take a Hilbert basis `z_j=u^(a_j)c^(b_j)` for `a-e*b=0 (mod g)` and binomial generators of its toric relation ideal. Present `Omega_(A_g/C)` by the `dz_j` and the relation Jacobian matrix, then append the two rows `dPbar,dQbar`; the maximal minors give the relative Fitting ideals. The determinant monomial fixes the codimension-one order but not these point-local minors.

On the common branch `B/A_g`, the codimension-one ramification index is `r` and the residue degree is `g`. Characteristic zero makes the residue extension separable, so its divisorial different exponent is `r-1`. Pulling back the `A_g/D` exponent and adding this Kummer different gives

```text
r*(e-1) + (r-1) = r*e-1,
```

exactly the exponent in `Fitt_0(Omega_(B/D))`. The quotient stabilizer contributes no codimension-one different: its non-etale contribution is supported at the isolated point. The point-supported factor of `Fitt_0(Omega_(A_g/D))` depends on the actual germs `Pbar,Qbar`; the exact-J monomial alone does not specify it.

The character also matches without requiring `e=1 (mod g)`. The chart two-form transforms by `epsilon^(1-e)`, while `u^(e-1)` transforms by `epsilon^(e-1)`. Therefore `u^(e-1) du wedge dc` is invariant and descends as a regular canonical two-form on the quotient. On `B`, `t^(r*e-1) dt wedge dc` is invariant under `mu_(r*g)` for the same reason. Requiring the coefficient alone to be invariant would be the wrong descent test.

## Closest invariant control and first checkpoint

The nearest q>1 exact-J control already supplies the only numerical restriction visible from invariant monomials. In the `c^0` coefficient of the Jacobian, a nonzero term pairs a pure-u monomial `u^a` with a linear-c monomial `u^d*c` (or swaps the outputs). Invariance forces `g|a` and `d=e (mod g)`; because `gcd(g,e)=1`, both exponents are positive. Since `a+d=e`, this gives `e>=g+1` for `g>1`. The same control explicitly treats the isolated point and keeps `K_source` distinct from `K_cover`.

For every `g>1` and `e>=g+1`, the invariant differential pair

```text
A=u^g,  B=-(q*kappa/g)*u^(e-g)*c
```

has `J_(u,c)(A,B)=-q*kappa*u^(e-1)`. This is a character/Fitting-divisor control, not a finite local map: it contracts `u=0` to one point. It shows that the proposed determinant-character or divisorial-Fitting separator cannot impose a stronger exponent congruence; it does not realize an actual Keller pair or settle the map-dependent point-supported Fitting ideal.

**First checkpoint for any stronger local separator:** write the actual target map as `D -> A_g`, then compute the point-supported part of `Fitt_0(Omega_(A_g/D))` from that pair's invariant germs. The determinant check alone gives only the divisorial exponent above; it cannot be transferred to all admitted sources as an isolated-point obstruction.

## Scope and controls

- The omitted-point chart audit places `(u,c)=(0,0)` in the chart image and distinguishes it from resolution exceptional curves. For `q>1`, the retained-source map remains degree `q`, not a source isomorphism.
- The reviewed q>1 deck-character test shows the exact-J monomial transforms by the chart determinant character, even after the full source-membership rows. The local canonical-form calculation is the quotient-stabilizer version of that covariance.
- The source pair-stabilizer lemma concerns automorphisms preserving literal `R=C[P,Q]`; it does not identify the local quotient deck action with such a source automorphism.

No local maps are assembled across distinct actual primes here. The common frame is used only for the displayed branch map and its Kummer exponent. No selected q=1 cell, universal chart selector, literal-ring integrality, W16 closure, or JC2 conclusion is claimed.
