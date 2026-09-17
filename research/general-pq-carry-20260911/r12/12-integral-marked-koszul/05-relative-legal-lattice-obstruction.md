# Relative legal-lattice source obstruction

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. Universal H9/H10 remain OPEN.**

This note continues the R12-12 packet after the explicit nullhomotopy in note 02.
The point is to remove the tautological relaxed primitive for a mathematical
reason: it need not belong to the literal polynomial/descent lattice.  The
resulting obstruction is a connecting class in a termwise split quotient of
complexes.  It is not ordinary cohomology of an invented infinity cover.

The construction is intentionally finite.  A fixed H6/U1 record has finite
original coefficient windows and, by the stopping theorem of R10-01/004, a
finite Laurent/canonical envelope.  All modules below are those literal finite
modules.  No fraction-field span, reduced fibre, rank-generic chart, or omitted
endpoint is used.

## 1. The relative source exact sequence

Let A be a commutative ring.  Let

    i : M -> Mtilde
    T : M -> Y
    Ttilde : Mtilde -> Y

be A-linear maps with i injective and Ttilde i=T.  Assume i is split as an
A-module map.  Form the two-term cochain complexes

    C       = [ M      --T-->      Y ],
    Ctilde  = [ Mtilde --Ttilde--> Y ],

in degrees -1,0, with the chain map (i,id_Y).  The termwise quotient is

    Q = Ctilde/C = [ Mtilde/i(M) -> 0 ]                    (1)

and is finite whenever the two primitive modules are finite.

Because i is split, for every A-algebra A' the sequence

    0 -> C tensor A' -> Ctilde tensor A' -> Q tensor A' -> 0       (2)

is still a short exact sequence of complexes.  No flatness of A' is needed.
The quotient differential in Q is literally zero; this is a quotient forced by
the legal lattice, not a differential deleted by hand.

The long exact sequence gives the completely explicit segment

    ker(Ttilde) -> Mtilde/i(M) --delta--> coker(T)
                 -> coker(Ttilde) -> 0,                            (3)

where

    delta([q])=[Ttilde q].                                         (4)

Consequently, for any beta in im(Ttilde), choose a relaxed primitive
qtilde with Ttilde qtilde=beta and define

    rho_rel(beta) = class of qtilde in
                    Mtilde/(i(M)+ker Ttilde).                       (5)

This class is independent of qtilde.  More importantly,

    rho_rel(beta)=0  <=>  beta belongs to T(M).                     (6)

Proof.  Two relaxed primitives differ by ker Ttilde.  If qtilde=i(q)+h with
h in ker Ttilde, then beta=Tq.  Conversely beta=Tq implies
qtilde-i(q) in ker Ttilde.  This is exactly exactness at the middle term of
(3).  QED.

Thus a relaxed source primitive does **not** make the legal source exact.  It
kills the source only after its class in (5) is shown to lie in the literal
legal lattice modulo a genuine relaxed homogeneous solution.

This is the precise repair of note 02 equations (26)-(27).  There the universal
primitive itself was inserted in degree -1 of the same complex, so the source
became an explicit boundary.  Here it lies in the larger primitive complex and
its failure to descend is the connecting class.

## 2. Chain-level representative and nonlinear tensoring

Choose a splitting pi:Mtilde->M of i and put Q0=ker(pi), so
Mtilde=i(M) direct-sum Q0.  The representative of (5) is simply the Q0 part
of qtilde modulo the Q0 parts of ker Ttilde.  No choice of splitting changes
its class in (5).

Let R be a polynomial A-algebra containing the remaining finite incidence
variables, and let K_N be the Koszul DGA on a COMPLETE list of nonlinear marks
which is common to the legal and relaxed presentations: contact equations,
endpoint identities, deck-character graphs, defect graphs, fixed coefficient
marks and declared unit-inverse equations.  Tensor the short exact sequence
(2) with K_N.  It remains termwise split and the signed total differential
squares to zero by the same calculation as note 02.

The connecting representative qtilde mod i(M) is still present.  The previous
nullhomotopy cannot be repeated unless one adjoins an equation asserting

    qtilde = i(q) + h,   h in ker Ttilde.                           (7)

But (7) is precisely legal descent modulo a relaxed homogeneous correction.
If (7) is part of the actual incidence and is solved, (6) says the source
should vanish; killing the class in that case is correct, not a defect of the
construction.

In particular, adding unrelated nonlinear Koszul generators never creates the
old tautological primitive.  Adding the literal descent graph does so exactly
on the locus where a legal primitive exists.

## 3. Literal plane-to-chart realization is termwise split

Fix an actual finite radial chart

    x=A(t)+L*z*t^R,        y=C_y*t^(-H),                 (8)

with H>0 and marked units L,C_y.  Let M be a finite original plane rectangle
with basis x^i y^j and let Mtilde be any finite Laurent coefficient window
containing its complete pullback and all rows used by the finite stopping
criterion.

The pullback phi:M->Mtilde is injective.  It is also split over the literal
coefficient ring.  Indeed substitute

    z=L^(-1)*(x-A(t))*t^(-R)                             (9)

in an arbitrary finite Laurent array.  Expand finitely, then project onto the
terms x^i t^(-Hj) with (i,j) in the original rectangle, multiplying by the
appropriate powers of C_y.  Call the resulting coefficient extractor psi.
On phi(x^i y^j), ordinary binomial inversion gives

    psi phi = id_M.                                      (10)

Equivalently, order source monomials by decreasing x degree.  The coefficient
of z^i t^(Ri-Hj) has diagonal coefficient L^i C_y^j, a unit; contributions
from larger x degree have already been removed.  Downward triangular
elimination gives the same psi.  Both descriptions retain every centre term,
including nilpotent ones.

Therefore (1)-(6) apply after arbitrary coefficient-ring base change to the
literal original-plane lattice inside the complete chart window.  The quotient
Q records exactly the finite non-descent directions: forbidden t congruences,
negative original y powers, out-of-rectangle coefficients and any additional
explicit endpoint/mark rows carried as graph factors.  Deck invariance alone
is not substituted for this image.

## 4. A concrete high-centre relative dual

There is an elementary family of relative covectors which will be used below.
For a finite chart polynomial

    F=sum_j f_j(z)t^(alpha-j),                            (11)

apply (9) and then set x=0.  Equivalently put

    z=-L^(-1)A(t)t^(-R).

For every integer q>0 define

    ell_q(F)=[t^q] F(-L^(-1)A(t)t^(-R),t).               (12)

If F=phi(P) for an original polynomial P, then

    F(-L^(-1)A t^(-R),t)=P(0,C_y t^(-H)),               (13)

which has no positive t powers.  Hence

    ell_q phi = 0    for every q>0.                      (14)

So ell_q is a literal dual of the relative quotient Mtilde/phi(M), not an
ordinary source-row covector guessed after localization.

Suppose now

    A(t)=a_L t^L + lower powers,   L>R,
    a_L,L,C_y units where appropriate,
    h(z)=h_A z^A+...,
    alpha>0, A=deg h>0, h_A a unit,

and the top row of F is t^alpha h(z).  Put e=L-R>0.  If every nonzero lower
row satisfies the STRICT angular bound

    e*deg(f_j)-j < e*A,                                  (15)

then the coefficient at

    q_star=alpha+e*A >0                                  (16)

comes only from the leading monomial of the top row and equals

    ell_(q_star)(F)=h_A*(-L^(-1)*a_L)^A.                 (17)

It is a unit.  Equations (14) and (17) are an explicit relative separation
certificate, so such an F cannot lie in the original polynomial image.

Proof.  A monomial z^p t^(alpha-j) contributes highest t exponent
alpha-j+e p after (12).  For j>0, (15) makes this strictly less than (16);
for p<A in the top row it is also smaller.  The unique term at (16) is the
one displayed.  QED.

This reconstructs the strict high-centre descent discriminator in the R12
synthesis in the relative-complex language.  The strictness is essential:
with alpha=1,h=z,A(t)=t^2,R=H=1 and lower row f_1=z^2, equality in (15)
occurs and the positive coefficient can cancel.  Therefore (17) is not
silently extended to the escape sector.

## 5. Exact dichotomy for a complete finite source problem

Apply sections 1-3 to the complete raw source equation of a fixed record.
There are two mutually exhaustive possibilities.

1. beta is not in im(Ttilde).  Then the relaxed additive source class in
   coker(Ttilde) is already nonzero.
2. beta=Ttilde qtilde.  Then the only remaining additive obstruction to a
   legal polynomial primitive is rho_rel(beta) in (5).

Thus one never has to choose between an additive source obstruction and
polynomial descent by enlarging the primitive space and forgetting which was
which.  The exact sequence (3) keeps both layers.

For H10 take M to be the literal original/marked Q coefficient module and a
larger cap-controlled U1/Laurent primitive module as Mtilde.  For H9 take the
finite canonical/contact primitive variables through the R10 stopping index as
the relaxed layer and the full inverse-image/source rectangle as the legal
layer.  In both cases all nonlinear incidence remains in the common Koszul
factor until its exact graph equations are imposed.

## 6. Nilpotent relative separators produce literal kappa certificates

The relative class need not admit a unit-valued scalar dual on a nonreduced
base.  The correct replacement is the same finite nilpotent-separator algebra
used by R12-10, stated here for the relative presentation.

Let H be the complete remaining mark ideal in a coefficient ring R.  Suppose a
row lambda on a finite presentation of the relative quotient satisfies

    lambda*rho_rel = c*kappa mod H,        c in R^*,                (18)

and every coefficient of lambda on the allowed relaxed homogeneous image is
nilpotent modulo H, with explicit power witnesses a_i^(e_i) in H.  Put

    E=1+sum_i(e_i-1).                                      (19)

Then the full legal incidence ideal contains kappa^E.  The proof is the
finite difference-of-powers identity: if A(u)=sum a_i u_i, every monomial of
A(u)^E contains one a_i to exponent e_i, while

    (c*kappa)^E-A(u)^E=(c*kappa-A(u))
       *sum_(r=0)^(E-1)(c*kappa)^(E-1-r)A(u)^r.            (20)

All errors are explicit H-combinations and only c is inverted.  This is valid
with nilpotent kappa and after arbitrary base change.  It gives a chain
contraction only after the actual kappa-localized legal ideal has been shown
unit; it does not assert the missing producer.

## 7. What this closes and the next first gap

The relative object requested by the R12 controller is now concrete:

- finite literal modules on both sides;
- split legal inclusion over the coefficient ring;
- the quotient complex and connecting map;
- an explicit source class with the exact criterion (6);
- arbitrary nonflat base-change compatibility of the short exact sequence;
- tensoring with the complete common nonlinear Koszul factor;
- an explicit high-centre family of relative duals;
- nilpotent lifting to a literal kappa-power certificate.

The tautological primitive is absent because it is in Mtilde but not in M;
putting it into M is exactly the descent assertion being tested.

The terminal producer is still not proved.  On a genuine higher-centre chart,
polynomial descent forces at least one lower row to violate the strict bound
(15).  The next first gap is therefore sharply finite:

    prove that every such first angular-escape row is incompatible with the
    complete source/defect equations, or show that its relative class has a
    nilpotent separator of the form (18).

That is the next calculation; the ordinary nullhomotopy of note 02 is no
longer a reason to abandon the relative route.
