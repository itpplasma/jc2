# Normalization rigidity: complete proof and branch audit

Status: unreviewed worker proof candidate, for fresh independent Luna review.
Job: `VALUATIVE_DYNAMICS/normalized-curve-collision/normalization-basechange-proof`.
No mathematical status is promoted by this artifact.

## Exact claim

Let F:A²_C→A²_C be polynomial and étale, let C be an irreducible reduced
closed curve with normalization Cν≅A¹_C, and let D be the reduced Zariski
closure of F(C). The induced map h:Cν→Dν is finite étale and is an
isomorphism. In particular Dν≅A¹_C.

**A normalization isomorphism does not imply that C→D is injective.**
Distinct normalization parameters can remain distinct on Dν while mapping
to the same singular point of D. The assertion compares normalizations,
not the equivalence relations defining their singular quotients.

The claim remains true if F is only assumed étale at every point of C.
The entire source curve, including every finite normalization parameter,
is still required. The proof of this precise refinement is given below.

## Complete proof

1. **Existence and finiteness of h.** Choose the actual normalization
parametrization γ(t)=(a(t),b(t)), with a,b∈C[t], and write
Fγ=(p(t),q(t)). At least one of p,q is nonconstant: otherwise the
positive-dimensional curve C lies in one fibre of the quasi-finite F.
Relabel to make p nonconstant. Put A_D=C[p,q]⊂C[t]; this is the coordinate
ring of D. If c is the leading coefficient of p, the monic equation
c⁻¹(p(T)−p(t))=0 shows that t is integral over A_D. Thus C[t]=A_D[t]
is a finite A_D-module, and A¹→D is finite and surjective.

Let A_D^nor be the integral closure of A_D in Frac(A_D). The field
inclusion Frac(A_D)⊂C(t) embeds A_D^nor into C[t]: its elements are
integral over A_D, hence integral over C[t], and C[t] is integrally
closed. This produces h. Any finite A_D-module generating set of C[t]
also generates it over the intermediate ring A_D^nor. Hence h is finite;
the integral inclusion gives surjectivity. Normalization of a finite-type
affine curve over C is finite, so Dν is a smooth affine curve.

2. **The whole pullback is reduced and all its components dominate D.**
Use the scheme-theoretic pullback E=A²×_{A²}D. Its map f:E→D is étale,
by base change. It is reduced, since an étale scheme over a reduced
scheme is reduced; thus it agrees with the author's E=F⁻¹(D)_red.
For an algebraic check, the affine coordinate ring B_E is flat over the
domain A_D, hence injects into B_E⊗_{A_D}Frac(A_D). The latter is an
étale algebra over a field, hence a product of finite separable field
extensions and reduced. Therefore B_E is reduced.

Every irreducible component Z of E dominates D. Indeed, remove the
other finitely many components to obtain a nonempty open subset of E
contained in Z. Its image is a nonempty open subset of D because étale
maps are open. Since D is irreducible, that image is dense. E is pure
of dimension one, and C is a closed irreducible curve inside E; hence
C is one of its irreducible components.

3. **Normalize before selecting the component.** Form

    N = E ×_D Dν,        π:N→E,        g:N→Dν.

The map π is finite, being a base change of the finite normalization
Dν→D. The map g is étale, so N is smooth over C and therefore normal.
Let V=D_reg. Over V the normalization Dν→D is an isomorphism, and so
π is an isomorphism over E_V. This open subset is dense in every
component of E by step 2. There are no extra components of N over the
finite singular set of D: the same open-map argument applied to g
shows that every component of N dominates Dν. Therefore π is finite
and birational on every component, with precisely one generic component
above each component of E. A finite normal scheme with this common total
ring of fractions is the normalization of E. Consequently N=Eν.

In a Noetherian normal scheme the irreducible components are disjoint
and open and closed. Select now the component N_C lying over C. Its
finite birational map to C identifies N_C with Cν. The restriction
g|N_C is étale because N_C is open in N; it is precisely the map h
constructed in step 1, by agreement on the generic point and separatedness.
Thus h is étale. This argument retains all branches of E, normalizes
them all, and selects C only afterward. It never calls C an open
component of the unnormalized E.

Notice the distinct finiteness statements: π:N→E is finite by base
change; g:N→Dν need not be finite. Finiteness of its selected component
h was proved separately in step 1.

4. **Rationality and exactly one infinity point.** Let Dbar be the
smooth projective completion of Dν. The nonconstant map h extends to
a nonconstant map hbar:P¹→Dbar; a rational map from a smooth complete
curve to a proper curve extends across its finitely many missing points.
This map is finite and surjective. Riemann–Hurwitz in characteristic zero
gives

    −2 = deg(hbar)·(2 genus(Dbar)−2) + total_ramification.

The ramification term is nonnegative, so genus(Dbar)=0 and Dbar≅P¹.
The finite set T=Dbar\Dν is nonempty because Dν is a positive-dimensional
affine curve. Since h(A¹)⊂Dν, all preimages under hbar of points in T
belong to the singleton {∞}. Every point of T has a preimage by
surjectivity, and different points have disjoint fibres. Hence |T|=1.
Therefore Dν≅A¹. This argument does not discard any infinity point.

Equivalently, once rationality is known, two distinct omitted points
would supply a nonconstant unit on Dν; its injective pullback to C[t]
would be a nonconstant unit, impossible. The author’s unit argument is
valid provided rationality has first been established.

5. **Degree one.** Under the two A¹ identifications h is a nonconstant
polynomial r(t). Its étaleness says r′ has no zero in C. Thus r′ is a
nonzero constant, and characteristic zero gives r(t)=αt+β, α≠0.
This proves the claim.

## Exact scope of étaleness

Suppose F is polynomial and étale at every point of C, with no assumption
away from C. Let U be its étale locus, so C⊂U. Repeat steps 2–3 with
E_U=U×_{A²}D. It is still a reduced curve étale over D; C is still a
closed irreducible component, because C was closed in A² and U contains
all of C. Its full normalization component is still the entire Cν,
not a punctured open subset. The same normalization/base-change proof
makes h étale. Step 1 still applies to the polynomial parametrization
of the complete C: étaleness at its points rules out a positive-dimensional
fibre containing C. Steps 4–5 are unchanged. Thus this is an immediate
valid refinement, not a claim that global étaleness can be inferred from
curve behavior.

For example G(x,y)=(x,xy²+y) restricts to the identity on C={x=0}, and
J_G=1+2xy equals one everywhere on C. It satisfies this refined lemma
on the whole fixed curve although G is not étale on the whole plane.
Normalization rigidity on an orbit therefore cannot by itself detect
Jacobian defects away from that orbit.

## Independent controls

These are exact hand-checkable geometric oracles, not checks that the
repository state matches this proof.

* **Required negative oracle, over C.** Let F₀(x,y)=(x²,y) and C={y=0}.
  Then Cν=Dν=A¹, and h(t)=t² has degree two. The failed hypothesis is
  exactly J_F₀(0,0)=0, with h′(0)=0. Here E is already smooth, and
  normalization alone does not restore étaleness. Removing t=0 makes
  t²:C*→C* finite étale of degree two; that removes a required finite
  parameter and also violates the A¹-normalization hypothesis.
* **Positive singular-curve oracle.** Let F₁(x,y)=(x,y+x²) and
  C={y²=x³}, with normalization γ(t)=(t²,t³). The image parametrization
  is (t²,t³+t⁴), and its function field contains
  t=((t³+t⁴)−(t²)²)/t². Its integral closure is C[t], so h(t)=t.
  J_F₁=1. The vanishing of γ′ at zero is harmless: ramification of a
  singular parametrization is different from ramification of h.
* **Deliberately mutated characteristic.** In characteristic p>0 the
  entire map (x,y)↦(x^p−x,y) has Jacobian −1. On the x-axis its induced
  normalization map is finite étale of degree p. This breaks only the
  characteristic-zero conclusion in step 5 and confirms that the base
  change argument alone cannot give degree one in arbitrary characteristic.

### Explicit reducible étale pullback and every branch

For this local-algebra control only, use X={x≠0}, Y={u≠0}, and the
étale map (x,y)↦(u,v)=(x²,y). Let

    D: v²=u(u−1)²,             Dν=C*,
    ν_D(s)=(s²,s(s²−1)),       s≠0.

D is irreducible: u is not a square in C(u). Its normalization is as
displayed because s is integral (s²=u), lies in its fraction field
(s=v/(u−1)), and C[s,s⁻¹] is normal. D has a node at (u,v)=(1,0),
with the two normalization parameters s=1 and s=−1.

The full pullback is

    E=E_+∪E_−,     E_±: y=±x(x²−1),     x≠0.

Its two components meet at (x,y)=(1,0) and (−1,0), with distinct slopes
±2 at each meeting. Thus neither component is open and closed in E.
The full normalization base change has coordinate ring

    C[x,x⁻¹,s,s⁻¹]/(x²−s²)
      ≅ C[x,x⁻¹] × C[x,x⁻¹],

where the two factors have s=x and s=−x. The factors are comaximal
because (s+x)−(s−x)=2x is a unit. Each resulting open-and-closed
component maps isomorphically to Dν. Above the two crossing points of E
there are all four pairs (x,s)∈{1,−1}². No finite branch was lost.
This is a control of component selection, not an entire-plane Keller
counterexample: the ambient map was restricted to x≠0.

## Audit outcome, predecessor, and remaining boundary

There is no invalid implication in author lemma A after spelling out
the density/no-extra-component argument in step 3 and supplying
rationality before the unit argument in step 4. These are completed
justifications, not unresolved hypotheses.

The archived predecessor, read at exactly
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:research/keller-iteration-discrepancy-20260909.md`,
final section “A bounded curve repair and its own endpoint”, proves
a(C)=r·a(F(C)) and only eventual r=1 along an orbit. The present argument
gives r=1 at every step. It does not overturn the archived warning that
growth of plane-coordinate degree does not force growth of r.

Conditional suffix: for every actual whole-plane étale F and every
such C, all forward closed images C_n have normalization A¹ and all
successive normalization maps have degree one. This follows inductively
from the proved lemma. No collision, finite orbit, conductor upper bound,
injectivity of a singular curve map, or ambient inverse follows.

The first remaining bridge outside this lemma is a producer of actual
distinct-point identifications, or another global restriction, on the
same unrestricted Keller source. The next distinct mathematical test is
whether the off-diagonal fibre product of F meets C_n×C_n for an actual
specified orbit; normalization rigidity alone supplies no such meeting.
The conductor identity and collision forcing are other workers’ scopes.

Inputs and exact hashes are frozen in `evidence-freeze.json`. Since the
author proposal and its freeze file were untracked, `input-evidence.patch`
includes their full new-file additions: the empty ordinary tracked diff
was not misrepresented as their complete evidence patch. No external
literature novelty claim is made. Fresh independent review is required
before controller promotion.
