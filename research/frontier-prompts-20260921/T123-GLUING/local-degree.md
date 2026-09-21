# Exact local degrees without primitive retained branches

21 September 2026. Astra author proof; independent review PENDING.
This is a local analytic theorem, not a Keller counterexample or a source
reconstruction theorem. All surface degrees below are finite-map degrees.
The analytic-equisingular extension is proved in `topological-transfer.md`.

## L. Smooth critical-axis degree theorem

Let F:(C^2,0)->(C^2,0) be finite, with critical divisor exactly
(e-1)M, where M is smooth and e>=2. Suppose its reduced discriminant is
D={v^a=u^b}, with coprime integers 2<=a<b. Let f>=1 be the degree of
M->the normalization of D. No assumption is made about the degrees of
ANY retained components of F^{-1}(D). Then its local degree is

    N = e*f^2*a*b / (f*(a+b)-1).                         (L)

### Proof: lift the circle, including its finite period

The circle action (u,v)->(exp(ia theta)u,exp(ib theta)v) preserves D and
small balls. Choose a proper finite representative F:V->B, with the
origin the unique point over zero, shrinking both representatives.
Its restriction away from F^{-1}(D) is a finite unbranched cover. Lift
the paths of this circle action, starting at the identity. The uniqueness
of path lifting gives an R-action on this cover. At theta=2pi it is a
deck permutation of a finite cover; consequently some positive integer
multiple 2pi m acts identically.

For every theta the lift is holomorphic off the divisor. Its coordinate
functions extend holomorphically across that divisor: over a relatively
compact target neighborhood their values remain in the compact inverse
image under the proper finite map. The removable-singularity theorem on
the smooth source applies to these locally bounded functions. Extending
the inverse in the same way gives an automorphism germ. The extensions
remain continuous in theta (on compact sets, use bounded holomorphic
extension and uniqueness), and satisfy the group law by equality off the
divisor. Thus this is a holomorphic compact-circle action fixing zero,
with period 2pi m. It preserves M, the unique critical component.

Normalize a coordinate t on M so that F|M=(t^{fa},t^{fb}). This is
possible because its normalization parameter has the form t^f times a
unit admitting an analytic fth root. The lifted R-action on M is
necessarily t->exp(i theta/f)t, by continuity at theta=0.

Average a defining function of M against the normal character of the
circle, and average a tangent coordinate against its tangent character.
Their linear terms are nonzero independent eigenvectors; hence the
resulting functions are analytic coordinates (s,t), with M={s=0}.
In these coordinates the action has rational weights (w,1/f); rationality
follows from its finite period. Write J_F=s^{e-1}U, U(0)!=0.
Differentiating equivariance and comparing characters at zero gives

    (e-1)w = a+b-w-1/f,
    w = (f*(a+b)-1)/(e*f) > 0.                          (1)

Both weights are positive, so the convergent series for the coordinates
of F have finitely many monomials of their respective weights a,b.
They are weighted homogeneous polynomials. The equivariance of J and (1)
make U invariant; its only possible positive-weight monomial is the
constant. In particular J_F is a nonzero constant times s^{e-1}.

Scale all weights to positive integers. The two coordinate polynomials
have an isolated common zero, so form a regular sequence. The Koszul
Hilbert series of their quotient is

    (1-z^{a c})(1-z^{b c}) /
       ((1-z^{w c})(1-z^{c/f})),

where c clears denominators. Its value at z=1 is the colength
ab/(w/f). Finiteness between smooth surface germs identifies this colength
with the local degree (equivalently, the finite map is flat by the regular
sequence criterion). Substitution of (1) proves (L). QED.

## R. Exact transverse-root factorization when f=1

Put L=a+b-1, g=gcd(e,L), A=L/g, B=e/g. Then gcd(A,B)=1.
The preceding analytic coordinates give weights (A/B,1). For every
monomial s^i t^j in either coordinate polynomial, (A/B)i+j is an integer;
therefore B divides i. Thus

    F(s,t)=G(s^B,t),                                    (2)

where G is finite, has weights (A,1), degrees (a,b), and
J_G is a nonzero constant times z^{g-1}. In particular N(G)=ab/A.
Finiteness on t=0 implies A divides a or b. There are no arbitrary
unbounded-degree series hidden in (2).

Every reduced component of G^{-1}(D) is one of z=0, t=0, or z=c t^A,
c!=0: factor its weighted homogeneous defining polynomial. On the latter
curves the target normalization parameter is a nonzero constant times t,
since gcd(a,b)=1 and finiteness excludes both target coordinates vanishing.
If t=0 occurs, A must divide both a and b, hence A=1; its normalization
map also has degree one. Thus G is bijective on the normalization of
EVERY preimage component. This proves that hypothesis for G; it was NOT
assumed for F.

For the original F each retained component s^B=c t^A has a primitive
parameterization (s,t)=(c' z^A,z^B), hence normalization degree B. The
possible t=0 component has the same conclusion (A=1). Since all retained
components have normal index one, their total retained degree and count are

    r=N(F)-e=e*(a-1)*(b-1)/(a+b-1),
    number of retained branches=(a-1)*(b-1)/A.           (3)

In particular the branch count and the retained degree must not be confused.
This factorization is analytic for the literal monomial target; only the
numerical formula is transported to arbitrary one-Puiseux-pair targets.

## Q. Cyclic-quotient pair formula

Let pi:(Y,M;y)->(C^2,D;0) be finite, where the analytic pair is
(C^2,{s=0};0)/mu_h, the action is
(s,t)->(zeta*s,zeta^beta*t), gcd(beta,h)=1, and h>=1. Suppose pi is
unramified away from M, has index e>=2 along M, and M maps with degree
one to the normalization of D. Compose with the quotient uniformization q.
The map q has degree h, is unramified off zero, and restricts on the
axis to a degree-h map. Therefore F=pi q has critical divisor (e-1){s=0},
f=h and N(F)=h*n(pi). Applying (L) gives

    n(pi)=e*h*a*b/(h*(a+b)-1),   r_y=n(pi)-e.             (Q)

Here r_y counts retained sheets, not retained irreducible branches. The
quotient order h is not a Seifert cone order of a chosen external filling.
For a smooth target branch a separate elementary conclusion applies:
a connected normal finite germ branched only along that smooth branch
is (s,t)->(s^e,t). Indeed its punctured-branch complement has group Z,
whose transitive finite actions are cycles, and normal extension is unique.
It has a smooth source and zero retained defect. A genuine h>1 quotient
point cannot occur over such a branch under these hypotheses.

## Exact controls

The existing control in T123/retention-separation/03 is
P=t^2+s^{2k}, Q=t^3+(3/2)s^{2k}t. It has e=4k, f=1,
N=6k and r=2k. Formula (L) gives precisely these values for all k>=1.
Factorization (2) has A=1, B=k and leaves two retained branches of degree
k. It does not restore the false fixed-Milnor defect bound.

A new quotient control has

    P=t^4+4s^3t, Q=t^6+6s^3t^3+6s^6,
    J(P,Q)=-144s^8,
    P^3-Q^2=-4s^9(9s^3+2t^3).                          (4)

These homogeneous polynomials have no common nonzero zero. For s!=0 this
is witnessed by Res_t(P(1,t),Q(1,t))=-48; for s=0 it is immediate.
Thus the map is finite of degree 4*6=24, with sole fiber point over zero.
Here e=9, f=2, and (L) gives 24. Omitting the factor f^2 gives a wrong answer.

The simultaneous sign change preserves P,Q. On
Y=Spec C[A,B,C]/(AC-B^2), A=s^2, B=st, C=t^2, it descends to

    pi(A,B,C)=(C^2+4AB, C^3+6B^3+6A^3).                (5)

This has degree 12, critical prime M={A=B=0}, e=9 and h=2. Its restriction
to M is C->(C^2,C^3), of normalization degree one. The three other inverse
branches of the cusp are the images of the three lines 9s^3+2t^3=0;
each has normalization degree one on Y. Accordingly r=12-9=3, greater
than the target cusp Milnor number 2. Full branch bijectivity WITHOUT a
smooth ambient source does not imply the smooth-source Milnor bound.
This does not contradict Orevkov's theorem, which assumes smoothness.

Finally Y\M={A!=0} is C* x C with coordinates (A,B). The restriction
of (5) is etale but has chi=0 and pi_1=Z, not the plane-source tests.
Its exact Euler ledger reads 12-9-3=0. This is a finite-normalization
control, NOT a polynomial Keller counterexample.

## Provenance and review boundary

The compact-action, graded-colength and cyclic-uniformization arguments
above are supplied here; novelty is unresolved. Orevkov, arXiv:2512.07986v1,
Section 1 (A1),(A2), is a comparison, not a classification premise. The
actual-source consumer is `proof.md`; its cap hypotheses and the separate
topological-transfer proof remain explicit review obligations. No result
in this file promotes the universal gluing node. Exact checkers and their
execution receipt are separate from an independent mathematical review.
