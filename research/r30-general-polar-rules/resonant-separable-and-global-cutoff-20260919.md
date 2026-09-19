# Separable resonant germs and a source-degree global pole cutoff

19 September 2026. **AUTHOR-PROOF / CLASSICAL DERIVATIONS; independent
Luna review pending.** Base: f2fc46bfeebf7367b64058109c7a6bfb726715d7.
This completes two useful auxiliary questions. It does NOT settle all native
resonant sources or unrestricted JC2. Read with the preceding terminal compiler
and the existing `global-mate-decision-and-source-face-20260919.md`.
Checker: `check_resonant_global_boundary.py` (imports the terminal compiler).

## 1. A complete formal criterion for separable resonant sources

Let r>=2 and phi(t) in C[[t]], with phi(0)=0, ord(phi)=b>=1. Let A(t) be a
formal series depending on t alone. Put

    B(t,v)=v^r+phi(t),     S(t)=integral_0^t A(tau) d tau.

Then the following conditions are equivalent:

    (i)  exists q in C[[t,v]] with J(B,q)=A(t);
    (ii) A(t)/phi'(t) belongs to C[[phi(t)]];
    (iii) S(t) belongs to C[[phi(t)]].                    (SC)

These are statements about formal LOCAL solvability. They do not assert that
q is rational or an original polynomial mate. Finite t-Laurent candidates
are covered as well by the previously reviewed no-pole lemma, provided the
bracket is regular.

### Necessity: character decomposition and iterated differentiation

Project a putative q to its v-character 1 modulo r. Only that character can
produce the v-invariant RHS. It has the unique form

    q_1(t,v)=sum_(j>=0) a_j(t)*v^(r*j+1).

The equation gives

    a_0=A/phi',
    a_j=r/(r*j+1) * (1/phi') * d a_(j-1)/dt,   j>=1.    (1.1)

All a_j must lie in C[[t]]. Let z=phi(t). After an invertible ramified formal
parameter change, C((t))=C((z^(1/b))); the derivation (1/phi')d/dt is d/dz.
A Puiseux series whose EVERY derivative d^j/dz^j has nonnegative valuation
can have only nonnegative INTEGER powers of z. Indeed a negative exponent
already violates regularity, and any noninteger exponent acquires a negative
exponent after enough derivatives with nonzero coefficient. Distinct
exponents cannot cancel after applying the same derivative. Integer powers
are the only ones eventually killed before becoming negative.

Consequently a_0 lies in C[[z]], which is (ii). Since dS=a_0 dphi and both
S and phi vanish at the origin, (ii) and (iii) are equivalent. No unproved
convergence or finite-determinacy assumption is used.

### Sufficiency

If a_0=A/phi'=a(phi) for a(z) in C[[z]], use recurrence (1.1). Every a_j is
regular, and the sum q_1 is a well-defined double formal series: at any fixed
v-degree only one j contributes. Substitution verifies the bracket exactly.
This proves (SC). Equivalently use coordinates p=B, v and integrate the
regular series a(p-v^r) in v; the resulting formal expression is then
composed with p=B. Its partial v derivative at fixed p is a(p-v^r), and
multiplication by phi' recovers A.

### Monomial RHS: precise all-order classification

For A=t^h, h>=0, condition (SC) becomes

    b divides h+1  AND  phi(t) belongs to C[[t^b]].       (1.2)

Proof of the nontrivial direction: t^(h+1)/(h+1)=F(phi) forces h+1=b*q.
The q-th root of F(z), choosing the compatible nonzero leading scalar, is
an invertible one-variable series theta(z) with t^b=theta(phi). Invert theta
to obtain phi=psi(t^b), psi'(0)!=0. The converse follows by expressing
S=t^(b*q)/(b*q) as a series in phi via psi^-1.

Thus resonance alone is insufficient, but the ENTIRE separable formal problem
is now classified. For b=1 this is automatic, agreeing with the stronger
formal-local surjectivity result for arbitrary B with B_t(0)!=0.

### Why this cannot be applied blindly to a mixed native source

The source

    B=t^3+(v+t^2)^2

has a t^4 term, but J(B,Q_2(t,v+t^2))=t^5 exactly. The lower mixed term
2*t^2*v compensates for that apparent pure-t obstruction. This is not a
counterexample to (SC): B is not separable. It also violates the complete
canonical low-jet condition used by the first native-moment theorem.
For a mixed source use the full recursive obstruction compiler, not (1.2).

## 2. Even all-order formal solvability does not settle rational exactness

Take

    B=v^2+t^2+t^4,       J(B,q)=t.

It satisfies (1.2), so there is a formal solution. On a generic level B=p,
its required differential is

    dq=-t dt/(2v).

At infinity put w=1/t, Z=v*w^2. Then

    Z^2=p*w^4-w^2-1,       dq=dw/(2*w*Z).

The two normalized infinity branches have Z(0)=+i and -i, so this differential
has nonzero residues 1/(2i) and -1/(2i). A rational differential dR has zero
residue at every point (differentiate the Laurent series). Hence NO rational
R in C(t,v) solves this bracket equation, despite formal solvability at the
terminal origin. The generic quartic has distinct roots over C(p), and the
two infinity points are smooth, so the residue calculation applies there.

This is a mechanism control with RHS t, not a polynomial Keller pair or a
new unrestricted obstruction. It prevents interpreting an all-order formal
solution from the compiler as a rational source primitive.

At the next layer, B=t+t^2*v illustrates rational versus polynomial descent:

    J(B,1/t)=1,       J(B,v/(1+t*v))=1,
    v/(1+t*v)=1/t-1/B.

The second primitive is regular at the terminal origin, but neither is a
polynomial. The two components of B=0 are t=0 and 1+tv=0; a rational
function of B cannot cancel a pole on just one. This is the existing R28
componentwise-descent obstruction, retained as a concrete regression.

## 3. A pole cutoff controlled by the ORIGINAL source degree

The existing fixed-source decision note bounds rational primitives by the pole
divisor of the source time differential. Here is a coarse UNIFORM DEGREE bound
on that divisor, requiring no canonical terminal chart or mate-degree guess.

Let P in C[x,y] have total degree D>=2. Assume its generic affine fiber over
K=C(p) is smooth and geometrically integral, with function field L=C(x,y),
P=p. For polynomial descent we also need the existing R28 affine submersion
hypotheses; those are not needed just to prove the generic-curve bound.
Let Cbar/K be the smooth projective normalization. Define

    delta=J(P,-),       eta(delta)=1,
    eta=dy/P_x=-dx/P_y,
    E=sum_gamma max(poleOrder_gamma(eta)-1,0)*[gamma].

Then

    deg_K E <= D*(D-1),
    dim_K H^0(Cbar,O(E))-1 <= D*(D-1).                  (GC)

For D=1 the exact bound is 1 instead. This is a bound on pole degree and the
number of unknown coefficients over K, NOT on deg_x/y of a rational function,
its coefficient heights in p, or the complexity of computing a curve model.

### 3.1 Put every infinity branch in one projective coordinate chart

Choose a determinant-one linear source change so the new y homogeneous
coordinate does not vanish at any point where P_D vanishes on the line at
infinity. A finite set of forbidden directions can be avoided over C. Choose
x complementary with determinant one. This preserves the source Jacobian,
source degree and function field. It does NOT preserve a preassigned RNS
rectangle; this route deliberately bypasses that rectangle.

Every boundary point is now in the chart y=1/sigma, x=X/sigma. Put

    f(sigma,X)=sigma^D*(P(X/sigma,1/sigma)-p),
    F=f_X.

The chosen direction also makes P_x have degree D-1 and be nonzero. The
irreducible degree-D generic projective curve has no common component with
this derivative curve, whose degree is strictly smaller.

### 3.2 Exact branch formula for the pole of eta

For a normalized boundary branch gamma, put

    n_gamma=ord_gamma(sigma)>0,
    d_gamma=ord_gamma(F)>=0.

Because y=1/sigma and P_x=sigma^(-(D-1))*F, the differential identity is

    eta=-sigma^(D-3)*d sigma/F.

In characteristic zero ord_gamma(d sigma)=n_gamma-1. Therefore

    ord_gamma(eta)=(D-2)*n_gamma-1-d_gamma,
    E_gamma=max(d_gamma-(D-2)*n_gamma,0).               (3.1)

This is an identity on the normalization, not an assumption that the original
infinity germ is smooth. Include every branch with its residue-field degree,
or work over an algebraic closure and retain all conjugates. In particular
ramification is already in n_gamma and must not be divided out a second time.

There are no affine poles of eta: at every point of the smooth generic affine
fiber, P_x or P_y is a unit and the corresponding displayed expression for
eta is regular. Thus E is fully accounted for at the boundary.

### 3.3 Bezout and the dimension bound

For D>=2, (3.1) gives E_gamma<=d_gamma. Normalization valuations add to the
local intersection with F, and projective Bezout yields

    sum_(infinity gamma) [k(gamma):K]*d_gamma <= D*(D-1).

This proves the first bound in (GC). For the second, the exact sequence
0 -> O -> O(E) -> O(E)/O -> 0 injects H^0(O(E))/K into the finite principal-
part space of dimension deg(E). The generic curve has constant field K by
geometric integrality. Hence h^0(E)-1<=deg(E), as claimed. For D=1 the generic
fiber is a line and eta is a nonzero constant differential, with pole order
two at its unique infinity point; deg E=1.

### 3.4 What (GC) buys and what it does not

A rational primitive R has a pole of order m exactly when dR has order m+1.
Thus the complete fixed-source rational-mate test is still

    eta belongs to d H^0(Cbar,O(E)),                    (3.2)

but it now has at most D*(D-1) nonconstant unknowns over K=C(p), independent
of ANY proposed polynomial-mate degree. Reconstruct any solution in the
actual field L and verify J(P,R)=1. Then apply the existing componentwise
principal-part descent; rational exactness alone is not polynomial exactness.

Constructing the normalization, E and an exact K-basis is real unfinished
implementation work for arbitrary sources. A linear system with bounded size
need not be inconsistent; coordinate polynomials explicitly make it consistent.
Parameter families can change pole orders, normalization and ranks. A generic
matrix specialization is not an all-strata proof. None of (GC)/(3.2) proves
that every noncoordinate RNS source has nonzero obstruction or non-diagonal
finite-fiber pole data.

## 4. Exact controls and next assignments

The checker tests the branch formula, not just its numeric right side, on:

* P=y+x^D, D=2,...,8. The single infinity branch has n=D,
  d=(D-1)^2, ord eta=-2 and deg E=1. Its mate is polynomial.
* P=x+x^m*(y-x), m=2,...,6. There are two ends with (n,d)=(m,m^2-1)
  and (1,0). Their E multiplicities are m-1 and zero. The rational primitive
  1/((m-1)*x^(m-1)) has exactly the predicted pole; polynomial descent fails.
* The smooth generic hyperbola x(y-x)=p. Both ends have (n,d)=(1,0), so
  E=0 but eta has two simple poles. Rational exactness fails; E=0 alone
  must not be interpreted as a positive certificate.

The local checker also verifies finite compatible separable recursions,
explicit forbidden-coefficient classes, the mixed compensation example and
the formal-but-nonrational residue control. Finite checks are not proofs of
all weights; the arguments in sections 1 and 3 supply the author theorems.

Luna assignments after fresh review:
1. Apply the full terminal compiler to ACTUAL native coefficients and RHS,
   preserving each earlier quotient, rather than increasing a mate-degree cap.
2. Use (SC) as an exact solved subclass and a regression for the compiler;
   do not discard compensating mixed terms.
3. Implement (3.2) first on the already explicit source generic-curve models;
   demand field/basis/source verification and actual finite-fiber pole descent.
4. Seek a source-uniform NONVANISHING theorem, not another proof that the
   finite linear system exists. That is still the mathematical JC2 gap.

## 5. Provenance and review limits

The source-degree bound is an author derivation from the elementary branch
calculation and classical projective Bezout. No historical novelty claim is
made. Primary interfaces inspected: Hilmar--Smyth, arXiv:0907.0361, Theorem 1
and its no-common-factor hypothesis; Stacks Project 0B5B, Riemann--Roch section
and normal-curve setting. The principal-parts dimension argument is written
above and does not depend on an unstated smooth-plane adjunction formula.
https://arxiv.org/html/0907.0361
https://stacks.math.columbia.edu/tag/0B5B

The separable formal theorem is proved here by character recurrence, not by
importing an isochore classification theorem. The preceding principal-module
compiler is related to the classical Brieskorn framework; Movasati,
arXiv:math/0407064, introduction and strongly-tame hypotheses were inspected.
Do not infer finite Brieskorn-module generation for arbitrary RNS polynomials
from the tame case; (GC) instead works on the actual generic projective curve.

No independent Luna review, global repository gate, all-source curve
normalization algorithm, or unrestricted theorem was run or completed here.
