# A three-layer B2 ansatz with a whole-plane critical-point certificate

25 September 2026. **AUTHOR-PROOF; independent review PASS WITH SCOPE** (see
`review-luna-corner/review.md`). This is a
scoped rejection of one finite coefficient stratum, not an admission of a
bracket-one pair. The stable job is
`POISSON/native-candidate-admission/three-way-mixing`.

## Exact source and ansatz

Use the old native ring

```text
B2 = C[q,w,r]/(q^2*r - T),       T=w(w-1),
{q,w}=q^2, {q,r}=2w-1, {w,r}=2qr.
```

This agrees with the lane crosswalk's exact B2 presentation. On `q != 0`,
`(q,w)` are coordinates and `r=T/q^2`.

Put `z0=3/4`, and choose coefficients `lambda,a,b,c,d in C` with

```text
lambda != 0,  (a,b) != (0,0),  (c,d) != (0,0).
K(w)=a*(w-z0)^2+b,       L(w)=c*(w-z0)^2+d,
F=lambda*r*w^2 + q*K(w) + q^2*L(w).                    (1)
```

The fully mixed sub-stratum is `lambda*a*c != 0`;
there both positive profiles have degree exactly two and are nonzero. The
larger displayed coefficient locus also includes constant-profile boundary
strata `a=0` or `c=0`, when the corresponding nonzero constant is retained.
The critical-point certificate below covers the entire displayed locus,
including `(b,d)=(0,0)`. If `K=0` or `L=0`, (1) drops to two weight layers
and the recorded two-layer theorem applies when the remaining positive layer
is nonzero. If `lambda=0`, the function has only positive weights.

In the localization,

```text
F=q^(-2)*H(w)+q*K(w)+q^2*L(w),       H=lambda*T*w^2.   (2)
```

The negative layer is a literal B2 polynomial because `T | H`, with
`q^(-2)H=lambda*r*w^2`. Its three nonzero weights are `-2,+1,+2`; thus it is
neither the reviewed two-layer profile nor the reviewed balanced profile
`q^(-a)H+C(w)+q^bK` (which has only one positive and one negative weight).

## Exact coefficient equations for a mate

Every `G in B2` has a finite Laurent form `G=sum_j q^j*g_j(w)` with

```text
T^max(0,ceil(-j/2)) divides g_j(w) for each j.          (3)
```

In the localization,

```text
{q^i*A(w),q^j*B(w)}
  = q^(i+j+1) * (i*A*B' - j*A'*B).
```

Consequently `{F,G}=kappa` is exactly the following complete row system, for
every integer `ell`; absent `g_j` mean zero, and only finitely many are
nonzero:

```text
-2*H*g'_(ell+1) -(ell+1)*H'*g_(ell+1)
+ K*g'_(ell-2) -(ell-2)*K'*g_(ell-2)
+ 2*L*g'_(ell-3) -(ell-3)*L'*g_(ell-3)
= kappa*[ell=0].                                        (4)
```

Equations (3)--(4) retain all cross-rows and endpoint divisibility. No
finite support truncation is used for the obstruction.

## Exact critical point on every parameter in the stated locus

On `q != 0`, direct differentiation of (2) gives

```text
F_q = -2*lambda*T*w^2/q^3 + K + 2*q*L,
F_w = lambda*(T'*w^2+2*T*w)/q^2 + q*K' + q^2*L'.       (5)
```

At `w=z0`, one has `T=-3/16`, `T'=1/2`,
`T'*w^2+2*T*w=0`, and `K'=L'=0`. Thus `F_w=0`, while `F_q=0` is

```text
2*d*q^4 + b*q^3 + 27*lambda/128 = 0.                  (6)
```

When `(b,d)!=(0,0)`, equation (6) is nonconstant and has nonzero constant
term. The fundamental theorem of algebra supplies a root `q0 != 0`, including
when it is repeated. Therefore

```text
(q0,w0,r0)=(q0, 3/4, -3/(16*q0^2))
```

is an actual B2 point where `dF=0`. Since `(q,w)` are local coordinates
there, `{F,G}(q0,w0,r0)=0` for every regular `G in B2`. This excludes every
nonzero constant Poisson mate on the sublocus `(b,d)!=(0,0)`, with no
mate-degree or support bound.

The same argument gives exact coefficient strata for (6). If `d!=0`, it is
quartic; if `d=0,b!=0`, it is cubic. In both cases all roots are nonzero
because `lambda!=0`.

If `b=d=0`, the coefficient assumptions force `a*c!=0`; use a second exact
critical-point argument. Put `S=(w-3/4)^2` and set

```text
P=-2*lambda*T*w^2 + a*q^3*S + 2*c*q^4*S,
Q=(4*w-3)/2 * (2*lambda*w^2 + a*q^3 + c*q^4).
```

On `q!=0`, these are respectively `q^3*F_q` and `q^2*F_w`. For
`w!=3/4`, `Q=0` and `P=0`, with `U=a*q^3` and `V=c*q^4`, are equivalent to

```text
U+V = -2*lambda*w^2,
U+2*V = 2*lambda*T*w^2/S.
```

They imply

```text
V = 2*lambda*w^2*(T+S)/S,
U = -2*lambda*w^2*(T+2*S)/S,
q = -(a/c)*(T+S)/(T+2*S).
```

Eliminating `q` gives the single polynomial equation

```text
E(w)=a^4*S*(T+S)^3 - 2*lambda*c^3*w^2*(T+2*S)^4 = 0.   (8)
```

This polynomial has degree ten: the first summand has degree eight, while
the second has degree ten with nonzero leading coefficient. Also
`E(0)=a^4*(9/16)^4!=0` and
`E(3/4)=-2*lambda*c^3*(3/4)^2*(-3/16)^4!=0`. Choose any complex root
`wc`; then `wc!=0,3/4` and `S(wc)!=0`. At such a root, `T+2*S` cannot
vanish, since that would give `E=-a^4*S^4!=0`; likewise `T+S` cannot
vanish, since then `E=-2*lambda*c^3*wc^2*S^4!=0`. Thus

```text
qc=-(a/c)*(T(wc)+S(wc))/(T(wc)+2*S(wc))
```

is finite and nonzero. Set `rc=T(wc)/qc^2`. Equation (8) gives
`qc^3=-2*lambda*wc^2*(T(wc)+2*S(wc))/(a*S(wc))`; substitution recovers
the displayed values of `U,V`, so `P=Q=0`. Hence this profile corner also
has an actual `B2` critical point. Together with (6), the entire displayed
coefficient locus (1) is rejected by a critical point.

## Whole-plane polynomial decoder and precheck

Use the reviewed old decoder

```text
D=1+x^2*y,
q=x*D,       w=D^2,       r=2*y+x^2*y^2.
```

These are polynomials on all of `A2` and satisfy `q^2*r=w(w-1)` everywhere.
The generator Jacobians are the polynomial identities

```text
J(q,w)=2*q^2,       J(q,r)=2*(2*w-1),       J(w,r)=4*r*q,
```

so `J(f o phi_2,g o phi_2)=2*{f,g} o phi_2` for all `f,g in B2`. The
decoded polynomial, normalized for this chain rule, is

```text
P=(F o phi_2)/2
 = 1/2 * [ lambda*(2*y+x^2*y^2)*D^4
          + x*D*(a*(D^2-3/4)^2+b)
          + x^2*D^2*(c*(D^2-3/4)^2+d) ].               (7)
```

Formula (7) has no denominator. Both critical-point constructions above give
coordinates `(q*,w*)` with `q*!=0` and `w*!=0`; for the first, `w*=3/4`,
and for the corner, `w*=wc`. Choose `delta^2=w*` and set

```text
x*=q*/delta,       y*=(delta-1)*delta^2/q*^2.
```

Direct substitution gives `D(x*,y*)=delta` and
`phi_2(x*,y*)=(q*,w*,T(w*)/q*^2)`. The exact identity
`J(q,w)=2*q*^2 != 0` shows the decoder is etale at this point. Hence
`dP(x*,y*)=0` and `J(P,Q)(x*,y*)=0` for every polynomial `Q in C[x,y]`.
This whole-plane precheck rejects all polynomial Keller mates of (7),
including mates that do not descend to B2.

## Exclusion and automorphism audit

The recorded q-fixed polynomial Poisson shear is

```text
sigma_h(q)=q,
sigma_h(w)=w+q^2*h(q),
sigma_h(r)=r+(2*w-1)*h(q)+q^2*h(q)^2,    h in C[q].
```

The orbit check below concerns the fully mixed sub-stratum `lambda*a*c != 0`;
the critical-point rejection also covers the constant-profile boundaries.
Under any such shear, the minimum weight is unchanged, so a two-layer or
balanced-three-layer preimage must have depth `alpha=2` and bottom coefficient
`H=lambda*T*w^2`. Write `s=q^2*h(q)`, `h(q)=h0+h1*q+h2*q^2+...`. Taylor expansion
gives

```text
q^(-2)*H(w+s)
 = q^(-2)*H + H'*h0 + q*H'*h1
   + q^2*(H'*h2 + H''*h0^2/2) + terms of weight >=3.
```

For a two-layer preimage there is no zero layer, so the target's zero row
forces `h0=0`. If its positive weight is `beta>=2`, the target's weight `+1`
must be `h1*H'`, which has degree three in `w` (or is zero), unlike the
nonzero quadratic `K`. If `beta=1`, weight `+2` is `h2*H'`, again incompatible
with the nonzero quadratic `L`. Thus no recorded shear takes a two-layer
profile to (1).

For a balanced preimage `q^(-2)H+C(w)+q^beta*J(w)`, its zero row forces
`C=-h0*H'` up to an irrelevant constant. If `beta>=2`, the same weight `+1`
contradiction applies. If `beta=1`, the weight `+2` equation is
`L=h2*H'-(h0^2/2)*H''`. Since `H'` has degree three and `L` has degree two,
`h2=0`; then `L` must be a scalar multiple of
`H''=6*lambda*w*(2*w-1)`. Its linear-to-quadratic coefficient ratio is
`-1/2`, while that of `L=c*(w-3/4)^2+d` is `-3/2`; they cannot be
proportional. The same calculation after
`(q,w,r)->(-q,1-w,r)` uses bottom `lambda*T*(1-w)^2` and profile centers
`1/4`; its second derivative has ratio `-3/2`, while the reflected `L` has
ratio `-1/2`. This proves non-reducibility under the recorded native
q-fixed shears and reflection; conjugation by the reflection preserves the
shear family (`h(q)` is replaced by `-h(-q)`). This is not a classification
of all of `Aut(B2)`.

Other nearest controls:

- The halfspace theorem does not apply: (1) has both strict weight signs.
- The prior affine-positive-profile packet has weights `-4,-2,+1` and a
  different bottom coefficient `T^2`; this ansatz has `-2,+1,+2` and
  bottom coefficient `T*w^2`.
- The D0 rational-time necessary equation is met here: for `n=2`, depth
  `alpha=2`, and `H=lambda*T*w^2`, the polynomial `A=2*T` satisfies
  `alpha*H*A' - H'*A = alpha*H`. The archived rational control
  `F_-=r*w^2`, `G_-=-q/w^2` has `{F_-,G_-}=1`; the added positive layers
  are not asserted to preserve that mate. Thus the bottom profile alone does
  not place (1) in the recorded rational-time obstruction. The D0 monic
  specialization also does not apply: `q^2*F|_(q=0)=lambda*T*w^2`, which
  is not squarefree. At archive pin
  `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, the D0/03 note was
  AUTHOR-PROOF with independent review pending; this packet uses its displayed
  equation only as a compatibility check, not as an imported universal
  exclusion. The reviewed D0-07 `R_2` monic-r theorem also does not apply:
  under `w=1+u*r` and `q^2=u+u^2*r`, the reduced top r-degree term has
  coefficient `(lambda*u^2+c*u^4)*r^3`, not a nonzero constant leading
  coefficient.

## Scope and next test

**Result:** the proposed three-layer stratum (1) is precisely rejected by a
whole-plane critical point. This is a new scoped falsifier for that stratum,
not a candidate pair and not an unrestricted native-ring no-go.

**First gap:** none for this family's polynomial-mate exclusion on the
displayed nonzero-profile locus. Other weight patterns and the unrestricted
source adapter remain open. No dimension or characteristic transfer is made.

**Next distinct action:** change the negative profile away from the known
rationally exact `T*w^2` bottom; retain an explicit decoder and derive the
full row equations before any finite solver.

Inputs and worktree state are frozen in `freeze.json`. No graph, queue, PLAN,
or shared coordination file was changed.
