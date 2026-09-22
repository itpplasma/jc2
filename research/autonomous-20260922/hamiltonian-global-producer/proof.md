# Polynomial Hamiltonian transport: two exact completeness obstructions

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: `hamiltonian_global_max`, continuing the failed Low producer.
Source revision: `9f978f7a148acc15d3d644db056768df38f4ac76`.
No authoritative status is changed.

## Frontier and scope

The intended consumer is a global inverse for an actual plane Keller pair
`F=(P,Q)`, normalized by `F(0)=0`, `DF(0)=I`, `det DF=1`. Put

```text
F_t(z)=t^(-1) F(tz),       F_0(z)=z,
V_t(z)=-DF_t(z)^(-1) partial_t F_t(z).
```

Both expressions extend polynomially to `t=0`. Every local solution of
`z'=V_t(z)` satisfies `F_t(z(t))=F_0(z(0))`. In dimension two `V_t` is
Hamiltonian: differentiation of `F_t^*(dx wedge dy)=dx wedge dy` gives
`div V_t=0`, and a polynomial closed one-form has a polynomial primitive.
The missing universal input is existence of the trajectories through the
required whole time interval, not local existence or this exact identity.

Low's rational map `(x/(1+tx),(1+tx)^2 y)` has a polynomial source
Hamiltonian but not a jointly polynomial output pair. Theorem 1 removes
that defect when testing the stronger proposed intermediate claim
"every frozen field `V_tau` is complete": its input is an actual plane
polynomial automorphism. Theorem 2 concerns the genuine time-dependent
field, using the repository's actual three-dimensional control and its
polynomial cotangent lift. It excludes a dimension-independent producer;
it is not a plane counterexample.

These are exact obstructions, not a new equivalence between properness and
an alternative compactness condition. They supply no universal plane
no-escape theorem. The original ring remains `C[P,Q] subset C[x,y]`.

## 1. Both polynomial target directions can be complete while every frozen transport field is incomplete

**Theorem 1.** There is a normalized plane polynomial symplectic
automorphism such that, for every `tau in C`, the two lifted constant
target-coordinate derivations of `F_tau` are commuting locally nilpotent
derivations, but the autonomous polynomial Hamiltonian field `V_tau` is
incomplete. The actual time-dependent transport is nevertheless polynomial
in time and the initial coordinates.

Take the composition of two quadratic shears

```text
F(x,y)=(x+y^2, y+(x+y^2)^2).
a=x+t y^2,
F_t(x,y)=(P_t,Q_t)=(a, y+t a^2).
```

Its polynomial inverse, jointly polynomial in `t,p,q`, is

```text
Y=q-t p^2,
X=p-t(q-t p^2)^2.
```

Reverse substitution proves both inverse compositions, and `det DF_t=1`.
With `omega=dx wedge dy`, direct differentiation gives

```text
H_t=t y^3/3+2t a^3/3,
P_t dQ_t-x dy=dH_t,
K_t=P_t partial_t Q_t-partial_t H_t=(a^3-y^3)/3,
i_(V_t) omega=dK_t,
V_t=(-y^2+2t y a^2) partial_x-a^2 partial_y.
```

Fix `t=tau` and use the polynomial coordinates `(a,y)=(x+tau y^2,y)`.
The pushforward of this autonomous field is exactly

```text
W=-y^2 partial_a-a^2 partial_y.
```

For any nonzero `c`, its solution with `(a(0),y(0))=(c,c)` is

```text
a(s)=y(s)=c/(1+cs).
```

It has a finite complex-time pole at `s=-1/c`. In the original coordinates
the same orbit is `y(s)=a(s)` and `x(s)=a(s)-tau a(s)^2`, so it escapes
there too. Choosing `c=-1` gives escape at positive real time `s=1`.
This proves incompleteness for every frozen parameter, including zero.

The two lifted target-coordinate derivations are

```text
D_p=(1+4t^2 a y) partial_x-2t a partial_y,
D_q=-2t y partial_x+partial_y.
```

The displayed inverse identifies them with `partial_p` and `partial_q`.
Thus they commute, are locally nilpotent, have global polynomial flows,
and preserve the whole original source ring. Even `H_t` and `K_t` descend
polynomially to the target ring: substitute `a=p`, `y=q-tp^2`.
Nonetheless their source-polynomial linear combination

```text
V_t=-(partial_t P_t) D_p-(partial_t Q_t) D_q
```

is incomplete after freezing `t`. Completeness is not preserved under
these variable coefficient combinations.

For the actual time-dependent problem the solution from time zero is
the inverse formula `(X(t,p,q),Y(t,p,q))` above, which is polynomial and
defined for every complex `t`. In the changing coordinates `(a(t),y(t))`
the equation is

```text
a'=partial_t a+V_t(a)=y^2-y^2=0,
y'=-a^2.
```

The term lost by freezing time is exactly what prevents the pole. Hence
frozen-time completeness is an unnecessarily strong premise for a global
producer, even when both actual target directions are already complete.
No failure of genuine plane time-dependent transport is claimed.

## 2. An explicit genuine time-dependent escape for the C3 control and its cotangent lift

Use the original polynomials from `docs/control-normalization.md`, writing
their input as `(x,y,z)` and setting `h=1+xy`:

```text
a=h^3 z+y^2 h(4+3xy),
b=y+3x h^2 z+3xy^2(4+3xy),
c=2x-3x^2 y-x^3 z.
M=(c/2,b,a).
```

The reordering and scaling give `M(0)=0`, `DM(0)=I`, `det DM=1`.
All are direct polynomial identities, not imported invertibility claims.
Let `M_t(q)=t^(-1)M(tq)`, extended polynomially at zero.

**Theorem 2.** The polynomial transport field
`v_t=-DM_t^(-1) partial_t M_t` has a real-time solution on `[0,1)`
starting at `(1,0,-4/27)` which escapes at time `1`. The normalized
polynomial cotangent lift has a corresponding Hamiltonian trajectory
with zero covector, zero Hamiltonian, and zero Liouville action throughout.

Put `r=-4/27`. Let `u(t)` be the branch specified by

```text
u^2(u-1)=r t^3,        u(0)=1,        2/3<u(t)<=1.
```

On `2/3<u<=1`, the function `u^2(u-1)` increases strictly from `-4/27`
to zero. The real analytic implicit function theorem therefore gives this
unique branch for `0<=t<1`, including an analytic extension near zero.
It decreases to `2/3` as `t` increases to `1`. Define

```text
q_1(t)=1/[u(3u-2)],
q_2(t)=-3rt/u,
q_3(t)=r(3u-2)(13+6u-18u^2).
```

These are analytic on that interval and `q(0)=(1,0,r)`. Direct substitution
in the original polynomials, using only `u^2(u-1)=rt^3`, gives

```text
M(t q(t))=t(1,0,r),       M_t(q(t))=(1,0,r).
```

For `t>0`, differentiating this identity and using `det DM_t=1` proves
`q'=v_t(q)`; analyticity extends the equation to zero. At the other end,

```text
q_1(t) -> +infinity,       q_2(t) -> 2/3,       q_3(t) -> 0.
```

Thus this is a genuine finite-time escape for the nonautonomous
polynomial field. For a more explicit local check, if `delta=u-2/3`,
the defining equation gives
`delta^2(1+delta)=(4/27)(1-t^3)`, and hence
`q_1(t)~3/[4 sqrt(1-t)]`. The endpoint target is not omitted:
`M(1,-4/3,4)=(1,0,r)` is a separate, finite preimage.

Now introduce covector coordinates `p in C^3` and the polynomial map

```text
Psi(q,p)=(M(q),DM(q)^(-T)p).
```

Its entries are polynomial because `det DM=1`. It preserves the canonical
Liouville form `theta=p^T dq` exactly, and has derivative the identity at
the origin. Its normalized family is precisely

```text
Psi_t(q,p)=(M_t(q),DM_t(q)^(-T)p).
```

For `omega=sum dq_j wedge dp_j`, its source transport field and a
polynomial Hamiltonian are

```text
V_t(q,p)=(v_t(q),-Dv_t(q)^T p),
K_t(q,p)=p^T v_t(q),       i_(V_t) omega=dK_t.
```

Indeed differentiating `partial_t M_t+DM_t v_t=0` also verifies the
covector equation. All target-coordinate lifted derivations are polynomial
and commute, since `Psi_t` has a polynomial inverse derivative and is
locally invertible. They are not claimed locally nilpotent.

The trajectory `(q(t),0)` satisfies
`Psi_t(q(t),0)=((1,0,r),0)` and escapes at time one. Its Hamiltonian and
Liouville action are zero, since its covector is zero. The graph Liouville
primitive can also be chosen identically zero for every `t`, because
`Psi_t^*theta=theta`. Thus whole-source polynomiality, the joint polynomial
output map, the exact symplectic identity, commuting regular target
directions, and a polynomial normalization from the identity do not give
genuine time-dependent completeness in dimension six.

## Evidence, consumer, and remaining gap

`check_exact.py` checks the actual output identities, the reverse-shear
inverse, the autonomous escaping orbit by direct differentiation, and the
C3 algebraic trajectory by substitution in the original polynomial map.
It also checks `det DM=1`, the normalization at zero, the finite endpoint
preimage, and deliberately wrong trajectory data. Polynomial reduction
uses the exact relation `27u^2(u-1)+4t^3=0` over `Q`; the only trajectory
denominators are powers of `u` and `3u-2`, both nonzero for `0<=t<1`.
The interval, endpoint, and every-parameter assertions are proved above,
not extrapolated from a finite numerical run.

Theorem 1 is genuinely on the original plane polynomial source, and
therefore decisively excludes the frozen-field producer without a carrier
transfer. Theorem 2 makes the prescribed higher-dimensional guard an
explicit trajectory, rather than merely using its collision. Neither
contains a new dimension-two positive step. A surviving producer must use
the plane and the actual time variation to control infinity; regularity or
even completeness of the two constant target directions cannot be
substituted for that argument. Local constancy of `F_t(z(t))` and the
conditional global-flow inverse construction survive unchanged.

```text
MODE / RESULT: FALSIFY + exact obstruction; AUTHOR-PROOF.
FIRST GAP: a plane-specific global estimate or algebraic restriction
           preventing escape for the genuine time-dependent transport.
NON-CLAIMS: no plane counterexample, no universal no-escape theorem,
            no independent review, no novelty or priority claim.
NEXT DISTINCT ACTION: review these two explicit controls; any renewed
                      producer must retain time variation and explain
                      which plane property excludes Theorem 2's escape.
```
