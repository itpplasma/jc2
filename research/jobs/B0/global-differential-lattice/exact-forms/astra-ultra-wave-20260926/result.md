# Exact source forms: one obstruction and its symplectic repair

2026-09-26. **Scoped no-go / genuine narrowing; independent review required.**
Capsule `B0/global-differential-lattice/exact-forms`, consumer
`B0_NEW_GLOBAL_INPUT`. Base HEAD `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
No shared-state promotion, staging, commit, or push.

## Frozen frontier and result

For the intended source retain `R=C[P,Q]⊂S=C[x,y]`, `J(P,Q)=κ≠0`,
the complete actual factorization of `T=Q^r−β^rP^s`, and every normalized
boundary mark. The archived identity is `H_i dz_i=κβ^(r−1)z_i^Mη_i`,
`M=(r−1)(s−1)`. Its clean finite defect is `Δ=e/gcd(e,I)−1`.
The proposed step is that global exactness of canonical source forms supplies
the missing exclusion of positive finite defects.

The original full-J localized control has a genuine nonzero exactness
obstruction. A volume-preserving shear removes it on the SAME localized
surface, while preserving the full two-factor divisor and positive finite
defects. All polynomial Liouville primitives give the same single class.
Requiring polynomial primitives for three translated versions is equivalent
to requiring polynomiality of the pair itself, and supplies no new implication
from that hypothesis to the missing defect sign.

## 1. The precise obstruction for an actual source

For any rational pair with `dP∧dQ=κ dx∧dy`, define

    λ=P dQ−κx dy,
    α_(r,s)=rP dQ−sQ dP−(r+s)κx dy.

Both are closed, and the exact identity

    α_(r,s)=(r+s)λ−s d(PQ)                              (1)

shows that their de Rham classes are proportional. For a polynomial Keller
source they are polynomial and exact in `S`. This assertion needs no
topological theorem: integrate the `dy` coefficient polynomially in `y`;
closedness makes the remaining `dx` coefficient independent of `y`, so it
has a polynomial primitive in `x`.

Let `θ` be ANY polynomial target one-form with `dθ=du∧dv`, and `ψ` any
polynomial source one-form with `dψ=κdx∧dy`. The same integration proves
`θ=u dv+dG(u,v)`, `ψ=κxdy+dH(x,y)`. Consequently

    [f*θ−ψ]=[λ].                                       (2)

Thus varying polynomial volume primitives, Euler weights, or target centres
does not produce independent classes. Pullbacks of closed polynomial target
one-forms are already exact because those forms have polynomial primitives.
This is not a claim about arbitrary meromorphic forms with new pole sets.

For a cusp factor, `P=z_i^r,Q=βz_i^s` gives
`rP dQ−sQ dP=0`. Exactness therefore forces `x dy` to be exact on each
normalized affine factor. We test this necessary condition on complete
carriers, rather than declaring every one-form on a curve exact.

## 2. First test: a genuine logarithmic obstruction

Use `B=C[x,y,1/(xz)]`, `z=x²+1`, `h=xy−1`, and

    P=z², Q_old=z³+h/(4x²z), J(P,Q_old)=1,
    T_old=Q_old²−P³=h(h+8x²z⁴)/(16x⁴z²).

Both prime quotients equal `C[x,1/(xz)]`; the factors are comaximal since
their difference is the unit `8x²z⁴`. The normalized graphs are
`y=1/x` and `y=1/x−8xz⁴`, with cusp parameters `z_i=+z,−z`.
Every missing point on each `P¹_x` is exactly `0,+i,−i,∞`; all other
points are retained. For the displayed prime equations,

    η_i=dx/x,  H_i=±z²/(2x²),  H_i dz_i=z_i²η_i.

In the ordered four marks, `ord η=(-1,0,0,-1)`,
`ord H=(-2,2,2,-2)`, and `Δ=(1,-2,-2,1)` on BOTH factors.
At zero the finite nonzero cusp value is `±1` and ramification is two.

Put `A(x)=2P/P_x−5x=z/(2x)−5x`. Direct differentiation gives

    α_old=2P dQ_old−3Q_old dP−5xdy
         =d(yA−z/(2x²))+5 dx/x.                        (3)

This class is nonzero in `H¹_dR(B)`. Indeed, integrating the `dy`
coefficient of any closed form reduces it to `a(x)dx`; partial fractions
show that exactness is equivalent to zero residues at `0,+i,−i`.
The three classes `dx/x, dx/(x−i), dx/(x+i)` form a basis. Restriction
to either displayed graph identifies this same cohomology with that of
`C[x,1/(xz)]`, so (3) is nonexact factorwise as well as globally.
The original control alone therefore does NOT falsify an exactness test.

## 3. Second test: exact symplectic repair with all factors retained

Apply the automorphism of B `old y=new y+1/x`, then name the new coordinate
`y`. It preserves the original volume: `dx∧d(old y)=dx∧dy`. On THIS source,

    P=z², Q=z³+y/(4xz), J(P,Q)=1,
    T=Q²−P³=y(y+8xz⁴)/(16x²z²).                        (4)

The rational unit is part of T. The actual primes are `T_1=y`,
`T_2=y+8xz⁴`; their difference is a unit of B, and both quotients are
`C[x,1/(xz)]`. Their normalized graphs are `y=0,−8xz⁴`, with `z_i=+z,−z`.
No factor or point is removed. The same four missing marks occur on each,
and the exact prime-frame data now are

    η_1=η_2=dx,  H_1=z²/(2x), H_2=−z²/(2x),
    H_i dz_i=z_i²η_i.

| mark, on each factor | ord η_i | ord H_i | Δ | cusp stratum/index |
|---|---:|---:|---:|---|
| 0 | 0 | −1 | +1 | finite nonzero ±1 / 2 |
| +i | 0 | 2 | −2 | zero / 1 |
| −i | 0 | 2 | −2 | zero / 1 |
| ∞ | −2 | −3 | +1 | infinity / 2 |

Nevertheless

    α=2P dQ−3Q dP−5xdy=d(yA).                          (5)

Thus exactness holds globally and on both complete affine factors, while
the positive finite defects persist. No primitive is claimed to extend
across the deleted original-source divisors; `yA` has a pole at `x=0`.
The shear is symplectic but not exact symplectic relative to the chosen
Liouville primitive: `α_old` pulls back to `α+5 dx/x`. There is no
contradiction with preservation of the volume or with (3).

The finite normalization of the target in the SAME function field is
`A_control=C[x,Q]`: x satisfies the monic quartic `z²=P`, this ring is
normal with fraction field `C(x,Q)=Frac B`, and
`B=A_control[1/(xz)]`. Its degree over `C[P,Q]` is four. This certifies
that `x=0,+i,−i` are actual missing divisors. It does not replace the source:
in coordinates `(x,Q)` the original volume is `4xz dx∧dQ`, whereas the
map's determinant relative to `dx∧dQ` is `4xz`, not one.

This repair is structural. For polynomials F,G, on the localization where
`F'` is a unit, the pair `P=F(x),Q=G(x)+y/F'(x)` has J=1. If
`C'(x)=F'(x)G(x)`, then

    P dQ−xdy=d(PQ−xy−C(x)).                            (6)

Hence every such rational cotangent lift has vanishing class (1)-(2).
Our F=z²,G=z³ has `C=(2/5)z⁵`. This proves an entire exact family and is
not extrapolation from bounded computations.

## 4. Target recentering retains exactness and every cusp point

This is a translation consequence of (5), not a third attempted mechanism.
For the SAME repaired pair put `U=P−2,V=Q`. Then

    2U dV−3V dU−5xdy=d(y(2U/P_x−5x)−4z³).             (7)

The complete divisor has one prime equation

    F_*=(4xz⁴+y)²−16x²z²(z²−2)³, T_*=F_* /(16x²z²).

Its quadratic discriminant is `64x²z²(z²−2)³`; `z²−2` has four simple
roots, so F_* is irreducible over the base fraction field and in B.
The whole normalization is `t²=z²−2`, `y=4xz(t³−z³)`,
with `U=t²,V=t³`. All four points `t=0` are retained since `xz≠0` there.
The finite integral normal extension by t is smooth, and has the same
fraction field because `t=V/U`; thus no hidden factor or branch is omitted.
Its projective completion has genus one (four simple branch values of the
degree-two x-map), with two points at infinity and `t~±x²`.

For this exact prime generator,

    η_F=dx/(8xz t³), H_F=1/(16x²z²), H_F dt=t²η_F.

All missing marks and orders are:

| missing locus | number | ord η_F | ord H_F | Δ |
|---|---:|---:|---:|---:|
| x=0, t=±i | 2 | −1 | −2 | +1 |
| x=±i, t=±sqrt(−2) | 4 | −1 | −2 | +1 |
| x=∞ | 2 | 7 | 6 | +1 |

At each retained cusp `ord η_F=−2,ord H_F=0`. Both displayed divisors
have degree zero. The six finite missing points are ramification-two
points of t, as are the two infinite points; the t-map has degree four
and total ramification eight. Exactness therefore survives even after all
cusp-zero points and their ordinary cusp conductors have been retained.

## 5. What a stronger exactness condition really asks

For rational P,Q with J=κ, define
`α_(a,b)=r(P−a)dQ−s(Q−b)dP−(r+s)κxdy`, with r,s nonzero.
If these forms have primitives in `C[x,y]` for the three centres
`(0,0),(1,0),(0,1)`, subtraction gives polynomial primitives of dQ and dP.
A rational function with zero differential over C is constant; hence P,Q
are polynomials. Conversely polynomial P,Q make every α_(a,b)
polynomial and closed, hence polynomially exact by section 1.
Thus this strengthened translated-primitive requirement is EQUIVALENT to
the original polynomial-source hypothesis. It is a precise possible
encoding of that hypothesis, not an additional established sign theorem.

The full assertion `H¹_dR(S)=0` is likewise genuine and absent from B,
whose H¹ has dimension three. Neither the tested Liouville class nor its
factor restrictions exhausts it. No argument here deduces a nonzero source
class from a positive Δ: (4)-(7) refute that implication for the canonical
family. Declaring all closed B-forms exact would merely rule out B by its
known holes, without constructing the required source-to-boundary theorem.

## Disposition

**First gap:** polynomial regularity of the common source pair and its
primitives has not been converted into a boundary condition excluding the
positive finite defects. Exactness in the actual localized coordinate ring
does not supply this bridge, even with the complete joint factorization.

**Surviving suffix:** a separately proved source theorem giving
`ord_p η_i≤ord_p H_i` at every relevant clean finite missing point makes
`Δ=e/gcd(e,I)−1` vanish and contradicts the reviewed positive ramification
bound in its exact scope. No source finiteness or perfect pairing is assumed.

**Next distinct test:** exploit simultaneous regular extension of the SAME
pair and inverse differential frame at every original-source finite prime;
the repaired control has `Q_y=1/(4xz)` and fails this precise condition.
Another polynomial choice of Liouville primitive cannot change (2).
**Nonclaims:** no polynomial Keller counterexample, literal-RNS construction,
global defect inequality, B0 closure, or parent promotion. The mechanism is
stopped after the obstruction and its repair, pending genuinely new input.

`certificate.py` directly differentiates the formulas and checks complete
factors, marks, residues, translated normalization, a polynomial triangular
positive calibration, and a deliberately nonconstant-J mutation.
`certificate.json` and `freeze.json` retain the exact bounded evidence.
