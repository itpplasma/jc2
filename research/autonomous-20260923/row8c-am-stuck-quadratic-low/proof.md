# The marked (14,21) AM-stuck cell is impossible

23 September 2026. AUTHOR-PROOF; independent review pending.
Owner: row8c_am_stuck_quadratic_low. Carrier: the original plane C[f,u].

## Claim and scope

Assume the original marked bb2/NQ plane chart with
y'=f^5u+beta(f), arbitrary lawful beta reduced to degree below five,
the reviewed monomial N valuation v_N(f,u)=(4,-19), E2 identity
-v_E2(S)=deg_u S, and the reviewed twig intersection equations.
Suppose P,Q are polynomial on this SAME plane, regular at the SAME
free missing prime M, have E1 poles (2,3), and have nonzero constant
Jacobian. Then it is impossible that

    in_N P = alpha f^6 u^2,  in_N Q = beta0 f^9 u^3,
    alpha beta0 != 0.

Thus the first proposed proper-power AM-stuck cell with node poles
(14,21) and root f^3u is excluded within this marked chart. This is
not all AM-stuck cells, not a universal chart-production theorem,
and not unrestricted JC2. In fact the proof only needs P's stated
N form and the E1 (2,3) corner; it imposes no extra mate-degree bound.

Removed hypothesis relative to the reviewed joint-mate quadratic
theorem: B(0)!=0. Here N forces B(0)=0, so that theorem cannot be
applied unchanged. New information: A has exact order six at zero,
forcing a distinct simple root of its square root. That root is the
decisive obstruction. First checkpoint: rule out cubic u-degree using
the corrected E1 square face, before making a quadratic assumption.
Consumer: the reviewed AM1 proper-power residual.

## 1. Exact reduction to a quadratic

For P let m0=ord_M P>=0 and let z_i>=0 be its horizontal zero
intersection numbers with E_i. The reviewed twig equations give

    p2 = p1+m0+z1,
    pN = 3p1+7m0+7z1+4z2+z3.

Here p1=2 and pN=14, hence m0+z1<=1 and
deg_u P=p2<=3. The displayed N form contains u^2, so the degree
is at least two. These equations retain every corner defect.

In the corrected E1 chart

    f=z^-1, u=z^3 lambda-z^5 beta(z^-1),

write P=z^-2 p(lambda)+higher z powers. The reviewed leading-form
Jacobian calculation gives p^3 proportional to q^2, where q is the
nonzero Q face; hence p is a nonzero scalar times a square. Regularity
of P at the free blow-up lambda=l+zw implies p has a zero of order
at least two at l. (A constant or simple-zero face would leave a
negative z power, with the simple-zero coefficient of w uncancellable.)

If deg_u P=3, write its cubic coefficient D(f). Since every monomial
has N weight at least -14, ord_0 D>=ceil((57-14)/4)=11.
The coefficient of lambda^3 in the E1 substitution is exactly
D(z^-1)z^9; the E1 pole bound gives deg D<=11. Thus D=d f^11,
d!=0, and p(lambda) has exact degree three. No lower u power can
cancel this lambda^3 coefficient. This contradicts p being a square.
Therefore

    P=A(f)u^2+B(f)u+C(f).

Now p has degree at most two and a double zero at l, so it has exact
degree two. Its lambda^2 coefficient is A(z^-1)z^6; the pole bound
and nonzero quadratic face give deg A=8. The exact N form gives
ord_0 A=6. No removal of beta's low-degree terms was used.

## 2. The Jacobian forces A to be a square

Write n=deg_u Q and q_n for its leading coefficient. For n>=1,
the coefficient of u^(n+1) in J(P,Q)=k is

    n A' q_n - 2A q_n'=0.

Thus q_n^2/A^n is a nonzero constant. If n is odd, all root
multiplicities of A are even. If n=2m is even, q_n=c A^m;
subtract cP^m from Q to lower its u-degree, preserving polynomiality
and the constant Jacobian. Repetition cannot finish at degree zero:
then J(P,q0(f))=-(2Au+B)q0' cannot be a nonzero constant.
It therefore reaches odd degree and proves A=a^2 for polynomial a.
Since deg A=8 and ord_0 A=6,

    a=d f^3(f-r), d!=0, r!=0.

In particular a has a simple root at r. The following lemma suffices;
no inference concerning the repeated root at zero is required.

## 3. Simple-root obstruction for a quadratic polynomial with a mate

Lemma. If P=a(f)^2u^2+B(f)u+C(f), with a,B,C polynomial over C,
and a has any simple root r, then no polynomial Q has J(P,Q)=k!=0.

Proof. Set t=P, v=au+B/(2a), and R=C-B^2/(4a^2). Then
v^2=t-R. The variables f,t are algebraically independent, and t-R
is not a square in C(f,t), since it has a simple zero as a rational
function of t. Substituting u=(v-B/(2a))/a into the polynomial Q
and reducing v^2=t-R yields the unique expression

    Q=E(f,t)+vS(f,t), E,S in C[f,a^-1,t].

Along a generic P fibre, dQ/df=-k/(2av). Differentiation and linear
independence of 1,v give E_f=0, hence E in C[t], and

    (t-R) S_f - (R'/2) S = -k/(2a).                 (*)

In particular S!=0. As S is polynomial in t, write
S=sum_{j=0}^N s_j(f)t^j with s_N!=0. The coefficient of t^(N+1)
in (*) is s_N'=0, so s_N is a nonzero complex constant.

If B(r)!=0, the equation a^2u^2+Bu+C=t has a formal solution
u0 in C(t)[[f-r]], by recursion with invertible linear coefficient
B(r). The original polynomial Q(f,u0) and E(t) are regular there,
while v=au0+B/(2a) has a simple pole. Thus S has a zero at r
as an element of C(t)(f). Expanding its coefficients in f-r and
using the algebraic independence of t shows that every s_j is
regular and vanishes at r. This contradicts the nonzero constant s_N.

If B(r)=0, simplicity of r in a makes B/a and R regular at r.
Over K=C(t), t-R is a unit at r. If S has a pole of order j>0,
the term (t-R)S_f has exact pole order j+1, whereas R'S/2 has
pole order at most j. The right side of (*) has pole order one,
which is impossible. If S has no pole, the entire left side is
regular, again contradicting the right side's simple pole. This
exhausts the alternatives and proves the lemma.

Applying the lemma to the root r in section 2 proves the claim.

## Controls, applicability, and provenance

The bb2 model P=g^2,Q=g^3, g=f^4u-lf, is AM-stuck but has N
poles (6,9), not (14,21), and Jacobian zero. Its quadratic square
root is f^4, which has no simple root. It does not contradict the
new obstruction. Coordinate examples P=u or P=u^2+f have Keller
mates; they fail respectively the quadratic degree or nonconstant
square-root hypothesis. The obstruction uses the full polynomial mate equation, not merely
the absence of critical points of P.

Unlike the primitive-form AM1 argument, this proof treats proper
powers (2,3) with neither exponent dividing the other. It does not
import the already closed z=(0,3,1) primitive case. Unlike a raw
E1-ray argument, it uses the corrected lambda and arbitrary beta;
all corner contributions remain in the nonnegative z_i terms.

The dimension-two inputs are surface twig intersections and the
two-variable constant-Jacobian differential on a quadratic generic
fibre. The three-dimensional control in docs/control-normalization.md
does not supply either structure and is not asserted invertible.

No computation or quoted external theorem is load-bearing. The proof
is exact and covers all polynomial mate degrees. Source applicability
is explicitly conditional on the original marked chart and its
reviewed twig/valuation data; no surrogate chart is transferred to
an arbitrary residual source.

Source dossier at the base in freeze.json:
- bb4-r8c-am-reduction-twig/proof.md and review-opus/review.md:
  reviewed AM1(a)-(c), twig equations, open proper-power residual;
- row8c-e1-face-low/proof.md and review-luna/review.md:
  corrected E1 square/cube face and E2 valuation, arbitrary beta;
- row8c-joint-mate-low/proof.md and review-luna/review.md:
  exact quadratic-field decomposition; its B(0)!=0 theorem is not
  applied to this cell;
- bb2-r8c-A-morrow-ramanujam/proof.md: explicit hostile J=0 model;
- PLAN.md, frontier-index, repo-atlas, results-registry, mathematical
  source-transfer contract, and the three-dimensional control.
