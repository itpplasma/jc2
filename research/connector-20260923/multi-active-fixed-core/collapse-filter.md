# A univariate gcd certificate for the collapsed-active-fibre obstruction

23 September 2026. **AUTHOR-PROOF, conditional source application of Theorem C in collapsed-active-fibre.md. Independent review required.** The algebraic criterion below is elementary; the new claimed source consequence is its application to the COMPLETE active support, with arbitrary inactive decorations retained in the normalization budget. It is not a complete JC2 argument.

## 1. Algebraic test

Let G in C[x,y] be a reduced monic equation, of y-degree N>=1, for a plane curve finite over x. Write

    G(x,y)=y^N+c_1(x)y^(N-1)+...+c_N(x),
    b(x)=-c_1(x)/N.

In characteristic zero the substitution y=z+b(x) uniquely removes the degree N-1 term:

    G(x,z+b(x))=z^N+A_2(x)z^(N-2)+...+A_N(x).

Define h(x)=gcd(A_2,...,A_N), normalized to be monic if nonzero. A gcd of an empty or all-zero list is 0. Then

    G(a,y)=(y-b(a))^N  iff  A_2(a)=...=A_N(a)=0.       (1)

The forward direction follows by comparing the coefficient of y^(N-1), which forces the centre b(a), and then every remaining coefficient. The reverse direction is direct substitution. Over C, the simultaneous zero set of finitely many univariate polynomials is the zero set of their gcd. Thus:

- h=1: no vertical fibre of G is supported at one point;
- deg h>=1: every root a of h is a certified collapsed fibre;
- h=0: every vertical fibre is supported at one point.

Reducedness permits h=0 only when N=1: for N>1, G=(y-b(x))^N would be nonreduced. The zero-set statement holds without reducedness, but the source application requires a reduced equation of the actual support.

No polynomial factorization over C or numerical root approximation is necessary. For rational coefficients, the gcd can be computed over Q[x], and positive degree already certifies that at least one complex root exists. The equations also supply a divisibility certificate

    h(x) divides every coefficient in y of G(x,y)-(y-b(x))^N.

The implementation verifies this last condition separately in the original y-coordinate.

## 2. Exact source consequence

Assume G=0 is the WHOLE ACTIVE branch support B of an actual finite normalization of a noninvertible plane Keller map, at the boundary hypotheses of collapsed-active-fibre.md. Additional inactive components of the complete nonproper divisor are allowed and not inserted into G. For any root a of h, condition (1) implies that every normalization point of every active component over x=a maps to (a,b(a)). Theorem C excludes this. Hence every such actual active equation must obey

    h(x)=1.                                          (2)

This is a NECESSARY condition, not a sufficient test for an actual source. A successful h=1 result does not certify noninvertibility or an admissible covering. Applying (2) to an arbitrarily selected subunion, or omitting an active component, is not licensed.

The implicit equation G is a reduced equation of B, not the branch discriminant with multiplicities. The function N is projection degree, not field degree mu or ramification index. Coefficient-field and reducedness checks in collapse_filter.py enforce only the algebraic interface; they cannot certify that B is the actual active support.

The existence of a collapsed fibre is invariant under a polynomial shear y->y+f(x): the centre changes by the corresponding f and the depressed polynomial is unchanged. It need not be preserved under an arbitrary change of the projection x. A later search through projections must therefore retain the exact polynomial coordinate change and the same active source.

## 3. Parameter-level version and examples

For one component (p(t),q(t)), a proposed pair (a,b) satisfies collapse precisely when

    rad(p(t)-a) divides q(t)-b,

where rad(P)=P/gcd(P,P') over characteristic zero. Divisibility by p-a itself is sufficient but not necessary. The supplied p,q must parametrize the actual curve, and birationality/normalization still belongs to the source application.

Example: p=t^3-3t and q=p*t. Their birational image has reduced monic equation

    G=y^3-3x^2*y-x^4.

Here b=0 and h=x^2. At a=0 all three DISTINCT normalization parameters t=0,+sqrt(3),-sqrt(3) map to (0,0). The new collapsed-target theorem applies, while a unique-normalization-point premise does not. This curve is a calibration for the removed hypothesis, not an assertion of a new literature exclusion.

A cusp-bearing example uses the same p and q=p*(t^4-2t^2). Its parameter degrees are 3 and 7, ensuring birationality; both p' and q' vanish at t=+1,-1. The independently computed resultant has centre b=2x and collapse polynomial h=x^2. Again p has two distinct critical points, so it is not a shifted pure power in this projection.

For several active components, G=(y^2-x^3)(y^3-x^4) has degree 5 and h=x^3. In contrast G=(y^2-x^3)((y-1)^2-x^5) has h=1: its components collapse to different y-values and Theorem C is not applicable to that fibre. Theorem A is a different sufficient condition and may still apply.

The rational-twist mutation p=t(t-1), C(x)=x, h(t)=t/p(t), q=t fails: at p=0 the two q-values differ. The parameter checker rejects it. A graph y-b(x)=0 has N=1 and h=0; the source consequence excludes it as the whole active support at this contract.

## 4. Executed checks and limits

    python3 collapse_filter.py --self-test

The recorded exact SymPy run has 57,029 assertions, including original-coordinate remainder certificates, direct specializations, shear invariance, independent resultants, radical versus multiplicity controls, rejection of nonreduced/nonmonic input, the old-budget local-degree bound, and the fold-cusp negative source control. The initial N=2 synthetic fixture mistakenly changed the coefficient used to determine the centre; that TEST FIXTURE was corrected before the final run. The theorem and source hypotheses were not changed to make a failing test pass.

    python3 check_fixed_core.py

This separate standard-library run has 13,341 assertions for the finite-support bounds, Euler cancellation, exact orbit-graph criterion and sharp transport deficit. An explicit finite group-word oracle independently checks orbit and fixed-point computations. Its sharp controls demonstrate that scalar constraints alone can coexist with a transitive completion; none is described as a Keller map.

Both recorded logs were rerun and reproduced byte-for-byte. Total 70,370 exact assertions. They certify neither the source-boundary theorem nor topology or global generation. The checkers are not an independent mathematical review.
