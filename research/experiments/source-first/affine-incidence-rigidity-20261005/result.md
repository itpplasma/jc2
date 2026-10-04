# Affine incidence rigidity for the actual polynomial Keller source

2026-10-05. AUTHOR PROOF; independent mathematical review NOT RUN.
Read base: `32abfece27bc222552b4f9fc567094151c0575ca`, `itpplasma/jc2`.
No unrestricted inverse, counterexample to JC2, historical-priority claim,
acceptance promotion, strategy change, or new mandatory route is asserted.

## 1. The question and the proved source constraint

Keep exactly S=C[x,y], P,Q in S, {P,Q}=kappa in C*, R=C[P,Q],
and L=C(x,y). Polynomial degree and field degree are not identified.
The derivations D_P={-,Q}/kappa and D_Q={P,-}/kappa preserve S,
act on P,Q as coordinate derivatives, and commute.

We tested whether a scalar algebraic parameter in the actual source can
satisfy a moving affine-line incidence relation with the two outputs.
Here "affine in the target" means TOTAL target degree at most one; it does
not mean R-linear as a map of modules.

**Theorem 1 (polynomial-parameter rigidity).** Let f in S be nonconstant.
Suppose a,b,c in C[T] satisfy

    a(f) P + b(f) Q + c(f) = 0,
    gcd(a,b,c)=1,                                           (1)

where the triple is not zero. Then a,b are constants, not both zero,
and c has degree exactly one. In particular

    f = alpha P + beta Q + gamma                           (2)

for constants alpha,beta,gamma, with (alpha,beta) != (0,0).

This holds for every Keller pair, with no assumption on its invertibility,
field degree, boundary, or coordinate normal form. It is a consequence
of the full source equations, not a characterization assumed to force JC2.
It is not claimed to be plane-exclusive: the same proof generalizes to
moving affine-hyperplane relations for an n-variable Keller map.

### Proof

First, gcd(a,b)=1. Otherwise let theta be a common root. Primitivity gives
c(theta)!=0. Equation (1) would imply that the nonconstant polynomial
f-theta divides the nonzero constant c(theta): reduce (1) modulo f-theta.
That is impossible in S, whose only units are C*. If a=b=0, primitivity
makes c a nonzero constant and (1) is already impossible.

Put

    W=a'(f)P+b'(f)Q+c'(f) in S.

Differentiating (1) with the ACTUAL polynomial Keller derivations gives

    W D_P f=-a(f),       W D_Q f=-b(f).                      (3)

Choose A,B in C[T] with Aa+Bb=1. Multiplying (3) by A(f),B(f) and adding
shows

    W[-A(f)D_P f-B(f)D_Q f]=1.                              (4)

Every factor in (4) is a polynomial on the entire original source.
Consequently W=w0 in C*. This is the first essential source step: a
nonconstant unit would be allowed on a punctured source, and rational
cofactor derivatives would not justify (4) in S for a non-Keller map.

Now use commutation on f in (3):

    0=[D_P,D_Q]f=(a(f)b'(f)-b(f)a'(f))/w0^2.                (5)

Evaluation C[T]->S at nonconstant f is injective, so ab'-ba'=0.
If both a,b are nonzero, their ratio has derivative zero in C(T), hence is
constant. Coprimality makes both constant. If one is zero, coprimality
makes the other a nonzero constant, with the same conclusion.

Thus W=c'(f)=w0. Injectivity of evaluation makes c'(T)=w0, so c is linear
with nonzero slope. Solving (1) proves (2). This proves all quantifiers.
No local nilpotence, completeness, normalizer stability or inverse is used.

## 2. A rational-root consequence using the genuine normalization

**Corollary 2.** Let

    H(U,V,T)=a(T)U+b(T)V+c(T)

be monic in T, or have a nonzero CONSTANT leading T-coefficient. If
r in L satisfies H(P,Q,r)=0, then r is either constant or an affine
linear combination of P,Q. In particular, an irreducible such H of
T-degree at least two has no root in L.

Normalize the leading coefficient to one. The relation makes r integral
over R and hence integral over S. Since S=C[x,y] is integrally closed,
r belongs to S. If r is nonconstant, divide a,b,c by their common
univariate factor; that factor does not vanish at r. Apply Theorem 1.
If H is irreducible of T-degree at least two, a root in R would give a
factor T-r in C[U,V,T], a contradiction. This proves the last assertion.

This concerns roots in the SAME field L, not roots in a further algebraic
extension or in a completed local field. Constant leading coefficient
cannot be replaced by a nonconstant coefficient that one merely inverts.

For example, for every n>k>=1, the polynomial

    T^n + P T^k + Q                                      (6)

has NO root in C(x,y). A constant root would give a nontrivial affine
relation between P,Q; a nonconstant root contradicts Theorem 1 with
(a,b,c)=(T^k,1,T^n). No irreducibility claim is needed for (6).

## 3. Application: rational reparametrization cannot repair a planar tangent sweep

Let p,q in C[T] parametrize a nonlinear curve: 1,p,q are linearly independent.
Set

    Theta(t,v)=(p(t)+v p'(t), q(t)+v q'(t)).              (7)

**Corollary 3.** There are no r,s in C(x,y) such that

    (P,Q)=Theta(r,s)                                    (8)

for an actual polynomial Keller pair. This excludes arbitrary rational
reparametrizations in the SAME two-variable source field, not just
monomial changes or finitely many degree patterns.

An invertible affine change of target preserves both (7)'s form and the
Keller condition. Choose such a change so that deg p=m<deg q=n, with
m>=1. This is possible by cancelling a common leading term; if one
component became constant, the original curve would be a line.

Let g=gcd(p',q'). The reduced tangent incidence polynomial is

    H(U,V,T)=[q'(T)(U-p(T))-p'(T)(V-q(T))]/g(T).         (9)

Its U,V coefficients are coprime. Its constant term has degree
m+n-1-deg g and leading coefficient (m-n)lc(p)lc(q)/lc(g).
That degree is strictly larger than both target-coefficient degrees.
Thus H has a nonzero CONSTANT leading T-coefficient. Equation (8)
implies H(P,Q,r)=0. A constant r would put the dominant image (P,Q)
in a fixed line, so r is nonconstant. Corollary 2 and Theorem 1 force
q'/g and p'/g to be constants, contradicting the nonlinearity of the
curve. This proves the corollary without assuming that (r,s) are
polynomial, birational, or integral separately.

Cusps of the parametrized curve are included by dividing out g. This is
not deletion of source points: it is cancellation of a nonzero rational
function g(r) in an identity in L; nonconstant r makes g(r)!=0.

## 4. Controls and exact hypothesis losses

**Automorphisms of unrestricted degree.** Take
P=x+y^m, Q=y+(x+y^m)^k, m,k>=2. Both inverse compositions follow from
y=V-U^k, x=U-(V-U^k)^m. For f=alpha P+beta Q+gamma, (1) has exactly
the constant coefficients and linear c required by the theorem. The
checker samples degrees; the displayed inverse works for all m,k.

**Whole-plane non-Keller incidence.** P=x, Q=-(y^n+x y^k), n>k>=1,
f=y satisfies (6). Its Jacobian is

    {P,Q}=-(n y^(n-1)+k x y^(k-1)).                    (10)

The source is the whole polynomial plane, but its target-coordinate
lifts divide by (10). They are not polynomial derivations of S.
Equation (4) is therefore NOT an equality of polynomial factors.
This control does not refute Theorem 1.

**Full-J punctured source.** On C[z,z^-1,w], use
P=z^e, Q=w/(e z^(e-1)), e>=2, and f=z. Its Jacobian is one and
f^e-P=0 is monic and affine in the target. Here W=e z^(e-1) is a
NONCONSTANT UNIT. It cannot be declared constant in (4). The control
loses the literal polynomial-plane source and its constant-unit property.

**Actual three-variable control.** In docs/control-normalization.md the
polynomial map (a,b,c) has determinant -2. Its rational primitive
r=y+1/x satisfies

    c r^3-2r^2+b r-2a=0,      3c r^2-4r+b=2/x.        (11)

Here r has a retained SOURCE pole at x=0 and the leading coefficient
is c, not a constant. Its integral generator W=c r instead satisfies

    W^3-2W^2+bc W-2ac^2=0,                            (12)

which is monic but is NOT affine in all target variables. Both are
consistent with the dimension-independent extension of Theorem 1.
The exact determinant, (11), and (12) are checked from the original
polynomials, not imported from the attribution alone.

**Actual tangent maps.** Equation (9) vanishes identically on Theta.
Their Jacobian is v(p''q'-p'q''), not a nonzero constant. This is why
the sweep is a valid non-Keller control but cannot be reparametrized
rationally into a polynomial Keller pair under (8).

## 5. The proof attempt stops at a precise, unsupplied source reduction

The theorem supplies a genuine restriction on EVERY original Keller pair.
It does not imply that its finite normalization A equals R or S.
The attempted closure would need to produce, from a hypothetical
noninvertible pair, a nontrivial r in A\R whose equation is affine in
the TWO original target coordinates. No such producer is proved.
A finite normalization supplies monic equations with arbitrary polynomial
coefficients in P,Q; it does not bound their target degree by one.
Likewise a rational boundary curve supplies its tangent incidence cover,
not a rational root of that cover in the original source field L.
A formal root after completion or a root on a finite cover is not enough.

We do not assert this extra presentation hypothesis for all counterexamples,
or make it a new mandatory route. The tangent-sweep exclusion addresses
one constructor, not every noninvertible etale plane map. No unrestricted
polynomial inverse coordinates or inverse compositions were obtained.

## 6. Archaeology, literature depth, and verification boundary

The current PLAN and early-rejection rules were read at the pinned base.
The sl2/affine-Lie-algebra detour was stopped upon locating Regeta's
existing equivalence and the earlier repository abstract screens:
research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/linear-euler-fibre-20261003/sources.md.
Primary abstract: https://arxiv.org/abs/1311.0232 . No algebraicity of the
induced Lie-algebra action is inferred, and none is needed above.

Repository searches for target-linear integrality, tangent sweeps and
related incidence language found the original tangent-sweep discussion in
research/coord-20260922/lit-2k3k/external-2026.md and the three-variable
formulas in docs/control-normalization.md. The official Gao abstract
https://arxiv.org/abs/2608.00222 was checked for context only. No theorem
from its unread full proof is used. No exhaustive priority audit is claimed.

The arguments in Sections 1--3 are self-contained. Verification samples
support algebraic identities and expose omitted hypotheses; they do not
certify the universal proof or solve JC2. Independent mathematical review,
formal checking, and repository-wide CI have NOT run. Only this focused
research subtree is published; shared instructions and acceptance stay unchanged.
