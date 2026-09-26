# Positive-cone source test

26 September 2026. **NARROWING / SCOPED NO-GO; worker evidence, unreviewed.**
Consumer: `B0_NEW_GLOBAL_INPUT`. Exact base:
`ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.

The natural effective ramification divisor has the **positive** missing-defect
coefficient, not its negative. Resolving both polynomial pencils and testing
their nef fiber classes does not reverse that sign. A complete explicit
polynomial control below survives these tests. Enforcing the *global* constant
Jacobian rejects that control at a different missing divisor. A second exact
control survives that repair but fails polynomiality on the original affine
plane. The simultaneous polynomial Keller restriction remains open; neither
control is a Keller counterexample or a literal RNS source.

## 1. Exact actual-source identity

Let `Xbar` be a smooth projective compactification of the original `A²`, with
boundary `D`, resolving the two polynomial maps to a morphism
`F=(P,Q):Xbar -> P¹×P¹`. Put `omega=dx wedge dy`,
`Komega=div(omega)`, and let `Pinf,Qinf` be the actual pole divisors of the
two functions. These are effective boundary divisors and their classes are
nef, being pullbacks of fibers. The effective ramification divisor is exactly

    R_F = div(J(P,Q)) + Komega + 2 Pinf + 2 Qinf.             (1)

Indeed the target form `dP wedge dQ` has divisor minus twice each infinity
fiber, and its pullback is `J omega`. This proves (1) as an equality of
divisors, including components contracted by `F`. For a polynomial Keller
pair, `div(J)=0`; hence `Gamma=Komega+2Pinf+2Qinf` is itself effective and
supported on the full source boundary.

Suppose a boundary prime `E` maps to a finite target curve with generic
normal ramification index `e`. At a generic smooth point, choose transverse
source parameter `u`; tame ramification gives `ord_E(F* dP wedge dQ)=e-1`.
Consequently

    ord_E(omega) = e-1-ord_E(J).                            (2)

At a clean transverse contact of `T=Q^r-beta^r P^s=0` with `E`, suppose
`ord_E(T)=0` generically and the strict transform has local equation with
unit derivative in the coordinate along `E`. Then the residue of
`omega/T` restricts to `eta_i/H_i` and has order `ord_E(omega)`.
This follows directly by writing `omega=u^k a du wedge dv` and taking
residue using `T_v`, a unit. No choice of canonical-divisor representative
or discarded complementary factor is involved. In the Keller case this is

    Delta = ord(eta_i/H_i) = e-1 >= 0.                      (3)

Thus effectiveness of `R_F` agrees with the reviewed positive defect.
It does not prove the proposed negative sign. Equation (3) is restricted
to the stated transverse, finite, smooth stratum.

## 2. Polynomial source control and its exact missing primes

Over `C`, take

    P=1+xy,  Q=2+x³y,  J=-2x³y,
    T=Q²-P³=x⁶y²-x³y³+4x³y-3x²y²-3xy+3.                 (4)

These are both polynomials on one actual `A²`. They do not share literal
RNS leading powers, and the Jacobian is nonconstant. Set `p=P-1`, `q=Q-2`,
and `h=x²y`. The source field is `L=C(x,y)`, the target field is
`K=C(p,q)`, and `[L:K]=2`. The integral closure is

    A=C[p,q,h]/(h²-pq),  x=h/p,  y=p²/h in Frac(A).

The quadratic cone is normal (equivalently `C[a²,ab,b²]`). It is integral
over `C[p,q]` and has field `L`, proving the normalization claim.
The image of `A² -> Spec(A)` is the torus together with the origin.
The missing primes are exactly `p=h=0` and `q=h=0`, with their origins
omitted from the missing locus. The original affine axes are retained and
contracted to the origin; this map is not a Keller open immersion.

At the boundary valuation `E_A=(-1,3)`, use

    x=u^-1, y=u³v, P=1+u²v, Q=2+v, omega=-u du wedge dv.

The missing image is `P=1`. Its two contacts with `Q²=P³` have
`v=-1,-3`, hence `(P,Q)=(1,1),(1,-1)`. At both, `J=-2v` is a unit,
`T_v=2(2+v)` is a unit at `u=0`, and `P-1=u²v` has normal index two.
The direct residue calculation gives `Delta=1` at each contact.

There is only one global factor `T`. One proof of irreducibility uses
the cusp parameter: on `T=0`, away from a finite set,

    P=z², Q=z³, x²=(z³-2)/(z²-1), y=(z²-1)/x.             (5)

The displayed rational function is nonsquare, having simple zeros and
poles, so (5) is an irreducible quadratic extension of `C(z)`. Any component
lost in this open description would map to a fixed cusp point; equations
`xy=p, x³y=q` have finite fibers at such points because `(p,q)=(0,0)`
is not on the chosen cusp. Thus no additional curve component exists and
`H=1`. The residue is the actual `eta_T`, not a substituted differential.

Every point at infinity of the normalization is retained in this accounting:

| `z` | count | `e_z` | source valuation `(ord x,ord y)` | mark | `ord eta` |
| --- | ---: | ---: | --- | --- | ---: |
| `+1,-1` | 2 | 2 | `(-1,3)` | missing `p=0` | 1 |
| `z³=2` | 3 | 2 | `(1,-1)` | missing `q=0` | -1 |
| infinity | 1 | 2 | `(-1,-3)` | both target outputs polar | 7 |
| zero | 2 | 1 | `(0,0)` | retained affine cusp branches | -2 |

The degree-two curve has six simple branch points and genus two. The sum
`2-3+7-4=2` equals `2g-2`. The generalized exact identity is
`dz=J z² eta`; it accounts for the three negative missing orders through
the zeros of `J`. Away from the listed points the differential has order zero.

## 3. One complete smooth compactification and both nef pencils

Start from `P¹_x × P¹_y` and subdivide its boundary cones by the following
rays, in cyclic order, omitting only the initial affine rays `(1,0),(0,1)`:

    (-1,3),(-1,2),(-1,1),(-1,0),
    (-1,-1),(-1,-2),(-1,-3),(0,-1),
    (1,-6),(1,-5),(1,-4),(1,-3),(1,-2),(1,-1).

Adjacent determinants are one. Each added ray is obtained by successive
ordinary boundary point blowups. The original affine cone is untouched.
The full boundary has precisely these fourteen prime curves. The extra
third-quadrant rays expose the polynomial curve's infinity point, and the
`(1,-6)` ray exposes the rational control's two infinity points below.
Both output pencils in each control extend to morphisms on this surface.

For a ray `(a,b)`, the unshifted monomial orders are `p_E=a+b`,
`q_E=3a+b`; a zero order means a nonconstant restriction, not an omitted
component. `Komega_E=a+b-1`. Thus the complete polynomial pole divisors
have coefficients `max(-p_E,0)`, `max(-q_E,0)`. The exact fan intersection
calculation yields

    F_P²=F_Q²=0, F_P.F_Q=2, R_F.F_P=R_F.F_Q=2.

Here `F_P=[Pinf]`, `F_Q=[Qinf]` are nef by the actual morphisms. The
certificate records every ray, self-intersection, coefficient and pairing.
In particular, at `A=(-1,3)` and `F=(1,-3)`, both have

    F_P.E=0, F_Q.E=1.

Hence no class `a F_P+b F_Q` can detect the positive missing component `A`
while annihilating the target-polar component `F`. Both nonnegative pencil
coefficients and arbitrary real coefficients have this same limitation.
No claim is made about all nef classes or the full effective cone.

The stronger repair is substantive: compute the *actual Keller candidate*
`Gamma=Komega+2Pinf+2Qinf`, before replacing it by its numerical class.
At the other missing prime `H=(1,-1)`, it has coefficient `-1`.
But `ord_H(J)=2`, so the actual `R_F` has coefficient `1`. Thus global
constant Jacobian would reject this particular polynomial control.
Forgetting `div(J)` is an invalid use of (1), not a harmless simplification.

## 4. Constant-J repair control and exact polynomiality failure

On `X*=Spec C[x,x^-1,y]`, take

    P*=1+1/(2x²), Q*=2+x³y, J(P*,Q*)=-1.                  (6)

On the same boundary chart, `P*=1+u²/2`, `Q*=2+v`; the same two contacts
again have `Delta=1`. Here `L=C(x,y)`, `K*=C(P*,Q*)`, and the integral
closure is `A*=C[u,v]`, where `u=1/x`, `v=x³y` and
`u²=2(P*-1)`. The source is exactly `u!=0`, so `u=0` is the single
missing prime of this finite normalization. The degree is two.

The compactification above resolves both rational pencils. Their nef
classes have squares zero and intersection two. In (1), `div(J)=0` and
the resulting `Gamma*` is coefficientwise effective on *every* prime.
Its coefficient at `A=(-1,3)` is still `1`.
The precise source failure is `ord_{x=0}(P*)=-2`: the pole divisor includes
twice the retained affine `x=0` curve of the original `A²`. Treating that
curve as boundary changes the source to `X*` and cannot prove the target.

The cusp normalization is the conic `u²=2(z²-1)`, `v=z³-2`, with
`x=1/u`, `y=u³v`. It has two finite missing points `z=±1`, two retained
points at `z=0`, and two infinity points on `(1,-6)`. The actual residue
`res(omega/T*)` has respective orders `1,-2,0`; their sum is `-2`.
Its quadratic function-field equation is irreducible, so this is again
the complete normalized cusp carrier. This rational residue statement does
not assert a polynomial factorization in `C[x,y]`.

## 5. Surviving conditional suffix and first gap

For a genuine polynomial Keller source define
`Dmiss=sum_E(e_E-1)E` over its finite-image missing divisors, and set
`N=F_P+F_Q`. Each such divisor maps nonconstantly to a finite target curve,
so `N.E>0`. If one could prove that

    B-Dmiss is pseudoeffective,

where `B` is supported on curves contracted by `F`, then
`0 <= N.(B-Dmiss) = -N.Dmiss` forces `Dmiss=0`. This is a valid
cone-separation suffix. The missing source theorem is the displayed
pseudoeffectivity statement (or another precise replacement with the same
pairing), not nefness of the two pencils. The natural effective divisor
`R_F` supplies the opposite sign at finite-image missing primes.

**Next distinct test:** on a complete same-source boundary ledger, use
both polynomial membership conditions and the identity `div(J)=0` to
construct such a signed divisor, retaining every target-polar component.
First test whether its polar part can be supported on `F`-contracted
curves; the pencil pairings above detect failure of that requirement.

**Nonclaims:** no actual Keller source with positive defect is constructed;
no literal RNS, full-nef-cone, universal sign, or JC2 conclusion is proved.
The two controls are kept separate and never combined into a synthetic
source. This packet narrows the exact sign/membership gap beyond the old
one-factor and arbitrary-jet controls; it does not promote B0.

## 6. Evidence and reproducibility

`check_cone.py` uses exact SymPy arithmetic, direct chart Jacobians and
residues, and the independent principal-divisor intersection oracle
`I div(x)=I div(y)=0`. It checks both morphism fans, both nef pencils,
the two ramification divisors, the omitted-Jacobian mutation and a
wrong-residue-sign mutation. It terminates in under one second here.
`certificate.json` contains the complete sixteen-ray data, including the
two retained affine axes. No finite cutoff or numerical approximation
enters any claim. `inputs.json` freezes source inputs, and `freeze.json`
records the exact uncommitted artifact patch digest for independent review.

Read inputs include the archived B0/42–43 and B0/49–50 controls/reviews,
the supplied B0/52 review, local contract, and low-first adjacent outcomes.
The archive commit is `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
