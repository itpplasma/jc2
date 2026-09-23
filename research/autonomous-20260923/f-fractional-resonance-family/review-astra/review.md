# Independent review: fractional polar resonance family

23 September 2026. Fresh independent Astra review; reviewer did not author the proof.

**VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.**
**FIRST BAD BRIDGE: none.**

## Frozen scope

Base commit `1a5f2e1be86ea01ae17d5fbd68f51a48a1358064`. The ordered concatenation
of new-file binary patches for `proof.md`, `check_ambient.py`, and `check.log`
has SHA-256 `62a050d14ab902df28068eccb77b099e3d2c86d020c9b9c813d3fb39d012d97f`.
I verified this before and after reconstruction, immediately before writing.
Read PLAN F, the registry/atlas entries, the scoped dependency tree, both
exact predecessor proofs and independent reviews, the hostile submersion,
and the three-dimensional normalization control.

For every integer k>=3 and every polynomial h over C, the literal function
F=x^(3k)+x^(3k-1)w+w²+x+h(z) on z²=1+4x²w has an actual critical point,
indeed one with x nonzero. Thus it has no regular nonzero-constant Poisson
mate. The proof establishes this stronger critical-point assertion even
at degrees where the predecessor only excluded rational mates.

## Reconstruction of the complete polar

The surface is smooth: the gradient of its defining equation cannot vanish
on it. On x nonzero, x,z are coordinates, and direct differentiation gives
F_x=D/x and F_z=h'(z)+z A_w/(2x²), with the stated D.
D has constant nonzero leading coefficients in each variable, so both
coordinate projections are finite on every reduced curve component.
Neither coordinate can be constant, since either specialization leaves a
nonzero polynomial in the other coordinate. The monic quadratic z extension
has components dominating the base curves. On each complete normalization,
x is nonconstant and has a pole; mutual integrality forces both x and w
to have poles at any infinity place. Finite x,w imply finite z.

The only finite omissions have x=w=0 and z=±1. At these points A_x=1,
A_w=0 and dz=0, hence dF=dx. On every branch above such a point, w is a
nonzero rational function vanishing there: D(x,0)=mx^m+x excludes a w=0
component. The identity R=z A_x/(4xw) gives a pole of order
ord(x)+ord(w)>0. Polynomial h'(z) is regular and cannot cancel it.
There are no other finite omissions.

With a=m-3, the quadratic discriminant is
 a²x^(2m-2)+16m x^m+16x.
Expanding its square root in C((x^-1)) gives the two distinct roots
 w_+=(a/4)x^(m-1)+lower terms,
 w_-=-Kx+(4K²/a)x^(3-m)+O(x^(2-m)), K=m/a.
This independently verifies the coefficients and exhausts infinity roots;
quadratic z lifts exhaust all places upstairs, even for reducible curves.
On the plus branch R has exponent (3m-5)/2, versus
(d-1)(m+1)/2 for h'. Equality requires d=4-8/(m+1), strictly between
3 and 4. On the minus branch R has exponent m-3/2, versus
3(d-1)/2, giving the unique possible degree d=2k. These are positive
R exponents, so constants and h=0 also give poles.

## Resonant coefficient and parity

For d=2k, write h'=zP(s)+Q(s), s=z², L=k-1. The top coefficient of
T=x^(m-3)/2+w/x²+P(s) cancels only for
p_L=-1/(2(-4K)^L). On the minus branch,
s=1-4Kx³+4C x^(5-m)+O(x^(4-m)), C=4K²/a.
The polynomial P(1-4Kx³) has no negative powers. In its Taylor correction,
only the leading monomial of P' times 4C x^(5-m) can contribute x^-1:
3(L-1)+5-m=-1. Lower monomials give exponent at most -4, while the
quadratic correction has exponent at most 1-m. Thus the x^-1 coefficient
is LC/(2K)=2K/3; adding w/x² gives exactly -K/3, nonzero.

The controller also supplied an alternative identity after review began;
it is consistent with this reconstruction: set u=-w/(Kx), so
m x^m(1-u)=4K²x²u²-x. For the maximally tuned polynomial
P0(s)=-(1/2)((1-s)/(4K))^L, the same coefficient is
(2K²/m)L-K=-K/3. The proof does not require this alternative.

Here s,w,T have integer Laurent exponents in x. Since s has leading
exponent 3, z is x^(3/2) times an integer Laurent unit. Equivalently,
in the ramified local parameter x^-1/2 the exponents of zT are odd and
those of Q(s) are even. They cannot cancel on either choice of z lift.
If any term of T above x^-1 survives, its highest exponent already
produces a pole; otherwise the nonzero x^-1 term produces exponent 1/2.
Consequently every infinity place remains a pole even at exact resonance.

On each complete normalized component F_z is a nonzero rational function
with poles, hence has zeros by degree zero of a principal divisor. All
omissions are poles, so a zero lies over the actual x-nonzero chart.
The chart function is regular there; its zero on the normalization maps
to a genuine zero even over a singular polar point. D=0 gives F_x=0.
A critical point makes every regular Poisson bracket with F vanish there.
No nondegeneracy assumption is needed for this last implication.

## Exact evidence, controls, novelty, and limits

Ran `timeout 120 python3 research/autonomous-20260923/f-fractional-resonance-family/check_ambient.py`.
Exit code zero. The coordinate control is critical-free; the quadratic,
k=3 constant, k=3 degree-five, and tuned k=3 and k=4 cases all have
interior critical points. The checker uses the ambient relation, all three
Jacobian minors, and x*t-1 saturation over Q; proper ideals have complex
zeros by Nullstellensatz. This is an independent behavioral oracle,
not a restatement of the polar characterization. These are finite cases.

An additional direct exact check, requiring no Groebner calculation, works
for every k: choose h=z²/4, x=1,w=-1,z²=-3. The surface relation holds,
and grad(F)=(2,-1,z/2)=grad(z²-1-4x²w)/4. Thus all ambient minors vanish.
This corroborates the actual carrier and low-degree strengthened assertion,
without purporting to verify all h computationally.

The predecessor hostile output x+x^5w²+h(z) is critical-free, but lacks
both constant extreme coefficients and remains outside this family. The
coordinate control F=x is also outside. The proof uses this specific
surface relation and complete curves, not a dimension-free normalization
claim about the three-dimensional Keller control.

Relative to the two reviewed predecessors, the new scope closes the
exceptional leading-coefficient hyperplane at d=2k for this infinite
explicit family, with all lower coefficients unrestricted; nonresonant
middle degrees are also covered. Historical priority and equivalence
under arbitrary surface automorphisms were not assessed. No arbitrary
surface-output normalization, unrestricted bracket-pair exclusion,
rational-mate exclusion inferred solely from criticality, or JC2 conclusion
is established. The actual carrier is this surface throughout; the
surface-to-plane construction is only a conditional consumer.

REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: entire stated proof passes.
UNNECESSARY DEPENDENCIES: VL-B and general finite-resonance machinery are
not required for this direct all-degree critical-point proof.
REOPENING CONDITION: a concrete defect or changed decisive input.

Only this review file was written. No authoritative status, proof, checker,
or frozen log was edited; no commit or push was made.
