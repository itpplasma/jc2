# Retained branch support crossed by the source shear

30 September 2026. Controller candidate for the existing global-obstruction-descent
job. This supplements the frozen source-flow lemma; it supplies a necessary
support condition, not a U3 producer. Independent review pending.

## Target curve and source equation

Keep an actual positive-coordinate R-type chart from result.md and its complete
source derivation delta=y^a partial_x, with (a+1)r>=e_chart. Let F=(P,Q) be
the original plane Keller map, J(P,Q)=kappa in C*, with literal R=C[P,Q].
Let Gamma be the target image of the missing prime M, and let H(U,V) be its
irreducible equation. Assume the established actual-source adapter: Gamma is
an irreducible component of the nonproper value set of F. Put h=H(P,Q) in S.
Algebraic independence makes h nonconstant and nonzero.

The assertion is

    delta(h) is not in h*S.                         (D)

The extended action preserves M and its ideal, as proved in result.md.
Equation (D) says that it cannot also preserve the entire retained source
preimage of Gamma. More precisely, some irreducible factor b of h satisfies
b not dividing delta(b). Its curve lies in the original source X, and the
flow crosses that curve at its generic point. No target derivation is assumed.

## A horizontal pullback forces an affine line

First prove an elementary statement without any chart hypothesis. If F is a
plane Keller map, H irreducible, and

    H(P(x,y),Q(x,y))=g(y), g nonconstant,

then Gamma={H=0} is a smooth curve isomorphic to A1, and g has simple roots.

For a root b of g, the map x -> F(x,b) has image in Gamma and is nonconstant:
its derivative is the nonzero x-column of the everywhere invertible dF.
The induced inclusion C[Gamma] -> C[x] is finite. Indeed one of the two
coordinate polynomials is nonconstant, and its equation makes x integral
after division by its constant leading coefficient. The image is therefore
all of Gamma.

Differentiating H(F)=g(y) gives

    (H_U(F),H_V(F))*dF=(0,g'(y)).

If g'(b)=0, both partial derivatives of H vanish at every F(x,b), hence on
Gamma by surjectivity. Irreducibility implies H divides both partials; their
smaller degrees imply that both are zero polynomials, contradicting the
nonconstant H in characteristic zero. Thus g'(b)!=0. The same displayed
identity makes the gradient of H nonzero at every F(x,b). Surjectivity proves
that Gamma is smooth everywhere.

To identify the curve, complete it to a smooth projective curve Gamma_bar.
The finite polynomial parametrization extends to a nonconstant morphism
P1 -> Gamma_bar. Riemann-Hurwitz gives genus(Gamma_bar)=0. Every preimage
of Gamma_bar minus Gamma must be the single point infinity of P1, since
the affine source maps into Gamma. Surjectivity leaves exactly one such
boundary point (there is at least one because Gamma is an affine curve).
Consequently Gamma is P1 minus one point, hence A1. This argument uses no
assumption that F itself is finite.

## Proof of the support assertion

Suppose delta(h)=h*f for some f in S. If deg_x(h)>0, the nonzero polynomial
y^a partial_x(h) has x-degree deg_x(h)-1, whereas any nonzero h*f has
x-degree at least deg_x(h). This is impossible. If deg_x(h)=0, delta(h)=0
already. Thus the proposed divisibility forces h=g(y).

The preceding lemma gives Gamma isomorphic to A1. Chau's affine-line
component obstruction then contradicts the nonzero constant Jacobian.
This proves (D). To extract a retained factor, write h as a product of its
irreducible factors with their multiplicities. If every factor b divided
delta(b), then the product rule would give h dividing delta(h). Therefore
at least one retained factor has the asserted transverse source flow.
This argument does not need a claim that h is reduced.

The precise imported theorem is Nguyen Van Chau, "A note on singularity
and non-proper value set of polynomial maps of C^2," arXiv:0710.5212v1,
27 October 2007, printed page 3, paragraph after (1.4), with Theorem 1.2
and its proof in section 5 (printed page 7). It states that a nonconstant
polynomial plane map with an affine-line component in its nonproper value
set has a singularity. The hypotheses used here are a polynomial plane
map, an actual nonproper component, and its established isomorphism to A1.
It requires neither an injective missing parametrization nor q=1. The local
primary copy is literature/chau-arxiv-0710.pdf; its hash is in the freeze.
Primary link: https://arxiv.org/abs/0710.5212v1.

## Target descent failure in the existing control

The frozen non-Keller family in result.md also gives a uniform exact test
against assuming delta(R) subset R. Put k=s^2*t+1 and delta=partial_s.
Then delta(P_m)=15*k^2-18*k+4. At s=0, (P_m,Q_m)=(0,t) and delta(P_m)=1.
If delta(P_m)=A(P_m,Q_m) for a polynomial A, then A(0,V)=1 identically.
Hence A(P_m,Q_m)-1 is divisible by P_m. On k=0, however, P_m=0 while
delta(P_m)=4. This is a contradiction for every m>=1. It uses actual
source points and the literal target ring, not a numerical membership test.

## Remaining global obligation

Before, the reviewed source flow supplied only preservation of the missing
divisor. After, full Kellerness plus the published line-component theorem
forces a nonzero transverse defect on retained branch support. The assertion
is uniform over the positive-coordinate sector, with no degree or delay cap.
It adds a support constraint, not a contradiction: retained factors are
allowed to be transverse, and no theorem makes their defect vanish.

The general horizontal-pullback observation and the imported line obstruction
are not claimed as new literature. The chart-specific use is an adapter for
the source-flow lemma. There is no new integrality producer, character,
selector, B-type exclusion, or decrease toward a completed global reduction.
JC2 and the existing U3 obligation remain open. Any further use must retain
the crossed source factor and explain why full Kellerness forbids its defect;
preservation of M alone does not supply that explanation.
