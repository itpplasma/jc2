# Constant Jacobian and complete shear with one retained source line removed

30 September 2026. Controller falsification of a proposed extension of the
source-flow mechanism. Consumer W16_SCOPE_ASSEMBLY, existing U3 job
global-obstruction-descent. Independent review pending.

The exact claim tested is: a finite normalizer with a missing affine line,
a complete volume-preserving source shear translating that line, full
constant Jacobian on the source, and a transverse retained branch factor
already contradicts nonproperness. The test retains all these premises but
allows Laurent source functions. It refutes this weakened claim, not the
claim with original polynomial source S=C[x,y]. No JC2 counterexample is
constructed. Its first failed transfer is explicit at the source line y=0.

## Finite normalizer and branch equation

Put T=C[u,c], Y=Spec(T), and define

    P=u+c^2, Q=u*c+(2/3)*c^3, R=C[P,Q].

The full determinant J_(u,c)(P,Q)=u. Moreover

    c^3-3*P*c+3*Q=0, u=P-c^2.

Thus T is finite over R and is its integral closure in C(u,c). The degree
is three: the displayed polynomial is irreducible over C(P,Q), since its
equation is linear in Q with nonzero constant coefficient and primitive;
the quotient C[P,Q,c]/(c^3-3Pc+3Q) is C[P,c].

Remove M={u=0}, and keep X=D(u)=Spec C[u,u^(-1),c]. The restriction
X -> Spec(R) is etale since u is a unit there. Its nonproper curve is

    Gamma={H=0}, H(U,V)=9*V^2-4*U^3.

Indeed the finite completion Y adds exactly M, whose image is the cusp
(P,Q)=(c^2,(2/3)c^3). Its generic points are limits from X escaping every
compact subset of X. Outside that finite image all source fibres are
already contained in X, so the restriction of the finite map is proper.
The cusp is not an affine line: its gradient vanishes at the origin.

The complete pullback of the branch equation is

    H(P,Q)=-u^2*(4*u+3*c^2).                      (B)

The first factor is missing, with multiplicity two. The second factor is
retained on X and has nonzero c-derivative 6*c at its generic point.

## Original Laurent coordinates and the complete source flow

On X use the unchanged coordinates

    x=u^(-2)+u*c, y=u,
    u=y, c=(x-y^(-2))/y.

These identify its WHOLE source ring with S'=C[x,y,y^(-1)], not C[x,y].
Since J_(u,c)(x,y)=-u, the full source Jacobian is

    J_(x,y)(P,Q)=-1.

This holds identically on the whole Laurent source. The derivation

    D=partial_c=y*partial_x

is locally nilpotent on T and on S'. Its action is (x,y)->(x+t*y,y)
on X and (u,c)->(u,c+t) on Y. It preserves dx wedge dy=-u*du wedge dc,
translates the missing line, and crosses the retained factor in (B).
The boundary map is the identity A1_c -> M. Surface and cover fields
are identical in this model. No reciprocal-chart index is identified
with these coordinates, and no actual whole reciprocal-chart adapter
from an original polynomial plane is asserted.

The unweighted source/target primitive difference is exact on X too:

    x*dy+P*dQ=dG,
    G=-1/u+(2*c*u^2+3*P*Q)/5.

This follows by direct differentiation; its exterior derivative is
dx wedge dy+dP wedge dQ=0. Thus the full constant determinant, a complete
source shear, and this exact primitive do not repair the omitted line.
No assertion about all weighted target moments is made.

## The precise global polynomial failure

In the original coordinates,

    P=y+(x/y-y^(-3))^2,
    Q=x-y^(-2)+(2/3)*(x/y-y^(-3))^3.

The y=0 valuation on C(x,y) gives nu(P)=-6 and nu(Q)=-9. Both outputs
therefore fail membership in the original polynomial source C[x,y].
Their poles are on the retained source coordinate line that the model
deleted. The full constant Jacobian identity holds despite those poles.
Also ker(D on S')=C[y,y^(-1)], and S' has nonconstant units y^n; these
are explicit differences from the actual plane-source contract.

A polynomial automorphism of the original source cannot remove the
membership failure: it preserves C[x,y] in both directions. Neither can
a polynomial target automorphism make both outputs polynomial in x,y,
because its polynomial inverse would then make P and Q polynomial too.
No claim is made about arbitrary noninvertible target substitutions.

## Consequence for the next discovery step

This is an exact scoped no-go for the weakened structural consumer, with
nonempty boundary, finite normalizer, moving complete shear, a cusp target,
transverse retained support, and the full unit Jacobian. It is stronger
than a finite-jet or nonconstant-Jacobian control for that weakened claim.
It does not refute a producer using the whole original plane source.

The remaining proposed implication must use extension across the original
retained coordinate line, or another premise that this Laurent source
violates. No argument presently makes that extension follow from the flow.
The prior integral-coordinate attempt also remains blocked: regularity of
a coordinate and generic fibre finiteness do not by themselves exclude
exceptional fibres with extra missing components. Neither block is a
theorem that a plane breakthrough is impossible. JC2 and U3 remain open.
