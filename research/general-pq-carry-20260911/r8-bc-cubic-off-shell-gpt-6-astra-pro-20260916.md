# R8-4: the residual cubic is irreducible even off the equation locus

**Hypotheses and scope.** Characteristic zero inside C. The general lemma
below assumes only z monic of degree d, deg W<d with W nonzero, and
2z^2+U of degree 2d. Its GGV application has d>=4, q monic, z=q-m/2,
q(0)=m, q'(0)=0, deg A=2d, A(0)=-m^2/4, A'(0)=b, c=[y^2]A,
F_d(a)=0 at EITHER leading root, and m*b*c!=0. Crucially, E=0 is NOT
assumed. The m=0 stratum stays in the terminal mission, but is not in
this irreducibility lemma. All new results are **AUTHOR PROOF, unreviewed**.
They rule out a proposed use of irreducibility/norm as an extra obstruction;
they do not exclude the general bc!=0 solution locus.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Preceding checkpoint: a546ff4db56c7d9c6614fab0193060975dc40ccc.
Main incorporated: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: no full normalized bc!=0 solution, all d>=4.
    ESTABLISHED: [F], Sections 1,4,5, upper-half reconstruction and
      full-solution cubic description; the original corrected square.
    FIRST GAP: exploit the differential coefficient condition P(z)=0,
      not the divided-difference cubic that exists for every z.
    FALSIFIER: a reducible cubic under Lemma 1's exact degree hypotheses.
    FORBIDDEN: identify P(z) with zero when forming a divided difference;
      count an automatic identity as a new row; discard W=0; require a
      ramification degree to disagree with an unrelated divisor length.
    CHECK: check_r8_bc_cubic_off_shell.py; original-square divided
      difference and resultant oracles, symbolic-in-d control, <55 s.

[F] is r8-bc-field-rigidity-gpt-6-astra-pro-20260916.md.
This continuation strengthens the scope of [F, Theorem 4], and explains
why that theorem by itself cannot close the mission. It does not retract
its actual-field exclusions or upper-half reconstruction theorem.

## 1. A degree-gap irreducibility lemma

**Lemma 1 (AUTHOR PROOF).** Let z,U,W in C[y], z monic of degree d,
W nonzero with deg W<d, and deg(2z^2+U)=2d. Then

    C(X)=(X+z)(X^2+z^2+U)+W                            (1)

is irreducible over C(y), without any equation on its coefficients.

Proof. A reducible cubic over a field has a root. Since C is monic in X,
a rational root is polynomial: if r=p/t with gcd(p,t)=1, clearing t^3
forces t to divide p^3, hence t is constant. Such a polynomial root would
satisfy

    (r+z)(r^2+z^2+U)=-W.                               (2)

Neither factor is zero. If deg r != d, or its leading coefficient is
not -1, then deg(r+z)>=d>deg W, impossible in (2). Otherwise write
r=-z+s with deg s<d. Then

    r^2+z^2+U=(2z^2+U)-2zs+s^2

has degree 2d, because the last two terms have lower degree. This again
contradicts (2). QED. The proof uses no genericity, root count, sample
computation, or coefficient-field arithmetic.

Both restrictions matter. At W=0, (1) visibly factors. If 2z^2+U has
smaller degree, the last degree argument need not apply. For the GGV
application its leading coefficient is 2-8a, and F_d(1/4)=-d/2!=0.

## 2. Why the GGV cubic exists away from E=0

Let P(X) be (8/3) times the ORIGINAL corrected GGV square after replacing
q by X+m/2. Thus

    P(X)=X^4+UX^2+WX+Z,
    U=-8A+4by-3m^2/2,
    W=m*(4by+(8/3)c*y^2-m^2).                          (3)

The expression Z is given in [F, Section 1]; the checker instead obtains
it directly by expanding that square. For EVERY polynomial z=q-m/2,

    (P(X)-P(z))/(X-z)
      =X^3+zX^2+(z^2+U)X+z^3+Uz+W=C(X).               (4)

Consequently Lemma 1 proves this cubic irreducible for every normalized
GGV coefficient point with m!=0 and the leading equation, whether or
not its residual vanishes. The fact m!=0 ensures W(0)=-m^3!=0.
Nothing in this argument differentiates an equality in a quotient ring.

After h=X+z and H=2z^2+U, its equation is

    h^3-2zh^2+Hh+W=0,       Norm(h)=-W.                 (5)

This norm is automatic: it is minus the constant coefficient of a monic
cubic. The independent checker also obtains it as Res_h(C(h-z),h).
The source discriminant may vanish: m^2*c/b^2=-3/2 makes W have a double
root, but W is still a nonzero quadratic. That stratum is kept.

The same is true of both endpoint facts from [F, Section 5]. At zero,
putting z=m/2 and A=-m^2/4 gives Disc_X(C)=-16m^6, without using E=0.
At infinity, the two large branches have h leading coefficients
1+sqrt(8a-1), 1-sqrt(8a-1), both nonzero and distinct. The small branch
has

    h=-( (8/3)mc/(2-8a) )*y^(2-2d)+O(y^(1-2d)).        (6)

The required nonvanishings follow from F_d(1/4)!=0 and
F_d(1/8)=(3-4d)/32!=0. Formal implicit recursion after rescaling h
proves these expansions; there are three unramified points at infinity.
The orders 2d-2,-d,-d sum to -2, exactly the pole order of W. Thus the
norm-degree balance is correct but imposes NO additional solution row.

For clarity in [F]'s full-solution proof, the known root z is simple
over C(y): P'(z) has nonzero leading coefficient 4(1-4a). A root of
its remaining cubic would therefore be distinct from z.

Only on P(z)=0 does (4) become a factor of P(X), instead of a factor of
P(X)-P(z). That discarded remainder is precisely (8/3)E. Confusing those
two polynomials would turn every coefficient point into a false solution.

## 3. An all-degree control with almost the full high-row prefix

**Lemma 2 (AUTHOR PROOF, hostile control only).** For every d>=5, either
leading root, and theta=+-sqrt(d/3), set

    a=1/(4*(1-2theta)), r=-1/(2*(3theta-2)),
    q=y^d+1,
    A=a*y^(2d)+r*y^d+y^2+y-1/4,
    m=b=c=1.                                           (7)

These obey all normalized origin jets and the leading equation. Their
cubic is irreducible, has norm (5), has the three infinity orders (6),
and is etale at the origin. They also satisfy

    deg E<=2d+2,           [y^4]E=-2.                  (8)

In particular they are NOT solutions. This is not a new exclusion of
the monomial-plus-constant support already treated by the source-support
lanes; it is an exact control against promoting the cubic/norm data.

Proof. The jets are immediate for d>=5. For the degree bound use an
independent symbol Y for y^d and compute the square with

    q=Y+1, A=aY^2+rY+y^2+y-1/4,
    yA'=2d*aY^2+d*rY+y+2y^2.

The Y^4 coefficient is F_d(a), and the Y^3 coefficient vanishes at the
stated r. Every remaining nonzero term is among

    Y^2*y^2, Y^2*y, Y^2, Y*y^2, Y*y, Y, y^4.

This finite expansion is an identity in Q(theta)[Y,y] with d=3theta^2,
not interpolation in d. Each listed monomial has y-degree at most 2d+2.
The original square at Y=0 is exactly -2y^4. Since d>=5, no positive
power of Y contributes to y^4, proving (8). Lemma 1 and Section 2 then
supply every stated cubic property. QED.

All high rows above 2d+2 are retained in (8), but the two remaining high
rows 2d+2 and 2d+1 are NOT asserted zero. The distinction is explicit.
For controls on the COMPLETE high-row locus, [F]'s checker instead
constructs q=y^12+2y^11+3y^8+5y^3+7 at BOTH rational d=12 roots, solves
all descending pivots, and verifies E!=0 independently. Lemma 1 applies
there too. The squarefreeness of those controls' A is not asserted.

## 4. Consequence for the next proof

The actual-field obstructions of [F, Corollaries 2-3] remain valid: they
are consequences of the full upper-half/low-row compatibility, not of
(1). For example all-degree dense K-coefficient families with -A(0)
nonsquare in K genuinely have no full lift, including many-simple-root
members. A field containing the alleged lift must not be chosen to make
this test vacuous; K is the ACTUAL coefficient field of A.

**Corollary 3 (AUTHOR PROOF, genuinely complex coefficients).** The
explicit excluded family in [F, Corollary 2] remains excluded with
ARBITRARY xi_j in K=Q(a,i), not merely xi_j in the real field Q(a).
Both leading roots, every d>=4, and every xi-zero stratum remain covered.

Proof. Write K0=Q(a), a real field. Each element of K=K0(i) is uniquely
v+i*w with v,w in K0. A real element has w=0, so K intersect R=K0.
For the chosen positive u (2 except at d=6r^2, then 3), any square root
of u in C is real. If it belonged to K it would belong to K0, contrary
to the all-degree square-class calculation of [F]. Thus u remains
nonsquare in K and [F, Corollary 2] applies. Its squarefree xi=0 member
also lies in this larger family. A nonzero discriminant at xi=0 remains
nonzero for sufficiently small complex perturbations, and K contains
the dense field Q(i), so genuinely nonreal, all-nonzero xi choices with
squarefree A exist for every d. This does NOT mean all C-coefficient
A with A(0)=-u are excluded; a coefficient may adjoin sqrt(u). QED.

However, the mere existence of the irreducible norm cubic (5), its
origin etaleness, its low-degree norm, and its infinity divisor cannot
supply the missing all-complex exclusion. These properties are already
true before any residual equation is imposed. An argument must visibly
use the remainder P(z)=0 and not replace it by (4).

## Checks, controls, and first gap

Executed: check_r8_bc_cubic_off_shell.py, 41 PASS, 0 FAIL; latest runtime recorded in the handoff.
The checker derives the divided difference from the ORIGINAL square,
checks the norm by a resultant, checks the origin cubic discriminant,
and proves the control's degree bound symbolically before its independent
ascending-y d=5,6,12 regressions at both roots. It also checks the
complex coefficient-field nonsquares at five fixed degrees; Corollary 3
has an all-degree field-intersection proof. No Groebner basis is used.
An initial implementation compared two differently factored expressions
for the same norm using structural equality; expanding their difference
repaired that comparison. No mathematical prediction changed.

The known W=0/m=0 boundary is explicitly not part of Lemma 1; its visible
factorization is retained. The three executed bracket controls and four
scope-only chart controls remain as stated in [F]. No new chart adapter
or perfect-power claim occurs. No independent referee or repository-wide
gate has been run. All statuses remain AUTHOR PROOF or OPEN.

FIRST GAP: show the full differential remainder and all low source rows
cannot vanish for general complex A,q. Neither the new degree-gap lemma
nor the arithmetic restrictions settle that assertion. The general
m=0 surrounding-origin sector and m!=0 many-point sector remain OPEN.
