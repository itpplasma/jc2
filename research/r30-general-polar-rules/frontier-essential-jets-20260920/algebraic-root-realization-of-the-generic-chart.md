# Algebraic realization of the generic boundary chart

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Read against main@9b3ed3380140fe2a10e8de64225b71eb356ed5ca, preserving the
new scoped reviews 163--164, the Euler-budget note, and the preceding
source-curve collision note. This supplies the specific normal-form to
algebraic-d=1-chart adapter left open in review164. It does not promote
itself or rewrite the historical scope of that review.

## 1. Statement with the actual source retained

Let F=(P,Q):X=A2_C -> T=A2_C be a polynomial Keller map, J(P,Q)=1.
Put B=C[x,y], L=C(x,y), A=C[P,Q], and let S be the integral closure of
A in L. Use the actual finite-normalizer factorization

    X=Spec B subset Y=Spec S --pi--> T.

Let E be a missing prime divisor of Y dominating an affine target curve,
with normalized valuation v_E and generic transverse index e>=1.
Assume the generic analytic/formal boundary normal form already derived
in the boundary-cancellation packet and reviewed at its scope in163.

**Theorem.** After choosing a global polynomial source coordinate with a
pole on E, denoted x, there exist an ALGEBRAIC field extension and explicit
rational functions

    L'=L(z)=C(z,w),  z^m=1/x,  [L':L]=m,
    w=(y-phi(z))/z^(m+e),                                (1)

where m=-v_E(x)>=1 and phi is the finite Laurent polynomial from the
normal form. The chosen extension of v_E has uniformizer z, ramification
index ONE over v_E, and residue field C(w). The valuation is the ordinary
z-adic Gauss valuation in these rational coordinates.

Consequently substitution by

    R_phi(z,w)=(z^(-m),phi(z)+z^(m+e)w)                  (2)

sends S, P, and Q into C[z,w]. It defines a dominant quasi-finite morphism

    h:A2_(z,w) -> Y                                     (3)

whose axis z=0 maps FINITELY AND SURJECTIVELY onto the actual E.
The map is a root cover, not a polynomial automorphism of X.

In particular the d=1 restriction in note02 is forced for this chosen
actual chart, not an additional arithmetic hypothesis on a hypothetical
Keller source. Applying note02's proved Kummer calculation gives

    gcd(m,e,support(phi))=1.                            (4)

Theorems about quotient germs and disjoint missing components still use
their own arguments from note02/review164. They are not consequences of
finite axis coverage alone.

## 2. A global source coordinate must have a pole

If both x,y belonged to the DVR O_(Y,E), they would define a morphism
Spec O_(Y,E) -> X. Compose with the open immersion X -> Y. This morphism
and the canonical map Spec O_(Y,E) -> Y agree on the generic point,
since both are induced by the same field L. Separatedness of Y makes
them equal. Their closed point would put the generic point of E in X,
contrary to E being missing. Thus one of x,y has negative valuation.
Swap source coordinates, adjusting orientation by a constant if needed.
This is a legal global linear change, unlike the root used below.

## 3. The root is algebraic and unramified at this divisor

Let R_E=O_(Y,E), and choose t in L with v_E(t)=1. Write

    x=t^(-m) a,  a in R_E^*.

Adjoin z satisfying z^m=1/x and put lambda=z/t. Then

    lambda^m=a^(-1).                                   (5)

The R_E-algebra R_E[lambda] is finite etale: lambda is a unit and the
derivative m*lambda^(m-1) is a unit in characteristic zero. Its local
rings over the maximal ideal of R_E are unramified DVR extensions.
Choose the branch corresponding to the local root used in the generic
normal form. There t and z=t*lambda both have valuation one, and the
restriction to L is exactly v_E, without multiplication by an index.
A nontrivial residue-field extension is allowed; unramified does not mean
that the whole cyclic field extension is split or globally etale.

Globally, T^m-x is Eisenstein for the x-adic valuation of C(x,y), so
L(z)/L has degree m (using z^(-1) as the root of x). It is cyclic over C.
The local analytic root in the normal-form construction is therefore a
branch of this SPECIFIC algebraic field extension; it is not a new
transcendental coordinate adjoined to the function field.

## 4. The transverse coordinate is also an explicit rational function

On a small smooth analytic patch at a generic point of E, the choice of
root makes x=z^(-m). Retain a transverse-to-z coordinate v along E and
expand y in a Laurent series in z. Since

    dx wedge dy=-m z^(-m-1) y_v dz wedge dv

and the actual pulled-back target volume has divisorial order e-1,

    ord_z(y_v)=m+e.

The finitely many coefficients of y at exponents below m+e are constant
in v. These are the constants c_r of phi. Defining w by (1) gives an
analytic/formal coordinate along E because w_v is nonzero generically.

Crucially, (1) expresses w using ONLY the actual rational source functions,
the algebraic root z, and a FINITE Laurent polynomial with coefficients
in C. Hence w belongs to L(z). No infinite formal coordinate change needs
to be algebraized. Conversely

    x=z^(-m),  y=phi(z)+z^(m+e)w,

so L(z)=C(z,w) exactly. The two displayed generators are algebraically
independent. The residue of w is nonconstant along E on the chosen cover,
therefore transcendental over C.

For any nonzero finite Laurent polynomial

    f(z,w)=sum_j a_j(w) z^j,  a_j in C[w],

the lowest nonzero coefficient has nonzero residue: a nonzero polynomial
in the transcendental residue of w cannot vanish identically. Thus

    v'(f)=min{j:a_j!=0}.                                (6)

The same conclusion for quotients proves that this valuation on C(z,w)
is the z-adic Gauss valuation and that its full residue field is C(w).
The chosen v' restricts to normalized v_E by Section 3. This is the
precise bridge from the local normal form to note02's algebraic chart.

The derivation c_m=0 by the polynomial primitive is inherited unchanged
from the boundary packet. It is not needed to prove algebraicity itself.

## 5. Polynomialization of the actual normalizer

Every b in B is polynomial in the two source coordinates. Substitution
(2) therefore yields a FINITE Laurent polynomial in z, polynomial in w.
By (6),

    v_E(b)>=0 iff b composed with R_phi belongs to C[z,w]. (7)

The integral-closure ring S is contained in B: B is normal, contains A,
and an element of L integral over A is integral over B and hence in B.
Every s in S is also regular at the generic point of E. Applying (7)
gives the injection

    S -> C[z,w].                                       (8)

In particular G=(P,Q) composed with R_phi is a polynomial map and has
exact Jacobian -m z^(e-1). Equation (8) defines h in (3) globally on the
auxiliary affine plane. This is not a claim that (2) itself extends into
the original X at z=0.

## 6. Finite coverage of every affine point of E

Let I_E be the prime ideal of E in S. For s in S, its pullback vanishes
identically on z=0 exactly when v_E(s)>0, exactly when s belongs to I_E.
Thus restriction to the axis gives an injection

    S/I_E -> C[w].                                     (9)

Its fraction field has transcendence degree one, so its image contains
some nonconstant polynomial f(w). The element w is integral over this
image: if the leading coefficient of f is c!=0, the polynomial

    c^(-1)(f(T)-f(w))

is monic with coefficients in S/I_E and vanishes at T=w. Therefore
C[w] is finite over S/I_E. Lying-over makes the axis map onto E finite
and surjective, INCLUDING points not covered by the initial small
analytic patch. This proves special-point coverage algebraically rather
than extending the initial local unit or root by assertion.

Off z=0 the substitution is the finite etale root cover of the part
x!=0 of X, with degree m. It follows that h has finite fibers there.
Its fibers on z=0 are finite by (9); hence h is quasi-finite everywhere.

For completeness, normalize S in L'. The resulting affine surface Z is
finite over Y. Its ring maps into C[z,w] by integrality and normality.
The lifted map A2_(z,w) -> Z is birational and quasi-finite, hence an open
immersion by Zariski's Main Theorem. This supplies the exact algebraic
open-immersion premise used in the local-stabilizer proof of note02.
The open need not be invariant under the entire cyclic group; preserve
review164's local-stabilizer repair.

## 7. Scope, controls, and consequence for the proof graph

- This construction preserves the original functions x,y,P,Q. It changes
  the FIELD by a finite root extension; it never calls z a polynomial
  coordinate of the original source.
- Residue extensions are retained, rather than set equal to one. The
  decomposition group and the quotient parameter w^g remain those of
  note02.
- A special endpoint need not be smooth in Y. It is reached by the finite
  axis map, and its quotient/retained-prime analysis must still be done.
- The localized endpoint control admits its own rational root charts, but
  arbitrary elements of its ring need not be finite Laurent polynomials
  with coefficients in C[w]. The step using B=C[x,y] is (7)--(8), not
  the existence of an analytic root by itself.
- The positive essential examples and the nonmonic key example are not
  excluded. Their local jets may satisfy (1)--(9).
- Automorphisms have no missing prime to which the premise applies.

Subject to fresh review, this note removes the additional generic-to-
algebraic d=1 premise from applications of
R30_Y2_KUMMER_BOUNDARY_POLYNOMIALIZATION and its dependent horizontal and
simultaneous-budget nodes. It does not establish the existence of a
monic key, a Jacobian-one pair in a survivor algebra, or a universal
endpoint contradiction. Existing conditional reviews must remain intact
until this adapter has its own independent review.

The main new point is explicit: the normal-form coordinate w is rational
in a finite root extension because the subtracted jet is finite. Formal
algebraization, convergence of an infinite coordinate change, and a
whole-boundary monomialization theorem are not needed.

## 8. Execution and provenance

This is a written mathematical proof, not a computer-algebra receipt.
No new independent review or full repository gate is claimed. A complete
checkout was unavailable after the container's GitHub DNS/download
attempt failed. The note is integrated as author mathematics only; all
review164 repairs and concurrent main files are preserved.
