# Euler coefficient maps can lose sheets on actual automorphisms

2026-10-04. One bounded second proof attempt. Author result with independent
review recorded separately; no mathematical acceptance or strategy changes.
Read base: `dce50504982d5a9c357e3130e1418327c9684cb2`.

The attempted rigidity was to count the positive equilibria of a Keller
pair's weighted Euler lift. At a full retained target center, their number
is the original field degree. Constant divergence and equal positive local
spectra give a positive finite residue sum. I tried to turn that sum into
a degree-one conclusion. The following actual-source calculation prevents
a closure that treats the Euler coefficient map as proper or discards its
escaping residue contributions.

## Two maps on the same source

For a polynomial Keller pair `F=(P,Q)` with Jacobian one, define

    D_P=Q_y*partial_x-Q_x*partial_y,
    D_Q=-P_y*partial_x+P_x*partial_y,
    E=r*P*D_P+s*Q*D_Q.

Write `E=u(x,y)*partial_x+v(x,y)*partial_y`. The polynomial map
`T=(u,v)` is the COEFFICIENT map of this vector field. Its Jacobian,
generic field degree, fibers, and nonproper locus are different objects
from those of `F`. Its zero fiber is the equilibrium set of `E`.

Fix integers `m,k>=2` and positive integers `r,s` with `s!=k*r`. Put

    a=x+y^m,  P=a,  Q=y+a^k,
    c=s-k*r != 0,  N=k*(m-1)>=2.

**Theorem.** For this actual polynomial plane automorphism:

1. `J(P,Q)=1` and both polynomial inverse compositions hold.
2. The field `E` has divergence `r+s`, is locally finite on the entire
   polynomial source, and has complete complex flow. Its entire finite
   equilibrium set is the origin, with spectrum `(r,s)`.
3. The coefficient map `T` has generic field degree `N`, and its exact
   nonproper-value locus is the line `{v=0}`, including its zero value.
   Each point on this line has exactly one retained source preimage.
4. On every generic simple fiber of `T`,

       sum_(T(z)=(U,V)) 1/J_T(z) = 0.                  (1)

   As `(U,V)=(0,V)` approaches zero, one sheet tends to the equilibrium
   and contributes `1/(r*s)`. The other `N-1` sheets escape; each residue
   tends to `-1/(r*s*(N-1))`, totaling `-1/(r*s)`.

In particular, with fixed weights `(r,s)=(2,3)` and `m=2`, the original
Keller degree is always one while the Euler coefficient degree is ANY
integer `k>=2`. No finite bound depending only on the original field
degree can control the coefficient degree.

## Actual inverse, complete flow, and all finite equilibria

For target coordinates `(p,q)`, the inverse of `F` is

    y=q-p^k,  x=p-(q-p^k)^m.

Substituting these in `P,Q` gives `(p,q)`; substituting `P,Q` in the inverse
gives `(x,y)`. The two shears have Jacobian one. In the polynomial source
coordinates `(a,y)`, the pushed-forward vector FIELD is

    E(a)=r*a,  E(y)=s*y+c*a^k.

Hence its original-coordinate coefficients are

    v=s*y+c*a^k,
    u=r*a-m*y^(m-1)*v.                                (2)

Differentiation in the ORIGINAL coordinates gives `div(E)=r+s`.
Alternatively, the area-preserving source change `(x,y)->(a,y)` preserves
divergence, and `partial_a(r*a)+partial_y(s*y+c*a^k)=r+s`.
The common zero of the coefficients in (2) has `a=0`, then `y=0`, then
`x=0`. The derivative there has eigenvalues `r,s`.

In `(P,Q)` coordinates the vector field is `r*P*partial_P+s*Q*partial_Q`.
The complex-time flow is exactly

    F^(-1)(exp(r*tau)*P, exp(s*tau)*Q),  tau in C.

It exists for every time and every source point. Every source polynomial
is a polynomial in `P,Q`, so the spans of its `E`-iterates are finite
dimensional. This proves local finiteness without inferring it from the
finite equilibrium set. Also `Q^r/P^s` is a rational first integral;
no separate hypothesis about rational integrability was dropped.

## Exact coefficient degree and missing fibers

For a coefficient-target point `(U,V)`, the first equation in (2) gives

    a=(U+m*V*y^(m-1))/r.

Thus the full fiber is parametrized by the roots of

    G_(U,V)(y)=s*y+c*r^(-k)*(U+m*V*y^(m-1))^k-V.       (3)

There are no discarded denominators or additional conditions: from any
root, recover `a` by the preceding formula and `x=a-y^m`. Conversely
every source point of the fiber gives such a root. The algebra
`C[U,V,y]/(G)` is isomorphic to `C[a,y]` by these substitutions, hence is
a domain. The polynomial is primitive over `C[U,V]`: a common factor
of all coefficients would divide its leading coefficient, a nonzero
constant times `V^k`, but at `V=0` its linear coefficient is `s!=0`.
Consequently its generic fiber polynomial is irreducible, of degree `N`.
Characteristic zero makes the generic fiber separable. This proves the
field-degree assertion, rather than using polynomial degree as a proxy.

After inverting `V`, the leading coefficient of (3) is a unit; `y` is
integral over `C[U,V,V^(-1)]`. The displayed formulas recover both source
coordinates polynomially from `U,V,y`. Therefore `T` is finite over
`{V!=0}`, and has no nonproper values there.

At `V=0`, (3) is linear with coefficient `s`. There is exactly one
preimage for every `U`, namely

    a=U/r,  y=-c*(U/r)^k/s,  x=a-y^m.

Its coefficient Jacobian is `r*s`, as computed below. The implicit
function theorem gives one finite analytic inverse branch near each
such target point. As `V` tends to zero at fixed `U`, the other `N-1`
roots of (3) cannot stay bounded: a bounded subsequence would limit to
the unique simple root of the limiting linear polynomial. Thus those
roots escape, proving that EVERY point of `{V=0}` is nonproper.

### An explicit original-source arc

The zero value's nonproperness also has a direct Laurent certificate.
Put `h=-c/s != 0` and `d=r/(m*s*h^(m-1))`. For `t!=0`, take

    a=t^(-1),
    y=h*t^(-k)+d*t^(N-1),  x=t^(-1)-y^m.

Both original source coordinates escape as `t->0`. Substitution in (2)
gives exactly

    v=s*d*t^(N-1),
    u=r*t^(-1)*(1-(1+(d/h)*t^(k*m-1))^(m-1)).          (4)

Both tend to zero: the second has order at least `k*m-2>0`.
The original Keller outputs instead escape, since

    P=t^(-1),  Q=(k*r/s)*t^(-k)+d*t^(N-1).

This is an actual automorphism, so no omitted boundary of `F` exists.
Equation (4) concerns only the coefficient map `T`.

## The complete finite and escaping residue allocation

The source change to `(a,y)` has determinant one. Differentiating (2)
as a map from these source coordinates gives

    J_T=r*s+m*(m-1)*c*k*a^(k-1)*y^(m-2)*v.

Using the reconstruction from (3), this is precisely

    J_T = r*partial_y G_(U,V)                         (5)

on the fiber. For a degree-`N>=2` polynomial with simple roots,
`sum 1/G'(root)=0`: sum the simple-pole residues of `1/G(y)` and use
its order at infinity. Equation (5) proves (1) without importing a
projective residue theorem with unchecked hypotheses.

To compute EVERY escaping branch at `U=0`, write `V=t^(N-1)` and
`y=t^(-k)*z`. The fiber equation becomes

    s*z+c*(m/r)^k*z^N-t^(k*m-1)=0.                    (6)

At `t=0` it has one simple root `z=0` and `N-1` simple nonzero roots
satisfying `z^(N-1)=-s/(c*(m/r)^k)`. The first branch has
`y~V/s` and tends to the equilibrium. Every other branch has a pole of
order `k` in `y`. On each of them (5) becomes

    J_T=r*(s+N*c*(m/r)^k*z^(N-1)) -> -r*s*(N-1).

The retained branch has `J_T->r*s`, proving the announced residue limits.
The `N-1` distinct nonzero roots in (6) account for all escaping sheets
after this base change. No normalization presentation is needed for
the residue calculation.

## Small explicit case and resonance

For `m=k=2`, `r=2`, `s=3`, put `a=x+y^2`. Then

    u=2*a-2*y*(3*y-a^2),  v=3*y-a^2.

The rational arc `a=t^(-1)`, `y=1/(3*t^2)+t`, `x=a-y^2` has
`T(x,y)=(-6*t^2,3*t)` exactly. At `(U,V)=(0,V)`, the two branches are

    y_plus/minus=(3 +/- sqrt(9-4*V^3))/(2*V^2).

Their coefficient Jacobians are respectively
`-2*sqrt(9-4*V^3)` and `+2*sqrt(9-4*V^3)`. One escapes and one remains;
their residues cancel exactly for every generic `V!=0`.

If `s=k*r`, then `c=0`, and (2) instead gives a triangular invertible
coefficient map with constant Jacobian `r*s` and degree one. The theorem
explicitly excludes this resonance. For coprime `1<r<s`, it cannot occur.
The test code includes a resonant positive control.

## Result of the proof attempt

The first unsupported bridge was to make the positive finite residue
count a global rigidity law by controlling `T` using properness of `F`,
completeness of `E`, or the original field degree. This family refutes
each proposed control on the actual polynomial plane. It also gives the
missing negative allocation explicitly, with arbitrarily many escaping
sheets. A correctly normalized invariant retaining all infinity terms
is not refuted merely by this calculation.

The general assertion that every rationally integrable polynomial planar
field of constant divergence with a finite nonempty zero set of identical
positive spectra has only one zero remains UNPROVED here. This example
has one equilibrium and therefore does not refute that assertion. No
Keller noninverse, bound on actual Keller degree, or inverse for an
arbitrary Keller pair was constructed. The bounded attempt stops here.

## Exact verification

`python3 verify.py` checks 98 exact identities over the rational numbers
using SymPy, including both inverse compositions, the original-coordinate
Keller frame, divergence, coefficient Jacobian, elimination, and escaping
arcs for five degree choices. It independently checks the quadratic
residues from that frame, a resonant positive control, and a deliberately
wrong arc coefficient whose cancellation fails. These finite checks
support the displayed identities; the written proof supplies arbitrary
degree and the assertions about all fibers and sheets.

## Prior evidence and provenance

The earlier `euler-family/diagonal-audit-20261003/result.md`, Section 6,
already warns against dropping projective infinity corrections, using a
one-shear automorphism whose Euler coefficient map is itself proper.
Its warning is inherited. The present new calculation supplies an actual
nonproper coefficient map, its arbitrary generic degree, its exact missing
line, and all compensating residue limits on genuine automorphisms.

The two-shear source family is already used in
`research/autonomous-20260922/hamiltonian-global-producer/proof.md`.
That packet concerns incomplete frozen deformation fields; the field
here is the complete weighted Euler lift, and its coefficient map is
a different object. No priority for the source family is asserted.
The one-equilibrium flow-branching control in
`research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control.md`
does not have polynomial eigenoutputs. Those missing hypotheses are
fully restored here; flow branching is not claimed for this family.

The live idea reservoir, prior positive-node packets, residue audit and
relevant archived warnings were searched before recording the result.
An external literature search suggested Euler-Jacobi and complete-field
classifications but no external result is used in the proof. Every identity
and boundary statement above is derived from the displayed polynomials.
