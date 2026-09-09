# Resume: inverse coefficients, quasi-translations, and the first missing cancellation

9 September 2026. This is a bounded production attempt for the original
plane JC2 target. It records an exact producer calculation and its first
missing implication; it is not an independent review, a finite-check
extrapolation, or an unrestricted JC2 result. The authorized write is this
evidence file only.

## 1. The coefficient producer and its exact termination obligation

Normalize an arbitrary candidate to

    F=(P,Q)=(x+u,y+v),    F(0)=0,    JF(0)=I,

and write `H=(u,v)`. The Keller equation is exactly

    u_x+v_y+u_x v_y-u_y v_x=0,
    or, equivalently, `div(H)+det(JH)=0`.                       (1)

The dual polynomial derivations are

    D1=(1+v_y) partial_x-v_x partial_y,
    D2=-u_y partial_x+(1+u_x) partial_y.                    (2)

The determinant equation gives

    D1(P)=1, D1(Q)=0, D2(P)=0, D2(Q)=1,                      (3)

and the chain rule gives `[D1,D2]=0`: the commutator kills both `P` and
`Q`, and `JF` is invertible over `C[x,y]` because its determinant is one.
For `f` in `C[x,y]`, define the formal coefficient map

    E(f)=sum_{a,b>=0} (D1^a D2^b f)(0)/(a! b!) r^a s^b.     (4)

Leibniz and commutation make `E` an algebra homomorphism, with `E(P)=r` and
`E(Q)=s`. Hence `g=(E(x),E(y))` satisfies both formal inverse compositions.
Equivalently, since `E` is multiplicative,

    g(r,s)=(r,s)-H(g(r,s)).                                  (5)

Equation (5) is the rooted-tree recurrence: the coefficient of total degree
`n` of `g` is minus the degree-`n` coefficient of `H(g)`, whose terms are
obtained by grafting lower-degree coefficient trees at a derivative of a
homogeneous part of `H`.

The exact all-order producer requirement is still

    D1^a D2^b x=D1^a D2^b y=0 for all a+b>N                 (6)

for some finite `N`. It is equivalent to eventual vanishing of the two
coefficient families at the origin, because `E` has a formal inverse. Thus
the tree recurrence supplies the formal inverse, but it does not itself
provide a finite bound.

## 2. The HC6 quasi-translation adapter does not follow from Keller

The checked HC6 theorem `PolynomialMap.quasiTranslation_twoSidedInverse`
assumes the vector identity

    for each i,  sum_j (partial_j H_i) H_j = 0,
    i.e. JH * H=0.                                       (7)

Its polynomial-ODE proof then shows that `X+H` and `X-H` are two-sided
polynomial inverses. The homogeneous-lift theorem in
`TernaryQuasiTranslation` preserves (7) after adding a variable; it does not
derive (7) from a constant Jacobian equation.

The first failed substitution is therefore the attempted replacement of (7)
by the scalar Keller relation (1). They are different equations. This is
visible on the exact normalized two-shear automorphism

    A=x+y^2,
    P=A,
    Q=y+A^2.                                             (8)

It has `det JF=1`, while `H=(y^2,A^2)` satisfies

    div(H)+det(JH)=0,

but

    JH H = (2y A^2,
            2y A(2x^2+4xy^2+2y^4+y)),                    (9)

which is nonzero. The map in (8) is the composition of the polynomial shears
`(x,y)->(x+y^2,y)` and `(x,y)->(x,y+x^2)`, so this example is a positive
control for the Keller and inverse identities, not a counterexample.

No change of notation turns (1) into (7): (1) is the trace-plus-determinant
condition on `JH`, whereas (7) is a vector condition involving the value of
`H`. A producer based on the HC6 ODE therefore needs an additional argument
that constructs a new vector `K` with `JK K=0` and an explicit polynomial
transport from `F` to `X+K`. No such `K` or transport is supplied by the
Keller identity.

## 3. Graded Hamiltonian cancellation: the degree filtration does not descend

For the same positive control (8), the fields (2) act on `x` as

    D1^0 x = x,
    D1 x = 4xy+4y^3+1,
    D1^2 x = -4(2x^2+4xy^2+2y^4-y),
    D1^3 x = -24(x+y^2),
    D1^4 x = -24,
    D1^5 x = 0,                                           (10)

and

    D2^0 x=x,  D2 x=-2y,  D2^2x=-2,  D2^3x=0.             (11)

The fields commute, and the sequence terminates as it must for this known
automorphism, but the ordinary total degrees in (10) are

    1, 3, 4, 2, 0,

so repeated dual differentiation first raises degree. In general, if
`d=max(deg P,deg Q)`, (2) only gives

    deg(D_i f) <= deg(f)+d-2,

which is an increasing estimate for `d>2`. The determinant identity has not
produced a decreasing filtration or a finite-dimensional invariant space for
the coordinate orbit. The cancellation at the last step of (10) comes from
the already-known shear factorization; it is not a termwise consequence of
(1).

At the first coefficient level, (5) gives `g_2=-H_2`. The Jacobian equation
only says `div(g_2)=0`; it allows the nonzero shear term `g_2=(-y^2,0)`.
Thus even the first tree layer is constrained by area preservation rather
than killed. Any proposed all-order pairing must explain why the surviving
divergence-free layers eventually disappear, and must do so without assuming
the polynomial inverse.

## 4. Nonlinear Darboux chart status

The exact primitive for the mixed graph chart `(x,Q)` remains available,
but polynomial descent of that primitive forces `Q_y` to be a nonzero
constant. The HC6 quasi-translation construction does not alter this: its
ODE is an inverse producer only after (7) is established. A nonlinear
canonical chart would therefore have to provide, in one construction, a
polynomial base projection, a polynomial inverse for that projection, and an
explicit transport of the graph. No such chart was obtained here.

The next producer implication is precise:

    (1)  ==>  finite joint nilpotence (6),

or an explicit nonlinear chart with the same polynomial transport. The
quasi-translation implication `(1) ==> (7)` is false by (8)--(9), and the
ordinary degree/tree filtration supplies no substitute. No bounded-order
calculation is used as evidence for (6).

## 5. Source ledger

| Source/version | Hypotheses and passage | Role here |
|---|---|---|
| [JC2 target](https://github.com/itpplasma/jc2/blob/d6e9cc01bddc3afba2d7fe79141f37140ecddc82/docs/target.md), revision `d6e9cc01bddc3afba2d7fe79141f37140ecddc82` | arbitrary complex plane Keller map; both polynomial inverse compositions | fixes the producer obligation |
| Local `hc6-formal`, revision `d13910f43a395072168e60c68d2153dc70e502e4`, `HessianAlgebra/QuasiTranslation.lean` | characteristic-zero field, finite variable set, polynomial vector `H` satisfying `JH H=0` | exact ODE/quasi-translation inverse adapter |
| Local `hc6-formal`, same revision, `HessianAlgebra/TernaryQuasiTranslation.lean` | a vector satisfying `JH H=0`; homogeneous lift with a zero added component | confirms homogenization preserves the extra hypothesis only |
| `meta-audit-evidence/attack-jc2-reduction-astra-low.md`, integration source `5fec3d0a8cb0d5120d96959a093f19c6db8d6892` | commuting dual derivations and formal coefficient map | prior formal setup; the present note isolates the new quasi-translation mismatch and does not claim a new inverse |

No external literature, web result, formal replay, or bounded-order test is
used to claim termination.
