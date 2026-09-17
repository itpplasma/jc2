# R12-06.1 — Polynomial nonproperness components obstruct avoiding lines

2026-09-16. Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
**AUTHOR PROOF / independent review pending.** External structural theorems
are explicitly quoted below. This note does not prove unrestricted JC2.

Write `Phi=(P,Q): A2_C -> A2_C`, `J(P,Q)=kappa != 0`, and let `S` be its
nonproperness set. An affine target line has equation
`alpha*u+beta*v+gamma=0`, with `(alpha,beta)!=(0,0)`.

## 1. The elementary obstruction

**Lemma 1 (polynomial pullback).** Let an irreducible affine plane curve
`Gamma` be the image of a nonconstant polynomial parametrization
`nu(t)=(p(t),q(t))`. If an affine line `L` misses `Gamma`, then `Gamma` is an
affine line parallel to `L`. Consequently, if `Gamma` is not an affine line,
EVERY affine line intersects `Gamma`.

**Proof.** Put `h(t)=alpha*p(t)+beta*q(t)+gamma`. Avoidance says `h` has no
zero in `C`. The fundamental theorem of algebra gives `h=c != 0`. Hence the
whole image lies on `alpha*u+beta*v+gamma=c`. A closed irreducible curve
contained in this affine line is the line. This also follows from surjectivity
of any nonconstant polynomial coordinate on the image line. Conversely, a
nonlinear image makes `h` nonconstant for every `(alpha,beta)!=(0,0)`, so it
has a zero. QED.

The assertion needs neither a generic direction nor a generic target point.
It is stronger than the parabola control: it applies to EVERY nonlinear
polynomially parametrized plane curve, including singular ones.

**Lemma 2 (one place, not necessarily rational).** Suppose the smooth
projective model of an irreducible affine plane curve has exactly one point
outside its affine normalization. An avoiding affine line again forces the
curve to be an affine line.

**Proof.** The restricted linear equation of an avoiding line is a unit on
the curve and hence on its normalization. The divisor of this unit on the
smooth projective model is supported at the unique boundary point. Its
degree is zero, so the divisor is zero. A regular function on a connected
projective curve is constant. The same parallel-line argument applies. QED.

For completeness, a polynomially parametrized curve has normalization `A1`.
Choose a nonconstant coordinate of its parametrization. The parameter `t`
is integral over the coordinate ring of the image, so the parametrization
is finite onto its closed image. It extends to a finite map from `P1` onto
the smooth projective model. That model has genus zero, by Riemann-Hurwitz,
and every boundary point has preimage among the poles of `p,q`, hence among
`{infinity}`. There is a boundary point because the affine curve is not
projective. Thus there is exactly one, and the affine normalization is `A1`.
The initial parametrization need not be birational; none is assumed in Lemma 1.

## 2. The Keller-specific statement

We use the following external inputs, not a new assertion of their proofs.

- **NP-PARAM.** A nonempty nonproperness set of a dominant polynomial plane
  map is a curve whose irreducible components have polynomial
  parametrizations. This is Jelonek's theorem. Chau [C1], introduction and
  Section 2(ii), explicitly states the precise plane version used here.
- **NP-NO-A1.** A component of the exceptional set of a nonsingular polynomial
  plane map cannot be isomorphic to `A1`: Chau [C1], remark after Theorem 1,
  preprint page 6. For a Keller map there are no critical values, so its
  exceptional set there equals `S`.

**Theorem 3 (componentwise incidence for a hypothetical nonautomorphism).**
If `Phi` is a polynomial Keller map and `S != empty`, then every irreducible
component of `S` meets every affine line. In particular, for every `a notin S`
and every component `Gamma`, the radial projection satisfies

    psi_a(Gamma) = P1.

**Proof.** NP-PARAM applies because the Jacobian condition implies dominance.
NP-NO-A1 excludes affine-line components. Apply Lemma 1 to each component.
For `a notin Gamma`, the fibre direction of `psi_a` is exactly an affine line
through `a`, so every direction is attained. QED.

**Corollary 4 (coordinate curves do not repair total avoidance).** Under the
same hypothesis, every component of `S` meets every closed embedded copy of
`A1` in the target plane.

**Proof.** Abhyankar-Moh-Suzuki straightens the proposed target curve by a
polynomial automorphism `T`. Properness is invariant under this target
isomorphism, hence `S_(T o Phi)=T(S)`. The map `T o Phi` is again Keller and
`T(Gamma)` is a component of its nonproperness set. Theorem 3 applies to the
straightened line. QED.

**Logical boundary.** This proves `S != empty => no avoiding line`; it does
NOT exhibit a Keller nonautomorphism. In particular, the universal assertion
"every Keller map has an avoiding line" is not unconditionally refuted: it
remains equivalent to JC2 via Fable 21 Theorem 1.1. What is refuted is the
suggested geometric mechanism of finding an avoiding line while retaining a
nonempty polynomially parametrized nonlinear component. Actual hypothetical
Keller nonproperness geometry has the opposite incidence property.

## 3. Infinity calculation and the correction to Fable 21 Section 3

Take the BIRATIONAL polynomial normalization `nu(t)=(p(t),q(t))` of a nonlinear
curve, and put `d=max(deg p,deg q)`. Its projective extension is given by the
three degree-`d` homogenizations of `p,q,1`, without a common zero. It is
birational, so `d=deg Gamma`. Let `s=1/t` at the unique point over infinity.
For an affine line, let `k=deg h`, with `h=alpha*p+beta*q+gamma` as above.
Lemma 1 gives `1 <= k <= d`. The pulled-back homogeneous linear equation is

    s^d h(1/s).

**Proposition 5 (exact intersection counts).** The finite intersection
multiplicity, summed over branches, is `k`, and the intersection multiplicity
at infinity is `d-k`. In particular it is at most `d-1`, not `d`.

**Proof.** The zero divisor of `h` on `A1` has degree `k`. The displayed
homogeneous pullback has order `d-k` at `s=0`. Birational normalization
computes local branch intersection multiplicities, and the two contributions
sum to `d`. QED.

**Proposition 6 (the tangent).** The unique branch at infinity of a nonlinear
polynomially parametrized curve is tangent to the line at infinity itself.

**Proof.** After interchanging the two coordinates, suppose `deg q=d`.
Let `c` be the ratio of the degree-`d` coefficients of `p` and `q` (allow
`c=0`). Set `r=p-cq`. If `r` were constant, the curve would be a line. Thus
`1 <= k=deg r < d`. In the projective chart where the homogeneous `q`
coordinate is nonzero, use local coordinates

    U=(p-cq)/q,   Z=1/q.

Their orders at `s=0` are `d-k` and `d`, respectively. The leading tangent
direction therefore has `Z=0`, which is the line at infinity. This remains
valid when the infinity point is singular. QED.

Fable 21 Section 3 claimed an equivalence between an avoiding affine line
and having one place at infinity with an affine tangent there. That
geometric characterization is not valid. Lemma 2 gives the correct obstruction
in the one-place case; Proposition 5 gives the actual intersection test.
For the other direction, the hyperbola `uv=1` has TWO places at infinity,
yet `u=0` misses it. Its homogeneous equation is `UV-Z^2`, whose restriction
to `U=0` is `-Z^2`: the entire line intersection is at one of those two
infinity points. Also, ordinary tangency must not be substituted for the
full intersection multiplicity demanded by Bezout.

Chau [C2], Theorem 1 and Corollary 2, gives still more special Keller geometry:
in a suitable source coordinate presentation all component parametrizations
have a common degree ratio and compatible leading coefficients, and `S` has
one projective POINT at infinity. This does not turn that point into one
branch when there are several components, nor change Propositions 5-6 for
any individual component. We do not need [C2] to prove Theorem 3.

## 4. Incidence is an explicit equation, not a dimension heuristic

For `a=(a1,a2) notin Gamma`, lines through `a` are given by

    alpha*(u-a1)+beta*(v-a2)=0,  [alpha:beta] in P1.

On a polynomial parametrization their incidence equation is

    alpha*(p(t)-a1)+beta*(q(t)-a2)=0.

For a nonlinear component every such polynomial is nonconstant, so every
fibre of this incidence family over `P1` is nonempty. Leading-coefficient
cancellation in a special direction only lowers its positive degree. Thus
neither moving `a`, taking a special slope, nor counting parameters in the
family can produce the proposed avoidance while `S` remains nonempty.

## 5. Source audit and precise reuse

[C1] Nguyen Van Chau, *Two remarks on non-zero constant Jacobian polynomial
map of C2*, Ann. Polon. Math. 82 (2003), 39-44; arXiv `math/0408048v1`.
Primary text checked: Section 2(ii), Lemmas 5 and 6(ii), and the remark on
preprint page 6. The PDF remark explicitly concerns a component isomorphic
to a line; it is not a claim that every rational component is excluded.

[C2] Nguyen Van Chau, *Non-proper value set and the Jacobian condition*,
arXiv `math/0305088v1`, Theorem 1 and Corollary 2. Published with title *Note
on the Jacobian condition and the non-proper value set*, Ann. Polon. Math.
84 (2004), 203-210, DOI `10.4064/ap84-3-2`.

[J] Z. Jelonek, *The set of points at which a polynomial map is not proper*,
Ann. Polon. Math. 58 (1993), 259-266. The exact plane parametrization input
was checked in [C1] rather than pretending this note reproduces [J]'s proof.

[AMS] S. S. Abhyankar and T. T. Moh, *Embeddings of the line in the plane*,
J. Reine Angew. Math. 276 (1975), 148-166. We use only the embedded `A1`
straightening form already quoted by Fable 21; [G] in note 02 uses it too.

The checker `check_r12_nonproperness_line.py` tests the polynomial and
homogeneous identities, infinity orders, and the parabola/cusp/hyperbola
controls. It does not prove NP-PARAM, NP-NO-A1, AMS, or geometric realizability
of any proposed nonproperness set.
