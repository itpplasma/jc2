# Source-matrix admission and ramified polynomial repair

2026-09-26. **SCOPED NO-GO / narrowing; author result, independent review required.**
Capsule `B0/global-differential-lattice/module-falsifier`; consumer `B0_NEW_GLOBAL_INPUT`.
Base HEAD: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.

The complete two-factor localized control fails an exact matrix admission
test: its differential frame has elementary exponents `(-3,3)` at `x=0`
and `(-2,2)` at each `x=±i`, although its determinant is one. The test is
equivalent to polynomiality on the specified source plane. A birational
repair makes the same pair polynomial on another plane, but creates
ramification index two on every restored boundary divisor. These statements
distinguish the control without proving the B0 finite-defect exclusion.

## 1. Scope and complete control

For an actual source use `R=C[P,Q]⊂S=C[x,y]`, `K=Frac(R)`, `L=Frac(S)`,
`A` the integral closure of R in L, and `J(P,Q)=κ≠0`. No finiteness of S/R
or trace-perfectness is assumed. The control below instead has carrier
`U=Spec(B)`, where

    S0=C[x,y], B=S0[1/(xz)], z=x²+1, h=xy−1,
    P=z², Q=z³+h/(4x²z), g=h+8x²z⁴,
    J_(x,y)(P,Q)=1, T=Q²−P³=hg/(16x⁴z²).

Both h and g are prime in B and comaximal: their difference `8x²z⁴` is a
unit, and each quotient is `C[t,1/(t(t²+1))]`. They are all factors of T;
the displayed denominator is retained as a global unit of B. Both smooth
projective normalizations are `P¹_t`. With `z_i` the cusp parameter,

    h: x=t, y=1/t,              z_h=t²+1,
    g: x=t, y=1/t−8t(t²+1)⁴,   z_g=−(t²+1).

On both factors `η_i=dt/t`; the complementary products are
`H_h=(t²+1)²/(2t²)` and `H_g=−(t²+1)²/(2t²)`.
Thus `H_i dz_i=z_i²η_i` for both factors, with exactly the omitted points
`0,+i,−i,∞`. Their respective defects are `+1,−2,−2,+1` on each factor.
The finite clean positive defects occur at `t=0`, with cusp values `+1`
and `−1`; no factor, analytic branch, or omission mark is discarded.
The common field degree is four because `L=C(x,Q)` and
`[C(x):C((x²+1)²)]=4`.

The complete differential module on B is `Ω¹_B=B dP⊕B dQ`, with dual
`Dp=(4xz)^(-1)∂x−Q_x∂y`, `Dq=4xz∂y`. Both derivations preserve B.
For the complete T the full logarithmic module has basis

    θ_E=dT/(6T), θ_H=(3Q dP−2P dQ)/(6T),
    Ω¹_B(log T)=B θ_E⊕B θ_H,
    θ_E∧θ_H=−dx∧dy/(6T), dθ_H=dx∧dy/(6T).

This is the explicit cusp-log pullback described in the sibling log-lattice
packet; dual vector fields are `E=2P Dp+3Q Dq` and `H=2Q Dp+3P² Dq`.
The two factor summands split since h and g are comaximal. Thus the control
includes both module generators and their common source embedding, not
only a prescribed determinant or one-factor differential.

## 2. Exact admission on the original source plane

The coefficient matrix is relative to the fixed source frame `(dx,dy)`:

    (dP,dQ)^tr = M (dx,dy)^tr,
    M = [[4xz, 0], [Q_x, 1/(4xz)]], det M=1.

**Admission lemma.** Let `p,q∈C(x,y)` have `det ∂(p,q)/∂(x,y)=κ∈C*`.
The following are equivalent:

1. `p,q∈S0`.
2. Both rows of their coefficient matrix belong to
   `Ω¹_S0 = ⋂_a (S0_(a) dx ⊕ S0_(a) dy)` inside `Ω¹_L`, with a ranging
   over all irreducible source polynomials.
3. That matrix belongs to `GL₂(S0)`.

For the nontrivial implication, if a rational function f has pole order m>0
at an irreducible a, choose `∂=∂x` or `∂y` with `a∤∂a`. Such a choice
exists in characteristic zero. In the DVR write `f=a^(−m)v` with v a unit.
Then `∂f=a^(−m−1)(−mv∂a+a∂v)` has valuation `−m−1`: its first term
has unit residue and the second has positive valuation. Thus a regular df
has no rational primitive with a finite source pole. Intersecting the DVRs
gives `f∈S0`. Conversely polynomial primitives give regular rows, and the
constant nonzero determinant makes the inverse matrix polynomial as well.

This also preserves polynomial termination: row admission gives actual
polynomials p,q, so sufficiently high ordinary source partial derivatives
vanish. For the control, the nonzero leading pole of Q makes every order
of the corresponding transverse derivative nonzero. No finite derivative
cutoff is used to infer termination.

For the control, only the following three source primes need checking,
because all matrix denominators divide powers of `xz`:

| source prime | v(P_x) | v(Q_x) | v(Q_y) | frame elementary exponents |
|---|---:|---:|---:|---|
| x | 1 | −3 | −1 | (−3,3) |
| x−i | 1 | −2 | −1 | (−2,2) |
| x+i | 1 | −2 | −1 | (−2,2) |

Here the least entry valuation is the first Smith exponent over the source
DVR; the determinant valuation zero forces the second to be its negative.
The leading residues of Q at these primes do not vanish generically.
Consequently no proper subset of these three removed divisors supports the
same P,Q as regular functions on the original plane. This finite list is
specific to the known denominator, not a bounded universal degree search.

The matrix condition is stronger than freeness, closedness, and the scalar
determinant identity on U. It detects the complete control's actual source
failure. It supplies no extra consequence beyond simultaneous polynomiality
on S0, so it is not yet a new polynomial-source infinity restriction.

## 3. A polynomial repair and its invariant obstruction

The source-plane condition can be repaired by changing the polynomial
coordinates. This retains the same P,Q and the same function field:

    t=x, u=(xy−1)/(4x²(x²+1)), z=t²+1,
    x=t, y=1/t+4tz u,
    B=C[t,u,1/(tz)],
    P=z², Q=z³+u.

Thus `S1=C[t,u]⊂B` gives a smooth affine plane containing U on which both
functions extend polynomially. Its complete cusp divisor is

    T=u(u+2z³),
    h=4t²z u, g=4t²z(u+2z³) on U.

Both factors are prime on S1. The two normalization maps retain the same t
and cusp parameters `z_h=z`, `z_g=−z`. All finite normalization points
`0,±i` formerly omitted from U are restored; infinity remains omitted.
The new factors meet at `(t,u)=(±i,0)`, with intersection multiplicity
three at each point. This is consistent with the failure of étaleness.

The exact Jacobian and source volume transformation are

    J_(t,u)(P,Q)=4t(t²+1),
    dx∧dy=4t(t²+1) dt∧du=dP∧dQ.

Polynomiality is repaired, but the original nowhere-zero volume form on U
acquires a simple zero on every new divisor `E_a={t=a}`, `a=0,±i`.
In particular this is a common-pair polynomial nonconstant-J control, not
a Keller source. No inference combines its polynomiality with the old
source-frame Jacobian one.

This obstruction already occurs when only one E_a is added. Algebraically
localize S1 away from the other two factors of `t(t²+1)`; U is then the
complement of just E_a in that chart. At the generic point of E_a, Q has
transcendental residue and the relevant target divisor has equation
`P−c_a`, where `c_0=1` and `c_±i=0`. The exact orders are

    v_E0(P−1)=v_t(t²(t²+2))=2,
    v_Ea(P)=v_(t−a)((t−a)²(t+a)²)=2  (a=±i).

These are not the generic affine source-prime valuations in Section 2.
For E_0, `v(y)=−1`; for E_±i the center on the original plane is the point
`(a,1/a)`, with u recording the direction. This distinction preserves the
common field without conflating two different source-boundary lattices.

**Fixed-valuation repair obstruction.** No smooth surface model of this
same L can retain any E_a as a divisor, extend the same P,Q regularly at
its generic point, and be étale there over the target plane.

Indeed, these E_a define normalized discrete valuations of L independent
of a chosen model. Their restriction over the indicated target DVR has
ramification index two. If a morphism of smooth surfaces were étale at
that generic point, its local DVR extension would have ramification index
one: the pullback of the target divisor's uniformizer would generate the
source maximal ideal. The displayed order two contradicts this. This
argument handles each restored divisor separately and uses neither global
finiteness nor any target trace pairing. Changing target coordinates by a
polynomial automorphism also cannot repair polynomiality on S0: its inverse
expresses the original P,Q polynomially in the transformed pair.

The fixed-valuation obstruction does not require a full completion theorem.
Its source-admission premise is precisely that the marked E_a is retained
on a proposed extension. The original polynomial Keller hypothesis alone
has not been shown to retain such finite-valued boundary valuations. Requiring
their retention without proof would insert the missing global assertion.

## 4. Disposition and conditional suffix

**Result:** exact source-admission lemma and scoped obstruction to the
explicit polynomial repair. Two substantive variants are complete. The
first admits a full coefficient matrix across affine source prime divisors;
the second restores individual finite-valued boundary divisors while keeping
the common pair, field, complete factors, and marks. Respectively, these
variants restate source polynomiality and force a non-Keller ramified
completion. Neither supplies the missing restriction at infinity.

**First gap:** deduce from an actual whole-plane polynomial Keller pair a
new condition on its omitted finite-valued divisorial valuations, sufficient
to exclude the positive clean defects. The checked source matrices are
regular at affine source divisors, which does not make omitted divisors
retained. Localizing, changing the ambient volume, or testing only the
determinant cannot bridge this implication.

**Surviving conditional suffix:** if a separately proved common-source
boundary theorem gives `ord_p(η_i)≤ord_p(H_i)` at all relevant clean finite
missing branches, the archived identity `Δ=e/gcd(e,I)−1` forces every such
ramification contribution to vanish, contradicting the reviewed positive
lower bound in its stated literal-RNS scope. That boundary theorem remains
open here.

**Nonclaims:** no B0 sign proof, JC2 closure, finiteness of S/R, complete
literal-RNS carrier for the rational control, or universal impossibility of
matrix methods. Closedness, both factors, all four punctures, and full J on
U coexist with the observed positive defects. The polynomial repair fails
full J; these are two separately specified carriers of the same field.

**Next distinct test:** an actual-source theorem controlling the embedded
source volume or full frame at an omitted finite-valued divisorial valuation,
with an explicit reason that affine polynomial admission constrains that
valuation. Any candidate must explain why it excludes the ramification-two
E_a here without assuming E_a is retained or silently replacing the source
volume. Another affine intersection-of-lattices reformulation is exhausted.

The certificate uses exact arithmetic over `Q(i)` with variables `(x,y)`
and `(t,u)`. It checks this control, the repaired model, a polynomial Keller
calibration, and a deliberate nonconstant-J mutation. These finite checks
audit the formulas; the admission lemma and valuation obstruction are proved
above. `freeze.json` records exact input/output hashes and base revision.
No shared state was edited, no claim promoted, and no commit or push made.
